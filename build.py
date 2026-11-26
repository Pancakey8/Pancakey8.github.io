import subprocess
from pathlib import Path
import shutil
from jinja2 import Environment, FileSystemLoader, select_autoescape
from datetime import datetime

release_dir = Path("dist/")
build_dir = Path("build/")
verbose = False

page_env = Environment(
    loader=FileSystemLoader("page"),
    autoescape=select_autoescape(["html", "xml"])
)

def publish_org():
    if verbose:
        print("== Publishing org files ==")
    subprocess.run(["emacs", "--batch", "--load", "publish.el"])

def finalize_build():
    release_dir.mkdir(parents=True, exist_ok=True)
    (release_dir / "static").mkdir(parents=True, exist_ok=True)
    print("== Exporting pages ==")
    for page in Path("build/page/").iterdir():
        if page.is_file():
            print(f'{page} --> {release_dir / page.name}')
            shutil.copy2(page, release_dir / page.name)
    print("== Exporting resources ==")
    for res in Path("static/").iterdir():
        if res.is_file():
            print(f'{res} --> {release_dir / "static" / res.name}')
            shutil.copy2(res, release_dir / "static" / res.name)

post_data = [
    {
        "title": "Dummy post stuff",
        "date": "26/11/2026",
        "read_time": "3 min.",
        "description": "We discuss really important matters about the really important topic of discussion.",
        "tags": ["dummy", "test", "hello"]
    },
    {
        "title": "Less dummy post",
        "date": "24/11/2026",
        "read_time": "8 min.",
        "description": "We discuss really important matters about the really important topic of discussion.",
        "tags": ["test", "programming", "lean4"]
    }
]

def build_pages():
    for post in post_data:
        post["datetime"] = datetime.strptime(post["date"], "%d/%m/%Y").strftime("%Y-%m-%d")
    
    home_template = page_env.get_template("index.html")
    home_render = home_template.render(posts=post_data)
    (build_dir / "page").mkdir(parents=True, exist_ok=True)
    (build_dir / "page" / "index.html").write_text(home_render, encoding="utf-8")

def build():
    publish_org()
    build_pages()
    finalize_build()

if __name__ == "__main__":
    build()
