"""Run fnirs_bids.convert with the bundled census inputs and sourcedata/ as the release root (enrichment pipeline)."""
import argparse, json, os, sys
ap = argparse.ArgumentParser()
for k in ('--id', '--source', '--inputs', '--out', '--work', '--config', '--commit'):
    ap.add_argument(k, required=k not in ('--config',))
a = ap.parse_args()
sys.path.insert(0, os.getcwd())
from fnirs_bids import convert as C
plan = json.load(open(os.path.join(a.inputs, 'plan_row.json')))
row = json.load(open(os.path.join(a.inputs, 'census_row.json')))
old = plan['local_path'].rstrip('/')
src = os.path.abspath(a.source)
def reroot(x):
    if isinstance(x, str):
        return x.replace(old, src)
    if isinstance(x, list):
        return [reroot(v) for v in x]
    if isinstance(x, dict):
        return {k: reroot(v) for k, v in x.items()}
    return x
plan = reroot(plan); row = reroot(row)
# Build the input list from the pinned Figshare archive at conversion time.
import re
import zipfile

def inventory(root):
    archive = 'Raw NIRS files.zip'
    with zipfile.ZipFile(os.path.join(root, archive)) as z:
        names = sorted(n for n in z.namelist() if n.lower().endswith('.nirs')
                       and not n.startswith('__MACOSX/') and not os.path.basename(n).startswith('._'))
    pattern = re.compile(r'Raw NIRS files/(Hand_Heel Touch|Heel Lance)/([0-9]{6})[0-9]*[.]nirs')
    matches = [pattern.fullmatch(n) for n in names]
    if (len(names) != 32 or not all(matches)
            or len({m[2] for m in matches}) != 32
            or sum(m[1] == 'Heel Lance' for m in matches) != 11):
        raise ValueError('Unexpected recording inventory. Check the Figshare v3 archive.')
    return {'recordings': [{'format': 'nirs', 'path': archive + '!' + n} for n in names],
            'exts': {'nirs': len(names), 'xlsx': int(os.path.isfile(os.path.join(root, 'NIRS demographics.xlsx')))}}

meas = inventory(src)
C.load_plan = lambda pid: plan
C.load_row = lambda cid: row
C.load_measure = lambda cid: meas
argv = ['--id', a.id, '--out', a.out, '--work', a.work, '--commit', a.commit, '--limit', '0']
if a.config and os.path.exists(a.config):
    argv += ['--config', a.config]
sys.exit(C.main(argv))
