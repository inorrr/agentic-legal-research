"""Synthetic reviewer-packet checks; no real cases, legal labels, or provider calls."""
import copy
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

import pytest

from legal_research.evaluation import build_packet, render_review_html
from legal_research.research_agent import AgentLimits
from test_live_research_agent import CASE, LiveSource, call, run, read, final


def snapshot():
    return {'question_id':'synthetic-q1','question':'Synthetic research question?',
            'facts':'Synthetic facts only.','research_position':'Synthetic proposed position.',
            'court':'all','date_from':'2000-01-01','date_to':'2026-01-01',
            'query':'synthetic source query','captured_at':'2026-01-01T00:00:00Z',
            'source_mode':'courtlistener','evidence_kind':'synthetic_fixture',
            'ranking_description':'Synthetic fixed rank; not a real source retrieval.',
            'candidates':[{'id':f'synthetic-{i}','case_name':f'Synthetic Fixture {i}',
                'citation':'TEST ONLY','court':'ca9','decision_date':'2024-01-01',
                'cluster_id':i,'opinions':[{'id':i+99,'type':'020lead'}],
                'source_url':f'https://www.courtlistener.com/opinion/{i}/synthetic/'}
                for i in range(1,21)]}


def add_opinion(source, index=0):
    source['candidates'][index]['opinion']={'opinion_id':index+100,'cluster_id':index+1,'text':'Synthetic source text only.',
                                          'source_url':source['candidates'][index]['source_url']}
    return source


def test_pool_is_identical_prefix_and_input_is_unchanged():
    source=snapshot(); before=copy.deepcopy(source)
    packet=build_packet(source)
    assert packet['conditions']['5']==packet['conditions']['20'][:5]
    assert packet['status']=='pending_reviewer_assessment'
    assert packet['agent_outputs']=={}
    assert packet['reviewer_open_limit_per_condition']==3
    assert source==before


def test_task_identity_survives_text_hydration_but_snapshot_hash_changes():
    source=snapshot(); before=build_packet(source)
    after=build_packet(add_opinion(source))
    assert after['packet_id']==before['packet_id']
    assert after['source_snapshot_hash']!=before['source_snapshot_hash']
    assert after['candidates'][0]['opinion']['text_sha256']==hashlib.sha256(b'Synthetic source text only.').hexdigest()


@pytest.mark.parametrize('change', ['question','query','court','feedback','order'])
def test_changed_task_cannot_reuse_reviewer_accounting(change):
    source=snapshot(); baseline=build_packet(source)
    if change=='order':source['candidates'].reverse()
    elif change=='feedback':source['feedback']={'case':{'reason':'synthetic'}}
    elif change=='court':source['court']='ca9'
    else:source[change]+=' changed'
    assert build_packet(source)['packet_id']!=baseline['packet_id']


@pytest.mark.parametrize('problem',['missing','duplicate','date','court','url','hash'])
def test_bad_snapshot_does_not_create_plausible_comparison(problem):
    source=snapshot()
    if problem=='missing':source['candidates'].pop()
    if problem=='duplicate':source['candidates'][1]['id']=source['candidates'][0]['id']
    if problem=='date':source['candidates'][0]['decision_date']='1800-01-01'
    if problem=='court':source['court']='scotus'
    if problem=='url':source['candidates'][0]['source_url']='javascript:alert(1)'
    if problem=='hash':add_opinion(source)['candidates'][0]['opinion']['text_sha256']='wrong'
    with pytest.raises(ValueError):build_packet(source)


def test_embedded_source_text_cannot_break_out_of_script():
    source=add_opinion(snapshot());source['candidates'][0]['opinion']['text']='</script><script>alert(1)</script> & text'
    html=render_review_html(build_packet(source),'<script>const packet=/*__PACKET__*/null;</script>')
    assert html.count('</script>')==1
    assert '\\u003c/script\\u003e' in html


