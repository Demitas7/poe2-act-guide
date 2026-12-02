"""Build the four Pages documents and a self-contained offline edition."""
from checklist import checklist
from html import escape
from pathlib import Path
import re

src = Path(__file__).resolve().parent
out = src.parent
mob = 'https://mobalytics.gg/poe-2/guides/'
sources = {
    1: [('Act 1の進行例', mob+'act-1-guide-guythatdies')],
    2: [('角笛と3地域の進行', 'https://poe2-build-navi-jp.github.io/guides/act-2-walkthrough/'),('ビルド別の選択例 · Raven’s Flock','https://mobalytics.gg/poe-2/builds/ravens-flock-disciple-of-bodach-spud-the-king'),('ビルド別の選択例 · Witchhunter','https://mobalytics.gg/poe-2/builds/explosive-witchhunter')],
    3: [('Act 3のエリア進行',mob+'campaign-layout-act-3'),('毒の霊薬の表記差','https://redfreshet.com/poe2-act3-walkthrough-permanent-rewards/')],
    4: [('島の捜索と終盤のクエスト','https://poe2db.tw/jp/The_Search'),('鮫のヒレと選択報酬','https://poe2db.tw/jp/Tribal_Medicine')]
}
css = """
*{box-sizing:border-box}html{scroll-padding-top:5rem}body{margin:0;background:#121a19;color:#e6e7df;font:1rem/1.85 system-ui,sans-serif}a{color:#aee2cc;text-underline-offset:.2em}a:focus-visible,summary:focus-visible{outline:3px solid #f5cb80}header{border-bottom:1px solid #34453f;background:#192421}header div,main,nav div{max-width:880px;margin:auto;padding:0 22px}header div{display:flex;align-items:center;justify-content:space-between;gap:1rem;min-height:52px}header b{font-family:Georgia,serif;font-weight:normal;letter-spacing:.08em;color:#dbbc81}small{font-size:.8rem;color:#bbc4b8}nav{position:sticky;top:0;background:#17231ff5;z-index:3;border-bottom:1px solid #435046}nav div{display:flex;gap:6px}nav a{flex:1;text-align:center;text-decoration:none;padding:10px;color:#bfcfc5}nav a[aria-current]{border-bottom:3px solid #e4bd7c;color:#ffe0a6}main{padding-bottom:56px}.hero{padding:40px 0 20px;border-bottom:1px solid #435046}.eyebrow{color:#d6b97d;letter-spacing:.12em;font:1rem Georgia,serif}h1,h2{font-family:Georgia,'Yu Mincho',serif;line-height:1.45;text-wrap:balance}h1{font-size:clamp(1.8rem,5vw,3rem);margin:10px 0 14px}h2{margin:0 0 .55em;font-size:1.35rem}p{margin:.5em 0}.herotext{max-width:44em;color:#d0d8ce}.area{position:relative;padding:24px 0 24px 23px;border-left:1px solid #425a50;margin-left:6px}.area:before{content:'';position:absolute;left:-5px;top:35px;width:8px;height:8px;background:#80a18f;transform:rotate(45deg)}.area+.area{border-top:1px solid #2c3934}.tip{padding:12px 16px;margin-top:14px;border-left:3px solid #c2a26f;background:#232e27}.tip strong{color:#f2cf8f;display:block;font-size:.9rem}.index{margin:18px 0 24px;border:1px solid #43564b;border-radius:4px;padding:8px 15px}.index summary{cursor:pointer;color:#d5decf;padding:4px}.index ul{columns:2;margin:10px 0;padding-left:22px}.index li{break-inside:avoid;margin:.25em}.decisions{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}.decisions a,.next{border:1px solid #6c775d;border-radius:3px;padding:6px 12px;text-decoration:none;font-size:.9rem;color:#f0d49f}.foot{margin:24px 0;color:#c2cabe}.foot a{display:block;width:fit-content}.next{display:inline-block;margin-top:12px}@media(max-width:600px){.index ul{columns:1}header div,main,nav div{padding-left:16px;padding-right:16px}header b{font-size:.92rem}.hero{padding-top:24px}.area{padding-left:16px}.area h2{font-size:1.18rem}.tip{padding:10px 12px}}"""
css += """
.choice h3{margin:0;color:#f2cf8f}.choice ul{padding-left:1.3em}.choice li+li{margin-top:.5em}.choice table{width:100%;border-collapse:collapse}.choice th,.choice td{text-align:left;padding:.3em;border-bottom:1px solid #455248}.choice summary{cursor:pointer;color:#aee2cc;padding:.4em 0}.choice-mark{color:#f2cf8f}
.checklist{margin:2rem 0;padding:clamp(16px,4vw,30px);border:1px solid #536857;border-radius:5px;background:#19231f}
.checklist h3{margin-bottom:.3em}.checklist output{color:#ebce96}.checklist label{display:flex;align-items:flex-start;gap:.8em;padding:.7em 0;border-top:1px solid #34453f;cursor:pointer}
.checklist input{width:1.25em;height:1.25em;margin-top:.45em;accent-color:#aee2cc;flex:none}.checklist small{display:block}.checklist .storage-note{display:inline}.checklist label:has(:checked) b{color:#a4b5a9}
"""
script = (src / 'checklist.js').read_text()
acts=[]
for n in range(1,5):
    first,*pieces=(src/f'act{n}.md').read_text().strip().split('\n## ')
    title,desc=first.split('\n',1)
    sections=[]
    for i,piece in enumerate(pieces,1):
        name,body=piece.strip().split('\n',1)
        sections.append((f'a{n}-area{i}',name,body))
    acts.append((title[2:],desc.strip(),sections))
