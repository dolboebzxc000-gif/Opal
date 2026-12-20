import os, sys, json, re, zipfile, urllib.request, time
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

MC = os.path.expandvars(r'%APPDATA%\.minecraft')
LIB = os.path.join(MC, 'libraries')
BASE = os.path.join(os.environ.get('TEMP', '.'), 'opencode')
RUN = os.path.join(BASE, 'opal_run')
GAME = os.path.join(RUN, 'game')
NAT = os.path.join(RUN, 'natives')
for d in [GAME, os.path.join(GAME, 'mods'), NAT, LIB]:
    os.makedirs(d, exist_ok=True)

def fetch(url, dest=None, timeout=90):
    last = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
            if dest:
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                tmp = dest + '.part'
                with open(tmp, 'wb') as f:
                    f.write(data)
                os.replace(tmp, dest)
            return data
        except Exception as e:
            last = e
            time.sleep(1)
    raise last

# 1. vanilla libs
vj = json.load(open(os.path.join(MC, 'versions', '1.20.6', '1.20.6.json'), encoding='utf-8'))

def os_matches(rule):
    osd = rule.get('os')
    if osd:
        if 'name' in osd and osd['name'] != 'windows':
            return False
        if 'arch' in osd and osd['arch'] not in ('x86_64', 'amd64'):
            return False
        if 'version' in osd:
            try:
                if not re.search(osd['version'], '10.0'):
                    return False
            except Exception:
                pass
    return True

def allowed(lib):
    rules = lib.get('rules')
    if not rules:
        return True
    ok = False
    for r in rules:
        if os_matches(r):
            ok = (r.get('action') == 'allow')
    return ok

dl_tasks = []  # (url, dest)
cp_entries = []
native_jars = []
missing_plain = 0
for lib in vj.get('libraries', []):
    if not allowed(lib):
        continue
    name = lib['name']
    dl = lib.get('downloads', {})
    art = dl.get('artifact')
    if art:
        dest = os.path.join(LIB, art['path'].replace('/', os.sep))
        if name.endswith(':natives-windows') or 'natives-windows' in art['path']:
            native_jars.append(dest)
        else:
            cp_entries.append(dest)
        if not os.path.isfile(dest):
            missing_plain += 1
            dl_tasks.append((art['url'], dest))
    # old-style natives classifiers
    for k, c in (dl.get('classifiers') or {}).items():
        if k.startswith('natives-windows'):
            dest = os.path.join(LIB, c['path'].replace('/', os.sep))
            native_jars.append(dest)
            if not os.path.isfile(dest):
                dl_tasks.append((c['url'], dest))
print('vanilla missing to download:', len(dl_tasks), 'cp libs:', len(cp_entries), 'native jars:', len(native_jars))

# 2. fabric profile
profile = json.loads(fetch('https://meta.fabricmc.net/v2/versions/loader/1.20.6/0.20.1/profile/json').decode('utf-8'))
print('fabric profile id', profile.get('id'), 'main', profile.get('mainClass'), 'libs', len(profile.get('libraries', [])))
fabric_cp = []
for lib in profile.get('libraries', []):
    name = lib['name']
    parts = name.split(':')
    g, a, v = parts[0], parts[1], parts[2]
    classifier = parts[3] if len(parts) > 3 else None
    path = g.replace('.', '/') + '/' + a + '/' + v + '/' + a + '-' + v + (('-' + classifier) if classifier else '') + '.jar'
    dest = os.path.join(LIB, path.replace('/', os.sep))
    cp_entries.append(dest)
    fabric_cp.append(dest)
    if not os.path.isfile(dest):
        base_url = lib.get('url', 'https://maven.fabricmc.net/')
        if not base_url.endswith('/'):
            base_url += '/'
        dl_tasks.append((base_url + path, dest))

# 3. fabric api
FABAPI = os.path.join(GAME, 'mods', 'fabric-api-0.100.0+1.20.6.jar')
if not os.path.isfile(FABAPI):
    dl_tasks.append(('https://maven.fabricmc.net/net/fabricmc/fabric-api/fabric-api/0.100.0+1.20.6/fabric-api-0.100.0+1.20.6.jar', FABAPI))

# 4. copy Opal.jar
opal_src = os.path.join(BASE, 'dl', 'opal', 'Opal.jar')
opal_dst = os.path.join(GAME, 'mods', 'Opal.jar')
if not os.path.isfile(opal_dst):
    import shutil
    shutil.copy2(opal_src, opal_dst)
    print('copied Opal.jar')

print('download tasks total:', len(dl_tasks))
def task(t):
    url, dest = t
    try:
        fetch(url, dest)
        return (True, os.path.basename(dest), url)
    except Exception as e:
        return (False, os.path.basename(dest), url + ' :: ' + repr(e))
fails = []
with ThreadPoolExecutor(max_workers=8) as ex:
    for ok, nm, info in ex.map(task, dl_tasks):
        if not ok:
            fails.append((nm, info))
            print('FAIL', nm, info)
print('downloads done, failures:', len(fails))

# 5. extract natives
extracted = 0
for j in native_jars:
    if os.path.isfile(j):
        try:
            z = zipfile.ZipFile(j)
            for i in z.infolist():
                if i.filename.lower().endswith(('.dll', '.so', '.dylib')) and '/' not in i.filename:
                    z.extract(i, NAT)
                    extracted += 1
        except Exception as e:
            print('native extract ERR', j, e)
print('natives extracted:', extracted, 'files in NAT:', len(os.listdir(NAT)))
print('NAT sample:', os.listdir(NAT)[:20])

# 6. verify classpath
missing_cp = [p for p in cp_entries if not os.path.isfile(p)]
print('cp entries:', len(cp_entries), 'missing on disk:', len(missing_cp))
for p in missing_cp[:10]:
    print('  MISSING', p)
# 7. write runner files
config = {
    'game_dir': GAME,
    'natives': NAT,
    'classpath': cp_entries + [os.path.join(MC, 'versions', '1.20.6', '1.20.6.jar')],
    'main': profile.get('mainClass', 'net.fabricmc.loader.impl.launch.knot.KnotClient'),
    'patcher': os.path.join(BASE, 'dl', 'opal', 'Opal-Patcher.jar'),
    'mc': MC,
}
json.dump(config, open(os.path.join(RUN, 'launch_config.json'), 'w', encoding='utf-8'), indent=1)
print('wrote launch_config.json')
