"""Synthetic frozen-agent harness verification; no credentials or provider calls."""
import copy
import hashlib
import importlib.util
from pathlib import Path
from types import SimpleNamespace

import pytest

from test_evaluation import snapshot, add_opinion

spec = importlib.util.spec_from_file_location('paired_runner', Path(__file__).resolve().parents[2]/'scripts/run_reviewer_agent_comparison.py')
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


class Source:
    request_budget = 4

    def __init__(self, data):
        self.data = data
        self.metrics = {'api_requests':0, 'cache_hits':0}
        self.reads = []

    def get_case(self, case_id):
        self.reads.append(case_id)
        c = next(c for c in self.data['candidates'] if c['id'] == case_id)
        text = 'Synthetic complete source text.'
        self.metrics['cache_hits'] += 1
        return {**c, 'opinion_id':c['opinions'][0]['id'], 'canonical_text':text,
                'text_sha256':hashlib.sha256(text.encode()).hexdigest(), 'opinion_scope':'synthetic'}


def search(source, query='first', excluded=None):
    return source.search(query, court='all', date_from='2000-01-01', date_to='2026-01-01',
                         limit=source.limit, excluded_ids=excluded or set())


def test_metadata_hides_hydration_and_cache_state_without_reranking():
    data=add_opinion(snapshot()); data['candidates'][0].update(text_status='opinion_text',text_availability='cached')
    data['candidates'][1].update(text_status='unavailable',text_availability='missing')
    source=runner.FrozenSource(data,Source(data),5)
    first=search(source); second=search(source,'changed',{'synthetic-1'})
    assert first==second
    assert [c['id'] for c in first]==[f'synthetic-{i}' for i in range(1,6)]
    assert all(c['text_status']=='not_read' and 'opinion' not in c and 'text_availability' not in c for c in first)
    first[0]['case_name']='mutated'
    assert search(source)[0]['case_name']=='Synthetic Fixture 1'
    assert source.search_log[1]['query_refinement_changes_pool'] is False


def test_pool_cannot_change_filters_or_expand_reads():
    data=snapshot(); adapter=Source(data); source=runner.FrozenSource(data,adapter,5)
    with pytest.raises(ValueError,match='constraints'):
        source.search('x',court='ca9',date_from=data['date_from'],date_to=data['date_to'],limit=5,excluded_ids=set())
    with pytest.raises(ValueError,match='condition pool'):
        source.get_case('synthetic-6')
    for i in (1,2,3):source.get_case(f'synthetic-{i}')
    source.get_case('synthetic-1')
    with pytest.raises(ValueError,match='Three distinct'):
        source.get_case('synthetic-4')
    assert adapter.reads==['synthetic-1','synthetic-2','synthetic-3','synthetic-1']


def test_read_cannot_substitute_a_different_snapshot():
    data=add_opinion(snapshot()); source=runner.FrozenSource(data,Source(data),5)
    with pytest.raises(ValueError,match='changed'):
        source.get_case('synthetic-1')


def test_read_identity_mismatch_is_rejected():
    data=snapshot(); adapter=Source(data); source=runner.FrozenSource(data,adapter,5)
    original=adapter.get_case
    adapter.get_case=lambda cid: {**original(cid),'cluster_id':999}
    with pytest.raises(ValueError,match='identity'):
        source.get_case('synthetic-1')


def test_transcript_has_actual_prompts_and_answer_but_no_encrypted_reasoning():
    sent=[]
    response=SimpleNamespace(id='response-id',model='test-model',status='completed',usage={'input_tokens':2},
        output=[{'type':'reasoning','encrypted_content':'opaque'}],output_text='actual answer')
    fake=SimpleNamespace(responses=SimpleNamespace(create=lambda **kwargs: sent.append(kwargs) or response))
    recorder=runner.RecordedResponses(fake)
    recorder.create(instructions='product instructions',input=[{'role':'user','content':'task'}],store=False)
    assert sent[0]['instructions']=='product instructions'+runner.NOTICE
    assert recorder.calls[0]['output_text']=='actual answer'
    assert 'encrypted_content' not in recorder.calls[0]['output'][0]


def test_partial_empty_round_is_retained_not_filled_with_answers():
    data=snapshot()
    round_={'candidate_limit':5,'read_case_ids':[],'results':[],'status':'failed'}
    checked=runner.validate_round(data,round_,{})
    assert checked['agent_rounds']['5']==round_
    assert 'agent_rounds' not in data


def test_exact_passage_offsets_are_checked_separately_from_substring_membership():
    data=add_opinion(snapshot()); text=data['candidates'][0]['opinion']['text']
    data['candidates'][0]['opinion']['text_sha256']=hashlib.sha256(text.encode()).hexdigest()
    p={'opinion_id':100,'text':'Synthetic','text_start':1,'text_end':10,
       'source_url':data['candidates'][0]['source_url'],'opinion_text_sha256':hashlib.sha256(text.encode()).hexdigest()}
    round_={'candidate_limit':5,'read_case_ids':['synthetic-1'],'results':[
        {'id':'synthetic-1','explanation':'Synthetic interpretation','passages':[p]}],'status':'completed'}
    with pytest.raises(ValueError,match='offsets'):
        runner.validate_round(data,round_,{})
    p.update(text_start=0,text_end=9)
    assert runner.validate_round(data,round_,{})['agent_rounds']['5']['status']=='completed'
