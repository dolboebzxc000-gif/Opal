import zipfile, os, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
src = os.path.join(os.environ.get('TEMP', '.'), 'opencode', 'dl', 'opal', 'Opal-Patcher.jar')
dst = os.path.dirname(src) and os.path.join(os.path.dirname(src), 'Opal-Patcher-noasm.jar')
skip = ('org/objectweb/asm/',)
z = zipfile.ZipFile(src)
out = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
kept = 0; removed = 0
for i in z.infolist():
    if i.filename.startswith(skip):
        removed += 1
        continue
    data = z.read(i.filename)
    out.writestr(i, data)
    kept += 1
out.close()
print('wrote', dst, 'kept', kept, 'removed', removed, 'size', os.path.getsize(dst))
# kill old game jvm
try:
    pid = int(open(os.path.join(os.environ.get('TEMP', '.'), 'opencode', 'opal_run', 'pid.txt')).read().strip())
    import subprocess
    r = subprocess.run(['taskkill', '/PID', str(pid), '/T', '/F'], capture_output=True, text=True)
    print('taskkill pid', pid, 'rc', r.returncode, r.stdout.strip(), r.stderr.strip())
except Exception as e:
    print('kill err', e)
