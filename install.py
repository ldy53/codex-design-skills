#!/usr/bin/env python3
import argparse, json, os, pathlib, shutil, subprocess, tempfile
BASE=pathlib.Path(__file__).resolve().parent
CAT=json.loads((BASE/'catalog.json').read_text(encoding='utf-8'))
p=argparse.ArgumentParser(description='Install selected design skills without overwriting existing folders or executing their code.')
p.add_argument('--list',action='store_true');p.add_argument('--apply',action='store_true')
p.add_argument('--group',nargs='+',help='Group IDs (default: bundled groups); all selects non-manual groups.')
p.add_argument('--target',choices=['codex','shared','antigravity'],default='codex')
a=p.parse_args()
dest={'codex':pathlib.Path(os.environ.get('CODEX_HOME',str(pathlib.Path.home()/'.codex')))/'skills','shared':pathlib.Path.home()/'.agents/skills','antigravity':pathlib.Path.home()/'.gemini/config/skills'}[a.target]
groups=CAT['groups']; byid={g['id']:g for g in groups}
if a.list:
 for g in groups:
  print(g['id'], '—',len(g['skills']),'skills',g['repository'], '[bundled]' if g['bundled'] else ('[manual]' if g['manual'] else '[upstream]'))
  print(' ',', '.join(s['name'] for s in g['skills']))
 raise SystemExit(0)
ids=a.group or [g['id'] for g in groups if g['bundled']]
if 'all' in ids: ids=[g['id'] for g in groups if not g['manual']]
invalid=set(ids)-set(byid)
if invalid: raise SystemExit('Unknown group: '+', '.join(sorted(invalid)))
print('Destination:',dest)
for gid in ids:
 g=byid[gid];print('GROUP',gid,g['repository'],g['ref'])
 for s in g['skills']:
  print(' ',('SKIP existing' if (dest/s['name']).exists() or (dest/s['name']).is_symlink() else ('RESTORE' if a.apply else 'WOULD INSTALL')),s['name'])
 if g['manual']:print(' Manual-only: see upstream; media not downloaded.')
if not a.apply: print('Dry run. Use --apply to copy selected skill files.');raise SystemExit(0)
def git(cwd,*args):
 subprocess.run(['git','-C',str(cwd),*args],check=True,timeout=180,env={**os.environ,'GIT_TERMINAL_PROMPT':'0'})
exclusions=['.git','.github','.venv','node_modules','__pycache__','.cache','.DS_Store']
def allow_file(name):
 return not name.startswith('.env') and name.lower().split('.')[-1] not in ('mp3','wav','m4a','flac','aac','ogg','mp4','mov','gif','mkv','webm','avi','pem','p12','key')
def copy_skill(src,s,license_root=None):
 target=dest/s['name']
 if target.exists() or target.is_symlink(): return
 if not (src/'SKILL.md').is_file(): raise RuntimeError('Missing SKILL.md for '+s['name'])
 stage=pathlib.Path(tempfile.mkdtemp(prefix='.install-',dir=dest))
 try:
  for folder,dirs,files in os.walk(src,followlinks=False):
   rel=pathlib.Path(folder).relative_to(src)
   dirs[:]=[x for x in dirs if x not in exclusions and not (pathlib.Path(folder)/x).is_symlink()]
   for f in files:
    q=pathlib.Path(folder)/f
    if q.is_symlink() or f in exclusions or not allow_file(f): continue
    target_file=stage/rel/f;target_file.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(q,target_file)
  if license_root:
   for f in ['LICENSE','LICENSE.txt','LICENSE.md','NOTICE','NOTICE.txt']:
    if (license_root/f).is_file() and not (stage/f).exists():shutil.copy2(license_root/f,stage/f)
  if target.exists() or target.is_symlink(): raise RuntimeError('Destination exists; not overwriting')
  stage.rename(target);print('Installed',target.name)
 finally:
  if stage.exists():shutil.rmtree(stage)
if any(byid[g]['bundled'] for g in ids) and not (BASE/'skills').is_dir(): raise SystemExit('Extract codex-design-skills-kit.zip into a separate directory first, then run install.py from that directory.')
dest.mkdir(parents=True,exist_ok=True)
for gid in ids:
 g=byid[gid];pending=[s for s in g['skills'] if not (dest/s['name']).exists() and not (dest/s['name']).is_symlink()]
 if not pending or g['manual']: continue
 if g['bundled']:
  for s in pending: copy_skill(BASE/'skills'/s['name'],s)
  continue
 if not shutil.which('git'):raise SystemExit('Git is required for upstream groups.')
 with tempfile.TemporaryDirectory(prefix='skill-source-') as tmp:
  repo=pathlib.Path(tmp)
  git(repo,'init','-q');git(repo,'remote','add','origin','https://github.com/'+g['repository']+'.git')
  git(repo,'config','core.sparseCheckout','true');git(repo,'config','core.sparseCheckoutCone','false')
  git(repo,'config','remote.origin.promisor','true');git(repo,'config','remote.origin.partialclonefilter','blob:none')
  patterns=['/LICENSE*','/NOTICE*','/README*']
  for s in pending:patterns.append('/*' if s['path']=='.' else '/'+s['path']+'/**')
  # A sparse checkout intentionally omits audio and video assets and irrelevant large media.
  patterns.extend('!**/*.'+ext for ext in ['mp3','wav','m4a','flac','aac','ogg','mp4','mov','gif','mkv','webm','avi'])
  patterns.extend(['!/.github/','!**/node_modules/','!**/.venv/','!**/.env','!**/.env.*'])
  (repo/'.git/info/sparse-checkout').write_text(chr(10).join(patterns)+chr(10),encoding='utf-8')
  git(repo,'fetch','--depth=1','--filter=blob:none','origin',g['ref'])
  git(repo,'checkout','--detach','FETCH_HEAD')
  for s in pending:copy_skill(repo/s['path'],s,repo)
print('Finished. Reload the agent skill list. Tool dependencies and runtime permissions are separately configured.')
