import http.server
import os
import urllib.parse
import re

MARKDOWN_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<style>
  body {{
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, sans-serif;
    max-width: 900px;
    margin: 0 auto;
    padding: 2rem;
    line-height: 1.7;
    color: #1a1a1a;
    background: #fafafa;
  }}
  h1 {{ border-bottom: 2px solid #2563eb; padding-bottom: 0.4rem; color: #1e3a5f; }}
  h2 {{ color: #2563eb; margin-top: 2rem; }}
  h3 {{ color: #1e40af; }}
  h4 {{ color: #3b82f6; }}
  hr {{ border: none; border-top: 1px solid #d1d5db; margin: 2rem 0; }}
  code {{
    background: #f3f4f6;
    padding: 0.15em 0.4em;
    border-radius: 4px;
    font-size: 0.9em;
  }}
  pre {{
    background: #1e293b;
    color: #e2e8f0;
    padding: 1rem;
    border-radius: 8px;
    overflow-x: auto;
    line-height: 1.4;
  }}
  pre code {{
    background: none;
    padding: 0;
    color: inherit;
  }}
  table {{
    border-collapse: collapse;
    width: 100%;
    margin: 1rem 0;
  }}
  th, td {{
    border: 1px solid #d1d5db;
    padding: 0.6rem 1rem;
    text-align: left;
  }}
  th {{
    background: #2563eb;
    color: white;
    font-weight: 600;
  }}
  tr:nth-child(even) {{ background: #f0f4ff; }}
  blockquote {{
    border-left: 4px solid #2563eb;
    margin: 1rem 0;
    padding: 0.5rem 1rem;
    background: #eff6ff;
    color: #1e3a5f;
  }}
  strong {{ color: #1e3a5f; }}
  ul, ol {{ padding-left: 1.5rem; }}
  li {{ margin: 0.3rem 0; }}
  a {{ color: #2563eb; }}
  .back-link {{
    display: inline-block;
    margin-bottom: 1rem;
    color: #2563eb;
    text-decoration: none;
    font-weight: 500;
  }}
  .back-link:hover {{ text-decoration: underline; }}
  @media print {{
    body {{ max-width: 100%; padding: 1rem; }}
    pre {{ white-space: pre-wrap; }}
  }}
</style>
</head>
<body>
<a class="back-link" href="javascript:history.back()">← Back</a>
{content}
</body>
</html>"""


def md_to_html(text):
    lines = text.split('\n')
    html_lines = []
    in_code_block = False
    in_table = False
    in_ul = False
    in_ol = False
    table_rows = []

    def flush_table():
        nonlocal table_rows, in_table
        if not table_rows:
            return ''
        out = '<table>\n'
        for i, row in enumerate(table_rows):
            cells = [c.strip() for c in row.strip('|').split('|')]
            if i == 0:
                out += '<thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in cells) + '</tr></thead>\n<tbody>\n'
            elif i == 1:
                continue
            else:
                out += '<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in cells) + '</tr>\n'
        out += '</tbody></table>\n'
        table_rows = []
        in_table = False
        return out

    def close_list():
        nonlocal in_ul, in_ol
        r = ''
        if in_ul:
            r = '</ul>\n'
            in_ul = False
        if in_ol:
            r = '</ol>\n'
            in_ol = False
        return r

    def inline(t):
        t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
        t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
        t = re.sub(r'\*(.+?)\*', r'<em>\1</em>', t)
        t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', t)
        return t

    i = 0
    while i < len(lines):
        line = lines[i]

        if line.startswith('```'):
            if in_code_block:
                html_lines.append('</code></pre>\n')
                in_code_block = False
            else:
                html_lines.append(flush_table())
                html_lines.append(close_list())
                html_lines.append('<pre><code>')
                in_code_block = True
            i += 1
            continue

        if in_code_block:
            html_lines.append(line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;') + '\n')
            i += 1
            continue

        if '|' in line and not in_code_block:
            if not in_table:
                html_lines.append(close_list())
                in_table = True
            table_rows.append(line)
            i += 1
            continue
        elif in_table:
            html_lines.append(flush_table())

        if line.startswith('#'):
            html_lines.append(close_list())
            level = len(line) - len(line.lstrip('#'))
            level = min(level, 6)
            text = line[level:].strip()
            html_lines.append(f'<h{level}>{inline(text)}</h{level}>\n')
        elif line.strip() == '---':
            html_lines.append(close_list())
            html_lines.append('<hr>\n')
        elif line.startswith('- ') or line.startswith('* '):
            if not in_ul:
                html_lines.append(close_list())
                in_ul = True
                html_lines.append('<ul>\n')
            html_lines.append(f'<li>{inline(line[2:])}</li>\n')
        elif re.match(r'^\d+\.\s', line):
            if not in_ol:
                html_lines.append(close_list())
                in_ol = True
                html_lines.append('<ol>\n')
            text = re.sub(r'^\d+\.\s', '', line)
            html_lines.append(f'<li>{inline(text)}</li>\n')
        elif line.startswith('>'):
            html_lines.append(close_list())
            html_lines.append(f'<blockquote>{inline(line[1:].strip())}</blockquote>\n')
        elif line.strip() == '':
            html_lines.append(close_list())
            html_lines.append('\n')
        else:
            html_lines.append(f'<p>{inline(line)}</p>\n')

        i += 1

    html_lines.append(close_list())
    html_lines.append(flush_table())

    return ''.join(html_lines)


class MarkdownHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        path = urllib.parse.unquote(self.path)
        file_path = os.path.join(os.getcwd(), path.lstrip('/'))

        if path.endswith('.md') and os.path.isfile(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                md_content = f.read()

            title = os.path.basename(file_path)
            first_h1 = re.search(r'^#\s+(.+)', md_content, re.MULTILINE)
            if first_h1:
                title = first_h1.group(1)

            html_body = md_to_html(md_content)
            html = MARKDOWN_TEMPLATE.format(title=title, content=html_body)

            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(html.encode('utf-8'))
        else:
            super().do_GET()


if __name__ == '__main__':
    port = 8000
    server = http.server.HTTPServer(('', port), MarkdownHandler)
    print(f'Serving at http://localhost:{port}/')
    print('Markdown files (.md) render as HTML preview.')
    server.serve_forever()