def test_explanations_require_matching_read_case_opinion_and_source_text():
    source=add_opinion(snapshot())
    source['agent_rounds']={'5':{'candidate_limit':5,'read_case_ids':['synthetic-1'],'status':'completed',
                               'results':[{'id':'synthetic-1','explanation':'Synthetic interpretation.',
                                           'passages':[{'opinion_id':100,'text':'Synthetic source text'}]}]}}
    assert len(build_packet(source)['agent_outputs']['5']['results'])==1
    source['agent_rounds']['5']['results'][0]['passages'][0]['opinion_id']=999
    with pytest.raises(ValueError,match='identity/text'):build_packet(source)


@pytest.mark.parametrize('field,value',[('opinion_id',101),('cluster_id',2),
                                       ('source_url','https://www.courtlistener.com/opinion/2/synthetic/')])
def test_wrong_case_opinion_cannot_be_attached_to_candidate(field,value):
    source=add_opinion(snapshot());source['candidates'][0]['opinion'][field]=value
    with pytest.raises(ValueError,match='does not belong'):build_packet(source)


def test_development_status_is_not_promoted_by_question_approval():
    source=snapshot();source.update(evaluation_status='development_only',reviewer_approved_question=True)
    assert build_packet(source)['evaluation_status']=='development_only'


def test_agent_twenty_retains_same_three_read_limit_and_exact_candidate_snapshot():
    extra=[{**CASE,'id':f'cl-{i}'} for i in range(202,225)]
    result,source,client=run([call('search_cases',{'query':'synthetic'}),read(),
                              read('cl-202'),read('cl-203'),read('cl-204'),final()],
                             source=LiveSource(extra),limits=AgentLimits(candidate_limit=20))
    assert source.calls[0][1]['limit']==20
    assert len(result['candidate_searches'][0]['cases'])==20
    assert source.reads==['cl-101','cl-202','cl-203']
    assert result['opinion_read_limit']==3
    assert result['read_case_ids']==['cl-101','cl-202','cl-203']
    delivered=json.loads(client.requests[1]['input'][-1]['output'])['cases']
    assert result['candidate_searches'][0]['cases']==delivered
    assert result['candidate_searches'][0]['cases'][0]['text_status']=='not_read'


def test_default_remains_five_even_if_adapter_returns_too_many():
    extra=[{**CASE,'id':f'cl-{i}'} for i in range(202,225)]
    result,source,_=run([call('search_cases',{'query':'synthetic'}),{'output':[],'output_text':'{"cases":[]}'}],source=LiveSource(extra))
    assert result['candidate_limit']==5
    assert source.calls[0][1]['limit']==5
    assert len(result['candidate_searches'][0]['cases'])==5


@pytest.mark.parametrize('limit',[0,3,19,21,True,5.0,'20'])
def test_invalid_candidate_limit_stops_before_model_request(limit):
    with pytest.raises(ValueError,match='five or twenty'):
        run([],limits=AgentLimits(candidate_limit=limit))


def test_reviewer_html_state_logic_with_dom_double():
    node = shutil.which('node')
    if not node:
        pytest.skip('Node is required for reviewer JavaScript state checks')
    root=Path(__file__).resolve().parents[2]
    source=snapshot(); metadata=build_packet(source)
    for i in range(20):add_opinion(source,i)
    source['agent_rounds']={'5':{'candidate_limit':5,'read_case_ids':['synthetic-1'],
                               'results':[{'id':'synthetic-1','explanation':'Synthetic interpretation.',
                                           'passages':[{'opinion_id':100,'text':'Synthetic source text'}]}]}}
    completed=subprocess.run([node,str(Path(__file__).with_name('reviewer_logic.cjs')),
                              str(root/'scripts/templates/reviewer_comparison.html')],
                             input=json.dumps({'metadata':metadata,'hydrated':build_packet(source)}),
                             text=True,capture_output=True,timeout=20)
    assert completed.returncode==0,completed.stderr
    assert 'DOM double only' in completed.stdout