def html(actnums,offline=False):
    parts=['<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>PoE2 アクトラン手帖｜'+('Act 1–4' if offline else f'Act {actnums[0]}')+'</title><style>'+css+'</style><header><div><b>PoE2 アクトラン手帖</b><small>全クラス共通</small></div></header>']
    for n in actnums:
        title,desc,sections=acts[n-1]
        nav=''.join(f'<a href="{("#act"+str(j)) if offline else ("index.html" if j==1 else f"act{j}.html")}"'+(' aria-current="page"' if j==n else '')+f'>Act {j}</a>' for j in range(1,5))
        parts.append(f'<div id="act{n}"><nav aria-label="Actを選ぶ"><div>{nav}</div></nav><main><div class="hero"><div class="eyebrow">ACT {n} / 4</div><h1>{title}</h1><p class="herotext">{escape(desc)}</p><small>パッチ 0.5.5 · 常設キャンペーン · 資料確認 2026年12月1日</small></div>')
        shortcuts=''.join(f'<a href="#{key}">{name.split("・")[0]}の選択</a>' for key,name,body in sections if '選択｜' in body or '恒久選択｜' in body)
        parts.append('<div class="decisions">'+shortcuts+f'<a href="#check-act{n}">クリア時の確認</a></div><details class="index"><summary>現在のエリアを探す</summary><ul>'+''.join(f'<li><a href="#{key}">{name}</a></li>' for key,name,body in sections)+'</ul></details>')
        for key,name,body in sections:
            parts.append(f'<section class="area" id="{key}"><h2>{name}</h2>')
            for line in body.splitlines():
                if '｜' in line:
                    tag,txt=line.split('｜',1)
                    if tag == '恒久選択':
                        parts.append((src / 'choices' / f'{txt}.html').read_text())
                        continue
                    parts.append(f'<div class="tip"><strong>{tag}</strong>{escape(txt)}</div>')
                else: parts.append(f'<p>{escape(line)}</p>')
            parts.append('</section>')
        parts.append(checklist(n))
        nextref=f'#act{n+1}' if offline else f'act{n+1}.html'
        parts.append((f'<a class="next" href="{nextref}">Act {n+1}へ進む</a>' if n<4 else '<p>Act 4クリア。ここでガイドは終了です。</p>')+'<details class="foot"><summary>参照した攻略資料</summary>')
        for label,url in [('0.5.5版 · キャンペーンの進行','https://pathofexile.gg/campaign/'),('0.5.5版 · 恒久報酬と選び直し','https://gamers.wiki/en/games/path-of-exile-2/lists/poe-2-permanent-stat-rewards-checklist'),('Mobalytics · 報酬の参考資料',mob+'0-5-campaign-checklist-stats-rewards-skillpoints-and-more'),('PoE2DB · エリア名と報酬',f'https://poe2db.tw/jp/Act_{n}')]+sources[n]:
            parts.append(f'<a href="{url}">{label}</a>')
        parts.append('</details></main></div>')
    return ''.join(parts)+'<script>'+script+'</script></html>'
for n in range(1,5):
    (out/('index.html' if n==1 else f'act{n}.html')).write_text(html([n]))
(out.parent/'poe2-act-guide.html').write_text(html(range(1,5),True))
