import os, sys, json, subprocess, time
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
BASE = os.path.join(os.environ.get('TEMP', '.'), 'opencode')
RUN = os.path.join(BASE, 'opal_run')
cfg = json.load(open(os.path.join(RUN, 'launch_config.json'), encoding='utf-8'))
MC = cfg['mc']
JAVA = os.path.join(os.environ['JAVA_HOME'], 'bin', 'java.exe') if os.environ.get('JAVA_HOME') else 'java'
if not os.path.isfile(JAVA):
    JAVA = 'java'
logcfg = os.path.join(MC, 'assets', 'log_configs', 'client-1.12.xml')
args = [
    JAVA, '-Xms512M', '-Xmx2G',
    '-Djava.library.path=' + cfg['natives'],
    '-Dminecraft.launcher.brand=TLauncher', '-Dminecraft.launcher.version=2.9',
    '-DFabricMcEmu=net.minecraft.client.main.Main',
    '-javaagent:' + cfg['patcher'],
]
if os.path.isfile(logcfg):
    args.append('-Dlog4j.configurationFile=' + logcfg)
args += [
    '-cp', ';'.join(cfg['classpath']),
    cfg['main'],
    '--username', 'recovereded',
    '--version', '1.20.6',
    '--gameDir', cfg['game_dir'],
    '--assetsDir', os.path.join(MC, 'assets'),
    '--assetIndex', '16',
    '--uuid', '434205099acd444898e26a0f5080f405',
    '--accessToken', '0',
    '--userType', 'legacy',
    '--versionType', 'release',
]
out = open(os.path.join(RUN, 'stdout.log'), 'wb')
err = open(os.path.join(RUN, 'stderr.log'), 'wb')
p = subprocess.Popen(args, cwd=cfg['game_dir'], stdout=out, stderr=err, stdin=subprocess.DEVNULL)
print('started pid', p.pid, flush=True)
open(os.path.join(RUN, 'pid.txt'), 'w').write(str(p.pid))
wait = int(sys.argv[1]) if len(sys.argv) > 1 else 45
t0 = time.time()
while time.time() - t0 < wait:
    rc = p.poll()
    if rc is not None:
        print('exited early rc=%s after %.1fs' % (rc, time.time() - t0), flush=True)
        break
    time.sleep(1)
print('alive at %.1fs: %s' % (time.time() - t0, p.poll() is None), flush=True)
for f in ['stdout.log', 'stderr.log']:
    path = os.path.join(RUN, f)
    data = open(path, 'rb').read().decode('utf-8', 'replace')
    lines = data.splitlines()
    print('==== %s (%d lines) ====' % (f, len(lines)))
    print('\n'.join(lines[-40:]))
# screenshot
try:
    from PIL import ImageGrab
    img = ImageGrab.grab()
    sp = os.path.join(RUN, 'shot_%d.png' % int(time.time()))
    img.save(sp)
    print('screenshot', sp, img.size)
except Exception as e:
    print('screenshot ERR', repr(e))
