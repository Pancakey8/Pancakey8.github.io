import subprocess
from pathlib import Path
import shutil
from jinja2 import Environment, FileSystemLoader, select_autoescape
from datetime import datetime
import re

release_dir = Path("dist/")
build_dir = Path("build/")
verbose = True

def log(*args):
    if verbose:
        print(*args)

page_env = Environment(
    loader=FileSystemLoader("page"),
    autoescape=select_autoescape(["html", "xml"])
)

def publish_org():
    log("== Publishing org files ==")
    subprocess.run(["emacs", "--batch", "--load", "publish.el"])

def finalize_build():
    release_dir.mkdir(parents=True, exist_ok=True)
    (release_dir / "static").mkdir(parents=True, exist_ok=True)
    log("== Exporting pages ==")
    for page in Path("build/page/").iterdir():
        if page.is_file():
            log(f'  {page} --> {release_dir / page.name}')
            shutil.copy2(page, release_dir / page.name)
            post_dir = Path("build/page/post")
            log(f'  {post_dir} --> {release_dir / "post"}')
            shutil.copytree(post_dir, release_dir / "post", dirs_exist_ok=True)
            log("== Exporting resources ==")
    for res in Path("static/").iterdir():
        if res.is_file():
            log(f'  {res} --> {release_dir / "static" / res.name}')
            shutil.copy2(res, release_dir / "static" / res.name)

post_data = [
    {
        "title": "Dummy post stuff",
        "date": "26/11/2026",
        "read_time": "3 min.",
        "description": "We discuss really important matters about the really important topic of discussion.",
        "tags": ["dummy", "test", "hello"],
        "url": "#",
        "file": None
    },
    {
        "title": "Less dummy post",
        "date": "24/11/2026",
        "read_time": "8 min.",
        "description": "We discuss really important matters about the really important topic of discussion.",
        "tags": ["test", "programming", "lean4"],
        "url": "#",
        "file": None
    }
]

bulletin_data = {
    "text": """
    This week, I'm burnt out from working on a Lisp. Turns out,
    homoiconicity is only the user experience 😓.
    """,
    "photo_low": "https://ik.imagekit.io/u58rlfvfm/DSC_0056.JPG?tr=w-1600,q-80",
    "photo_full": "https://ik.imagekit.io/u58rlfvfm/DSC_0056.JPG",
    "photo_alt": "Colors of autumn"
}

work_data = [
    {
        "title": "Mold",
        "description": """
        Mold is a strongly typed, synchronous dataflow language. Mold
        describes computation as relations between formulas,
        evaluating changes across discrete steps called ticks.
        """,
        "repo_name": "mold"
    },
    {
        "title": "PBoard",
        "description": """
        PBoard is a collaborative whiteboard program.
        It implements a custom UDP-based peer-to-peer network protocol
        to reliably replicate whiteboard data to each peer, tested for
        long periods of disconnectivity and high network jitter.
        """,
        "repo_name": "pboard"
    }
]

meta_regex = re.compile(r"^#\+(\w+):\s*(.*)$")

def parse_meta(path):
    data = {}
    data["url"] = f"post/{path.stem}.html"
    data["file"] = path
    with path.open(encoding="utf-8") as f:
        for line in f:
            stripped = line.strip()
            if not stripped:
                break
            pat = meta_regex.match(stripped)
            if not pat:
                break
            k, v = pat.group(1).lower(), pat.group(2).strip()
            if k == "tags":
                data["tags"] = v.split() if v else []
            else:
                data[k] = v
    return data

def parse_post_data():
    log("== Parsing posts ==")
    for post in Path("post/").iterdir():
        if post.is_file():
            data = parse_meta(post)
            post_data.append(data)
            log(f"  {post} --> {data}")

def build_pages():
    log("== Rendering HTML templates ==")
    for post in post_data:
        post["datetime"] = datetime.strptime(post["date"], "%d/%m/%Y").strftime("%Y-%m-%d")

    (build_dir / "page").mkdir(parents=True, exist_ok=True)
    
    home_template = page_env.get_template("index.html")
    home_render = home_template.render(posts=post_data, works=work_data, bulletin=bulletin_data)
    log("  index.html")
    (build_dir / "page" / "index.html").write_text(home_render, encoding="utf-8")

    (build_dir / "page" / "post").mkdir(parents=True, exist_ok=True)

    post_template = page_env.get_template("post.html")
    for post in post_data:
        if post["file"] is None:
            continue
        post_contents = (build_dir / "stage" / "post" / f"{post['file'].stem}.html").read_text(encoding="utf-8")
        post_render = post_template.render(post=post, contents=post_contents)
        log(f"  post/{post['file'].stem}.html")
        (build_dir / "page" / "post" / f"{post['file'].stem}.html").write_text(post_render, encoding="utf-8")

def build():
    publish_org()
    parse_post_data()
    build_pages()
    finalize_build()

if __name__ == "__main__":
    build()
