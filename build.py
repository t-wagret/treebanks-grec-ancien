"""Génère index.html à partir du rapport Markdown.  Usage : python3 build.py  (pip install markdown)"""
from pathlib import Path
import markdown

SRC = Path(__file__).parent / "reports" / "Treebanks du grec ancien.md"
md = markdown.Markdown(extensions=["tables", "toc", "sane_lists"], extension_configs={"toc": {"toc_depth": "2-3"}})
body = md.convert(SRC.read_text(encoding="utf-8"))
assert "<table>" in body and md.toc_tokens, "rapport sans tableau ou sans titres : conversion suspecte"
# les tableaux larges défilent dans leur propre cadre, pas la page
body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")

CSS = """
:root{--bg:#fbfaf7;--fg:#1d1d1b;--mut:#66635c;--line:#dcd8ce;--acc:#8a3b12;--th:#f0ece2}
@media(prefers-color-scheme:dark){:root{--bg:#191917;--fg:#e9e6df;--mut:#a09c92;--line:#3a3833;--acc:#e0a070;--th:#26251f}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.6 Georgia,"Times New Roman",serif}
.wrap{display:grid;grid-template-columns:19rem minmax(0,1fr);max-width:96rem;margin:auto}
nav{position:sticky;top:0;align-self:start;max-height:100vh;overflow:auto;padding:1.5rem 1rem;font:14px/1.4 system-ui,sans-serif;border-right:1px solid var(--line)}
nav ul{list-style:none;margin:0;padding-left:.9rem}nav>.toc>ul{padding:0}nav li{margin:.3rem 0}
nav a{color:var(--mut);text-decoration:none}nav a:hover{color:var(--acc)}
main{padding:2rem 2.5rem 6rem;min-width:0}
main>p,main>ul,main>ol,main>h1,main>h2,main>h3,main>h4,main>blockquote{max-width:48rem}
h1,h2,h3,h4{font-family:system-ui,sans-serif;line-height:1.25;text-wrap:balance}
h2{margin-top:3.5rem;padding-top:1rem;border-top:2px solid var(--line)}h3{margin-top:2.2rem;color:var(--acc)}
a{color:var(--acc)}
.tw{overflow-x:auto;margin:1.2rem 0;border:1px solid var(--line)}
table{border-collapse:collapse;font:14px/1.45 system-ui,sans-serif;min-width:100%}
th,td{padding:.5rem .7rem;border:1px solid var(--line);vertical-align:top;text-align:left;min-width:9rem}
th{background:var(--th);position:sticky;top:0}
code{font-size:.88em;background:var(--th);padding:.05em .3em;border-radius:3px}
blockquote{margin-left:0;padding-left:1rem;border-left:3px solid var(--line);color:var(--mut)}
@media(max-width:60rem){.wrap{display:block}nav{position:static;max-height:none;border-right:0;border-bottom:1px solid var(--line)}main{padding:1.2rem}}
"""

html = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Treebanks du grec ancien — état de l'art pour l'harmonisation</title>
<style>{CSS}</style></head>
<body><div class="wrap"><nav aria-label="Sommaire">{md.toc}</nav><main>{body}</main></div></body></html>
"""
(Path(__file__).parent / "index.html").write_text(html, encoding="utf-8")
print("index.html écrit :", len(html) // 1024, "Ko")
