"""Run the API with a disposable workspace and the imported real demo corpus."""
import os
import argparse
from pathlib import Path
import shutil
import tempfile
import uvicorn

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--port', type=int, default=5185)
args = parser.parse_args()
if not 1024 <= args.port <= 65535:
    raise SystemExit('Choose a local port between 1024 and 65535.')
with tempfile.TemporaryDirectory(prefix='legal-research-e2e-') as temporary:
    target=Path(temporary)
    source=root/'data/corpus/index.json'
    if not source.exists(): raise SystemExit('Import the demo corpus before running browser tests.')
    (target/'corpus').mkdir()
    shutil.copy2(source,target/'corpus/index.json')
    os.environ['LEGAL_RESEARCH_DATA_DIR']=temporary
    os.environ['LEGAL_RESEARCH_SERVE_UI']='1'
    # Browser tests never make paid calls, even on a configured developer machine.
    os.environ.pop('OPENAI_API_KEY',None)
    os.environ.pop('OPENAI_MODEL',None)
    os.environ.pop('COURTLISTENER_API_TOKEN',None)
    uvicorn.run('legal_research.main:app',host='127.0.0.1',port=args.port)
