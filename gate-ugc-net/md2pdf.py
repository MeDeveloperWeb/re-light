import sys, pathlib, asyncio
from markdown_it import MarkdownIt
from playwright.async_api import async_playwright

src = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2])

md = MarkdownIt("commonmark", {"html": True}).enable("table")
body_html = md.render(src.read_text(encoding="utf-8"))

html = r"""<!doctype html>
<html><head><meta charset="utf-8">
<title>notes</title>
<script>
MathJax = {
  tex: {inlineMath: [['$','$'],['\\(','\\)']], displayMath: [['$$','$$'],['\\[','\\]']]},
  svg: {fontCache: 'global'},
  startup: {typeset: true}
};
</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js"></script>
<style>
  body{font-family:Georgia,serif;max-width:780px;margin:40px auto;padding:0 24px;color:#111;line-height:1.55}
  h1{border-bottom:2px solid #333;padding-bottom:.3em}
  h2{border-bottom:1px solid #999;padding-bottom:.2em;margin-top:1.8em}
  h3{margin-top:1.4em}
  code{background:#f4f4f4;padding:1px 4px;border-radius:3px;font-size:.92em}
  pre{background:#f4f4f4;padding:10px;border-radius:4px;overflow-x:auto}
  blockquote{border-left:3px solid #aaa;margin:0;padding:.2em 1em;color:#555}
  table{border-collapse:collapse;margin:1em 0}
  th,td{border:1px solid #bbb;padding:6px 10px;text-align:left}
  th{background:#eee}
  mjx-container[display="true"]{margin:.8em 0}
</style></head><body>
""" + body_html + "</body></html>"

tmp = src.with_suffix(".tmp.html")
tmp.write_text(html, encoding="utf-8")

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto("file:///" + str(tmp.resolve()).replace("\\","/"), wait_until="networkidle")
        # wait for MathJax to finish typesetting
        await page.evaluate("() => window.MathJax ? MathJax.startup.promise : Promise.resolve()")
        await page.pdf(path=str(out), format="A4", margin={"top":"20mm","bottom":"20mm","left":"18mm","right":"18mm"}, print_background=True)
        await browser.close()
    tmp.unlink()
    print("wrote", out)

asyncio.run(run())
