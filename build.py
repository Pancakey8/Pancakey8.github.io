import subprocess
from pathlib import Path
import shutil

release_dir = Path("dist/")
verbose = False

def publish_org():
    if verbose:
        print("== Publishing org files ==")
    subprocess.run(["emacs", "--batch", "--load", "publish.el"])

def finalize_build():
    release_dir.mkdir(parents=True, exist_ok=True)
    (release_dir / "static").mkdir(parents=True, exist_ok=True)
    print("== Exporting pages ==")
    for page in Path("page/").iterdir():
        if page.is_file():
            print(f'{page} --> {release_dir / page.name}')
            shutil.copy2(page, release_dir / page.name)
    print("== Exporting resources ==")
    for res in Path("static/").iterdir():
        if res.is_file():
            print(f'{res} --> {release_dir / "static" / res.name}')
            shutil.copy2(res, release_dir / "static" / res.name)

def build():
    publish_org()
    finalize_build()

if __name__ == "__main__":
    build()
