import os
import shutil
from pathlib import Path
from serve import md_to_html, MARKDOWN_TEMPLATE

SRC = Path(".")
OUT = Path("_site")

SKIP = {".git", ".github", ".claude", ".venv", "__pycache__", "_site", "picoclaw"}


def build():
    if OUT.exists():
        shutil.rmtree(OUT)

    for root, dirs, files in os.walk(SRC):
        dirs[:] = [d for d in dirs if d not in SKIP]
        rel = Path(root).relative_to(SRC)

        for f in files:
            src_file = Path(root) / f
            dst_dir = OUT / rel
            dst_dir.mkdir(parents=True, exist_ok=True)

            if f.endswith(".md"):
                text = src_file.read_text(encoding="utf-8")
                import re
                title = f
                first_h1 = re.search(r'^#\s+(.+)', text, re.MULTILINE)
                if first_h1:
                    title = first_h1.group(1)
                html_body = md_to_html(text)
                html = MARKDOWN_TEMPLATE.format(title=title, content=html_body)
                (dst_dir / f.replace(".md", ".html")).write_text(html, encoding="utf-8")
            elif f in ("build.py", "serve.py", "serve.bat", "requirements.txt", ".gitignore"):
                continue
            else:
                shutil.copy2(src_file, dst_dir / f)

    print(f"Built site in {OUT}/")


if __name__ == "__main__":
    build()
