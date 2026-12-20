import os, sys, json, re, zipfile, shutil
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
MC = os.path.expandvars(r'%APPDATA%\.minecraft')
LIB = os.path.join(MC, 'libraries')
RUN = os.path.join(os.environ.get('TEMP', '.'), 'opencode', 'opal_run')
NAT = os.path.join(RUN, 'natives')
os.makedirs(NAT, exist_ok=True)
vj = json.load(open(os.path.join(MC, 'versions', '1.20.6', '1.20.6.json'), encoding='utf-8'))
jars = []
for lib in vj.get('libraries', []):
    name = lib['name']
    dl = lib.get('downloads', {})
    art = dl.get('artifact')
    if art and ('natives-windows' in name or 'natives-windows' in art.get('path', '')):
        jars.append(os.path.join(LIB, art['path'].replace('/', os.sep)))
    for k, c in (dl.get('classifiers') or {}).items():
        if k.startswith('natives-windows'):
            jars.append(os.path.join(LIB, c['path'].replace('/', os.sep)))
print('native jars:', len(jars))
found = 0
for j in jars:
    if not os.path.isfile(j):
        print('  missing jar', j)
        continue
    try:
        z = zipfile.ZipFile(j)
    except Exception as e:
        print('  bad jar', j, e)
        continue
    names = [n for n in z.namelist() if n.lower().endswith('.dll')]
    for n in names:
        base = os.path.basename(n)
        with open(os.path.join(NAT, base), 'wb') as f:
            f.write(z.read(n))
        found += 1
print('extracted dlls:', found)
# copy existing TLauncher natives too
srcn = os.path.join(MC, 'versions', '1.20.6', 'natives')
if os.path.isdir(srcn):
    for f in os.listdir(srcn):
        if f.lower().endswith('.dll'):
            dst = os.path.join(NAT, f)
            if not os.path.exists(dst):
                shutil.copy2(os.path.join(srcn, f), dst)
print('NAT files:', sorted(os.listdir(NAT)))
