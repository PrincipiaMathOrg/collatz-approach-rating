"""Verify the extracted Offline edition including its browser, replays and printed IDs."""
from package import *
import subprocess
dest=(root/'tmp'/'handoff').resolve()
assert dest.is_relative_to(root/'tmp')
dest.mkdir(exist_ok=True)
def archive_check():
    assert sha(target.read_bytes())==target.with_suffix('.zip.sha256').read_text('ascii').split()[0]
    with zipfile.ZipFile(target) as z:
        names=z.namelist()
        assert set(names)==set(inputs())|{'SHA256SUMS'}
        for n in names:
            assert (dest/n).resolve().is_relative_to(dest)
            z.extract(n,path=dest)
    def validate(allow_html=False):
        differences=[]
        for line in (dest/'SHA256SUMS').read_text('utf-8').splitlines():
            h,n=line.split('  ')
            if h!=sha((dest/n).read_bytes()):differences.append(n)
        print('Extracted files changed relative to manifest',differences,flush=True)
        assert not differences or allow_html and set(differences)<={'index.html'}
    validate()
    def run(script,*args):
        print('Running',script,flush=True)
        subprocess.run([sys.executable,'-B',script,*args],cwd=dest,check=True,timeout=290)
    for script in ['check_sparse.py','neighbor.py','first_link.py','lean/dyadic.py']:
        run(script)
    validate()
    run('test_atlas.py')
    run('verify_print.py')
    run('build_html.py')
    validate(True)
if __name__=='__main__':archive_check()
