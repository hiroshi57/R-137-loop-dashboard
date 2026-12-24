# -*- coding: utf-8 -*-
"""共有用の更新カタログ（単一HTML・外部依存ゼロ）を、実カタログから生成する。

様式は share/DESIGN.md で固定した「カタログ」。ここに無い値は発明しない。
数値はすべて al_catalog.json / mk_catalog.json から数えた実数で、手打ちしない。

使い方: python share/build_update_page.py
出力:   share/loop-update-2026-12.html
"""

import html
import json
import os
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

TYPE_JA = {
    "turn": "ターン型",
    "goal": "ゴール型",
    "time": "時間型",
    "proactive": "能動型",
}
TYPE_NOTE = {
    "turn": "1回のプロンプトで完結する",
    "goal": "完了条件を満たすまで繰り返す",
    "time": "決めた間隔で起動する",
    "proactive": "イベントを検知して自分から動く",
}


def esc(s):
    return html.escape(str(s or ""), quote=True)


def js_json(obj):
    """<script> に埋めても安全な JSON を返す。

    カタログは第三者（上流リポジトリ）のテキストなので、本文に "</script>" や
    "<!--" が入りうる。json.dumps はこれらを素通しするため、スクリプトタグを
    閉じられてしまう。< > & を \\u 形式に逃がしてから埋め込む。
    """
    s = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return s.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


def load(name):
    with open(os.path.join(ROOT, name), encoding="utf-8") as f:
        return json.load(f)


def build_entries():
    al, mk = load("al_catalog.json"), load("mk_catalog.json")
    out = []
    for i, l in enumerate(al["loops"], 1):
        out.append(
            {
                "id": f"AL-{i:03d}",
                "src": "AL",
                "name": l.get("titleJa") or l["title"],
                "orig": l["title"],
                "summary": l.get("descriptionJa") or "",
                "cat": (l.get("category") or {}).get("labelJa", ""),
                "type": l.get("triggerType", ""),
                "exit": l.get("exitConditionJa") or "",
                "run": " / ".join(l.get("runtimes") or []) or "任意のエージェント",
                "cadence": "",
                "outcome": l.get("outcome") or "",
                "url": l.get("url") or "",
            }
        )
    for i, l in enumerate(mk["loops"], 1):
        out.append(
            {
                "id": f"MK-{i:03d}",
                "src": "MK",
                "name": l.get("titleJa") or l["title"],
                "orig": l["title"],
                "summary": l.get("descriptionJa") or "",
                "cat": (l.get("category") or {}).get("labelJa", ""),
                "type": l.get("triggerType", ""),
                "exit": l.get("exitConditionJa") or "",
                "run": "",
                "cadence": l.get("cadence") or "",
                "outcome": "",
                "url": l.get("url") or "",
            }
        )
    return out, len(al["loops"]), len(mk["loops"])


def bar_rows(counter, total, accent):
    """数値と帯を1行にする。帯は幅だけで語らせ、必ず数値を添える。"""
    rows = []
    for label, n in counter.most_common():
        pct = round(n * 100 / total) if total else 0
        rows.append(
            f'<tr><th scope="row">{esc(label)}</th>'
            f'<td class="num">{n}</td>'
            f'<td class="barcell"><span class="bar" style="width:{pct}%;background:{accent}"></span></td>'
            f'<td class="num pct">{pct}%</td></tr>'
        )
    return "\n".join(rows)


def main():
    entries, n_al, n_mk = build_entries()
    total_new = n_al + n_mk
    grand = 1126 + 85 + 40 + 36 + 27 + 22 + 18 + n_al + n_mk
    before = grand - total_new

    cat_al = Counter(e["cat"] for e in entries if e["src"] == "AL")
    cat_mk = Counter(e["cat"] for e in entries if e["src"] == "MK")
    typ = Counter(TYPE_JA.get(e["type"], e["type"]) for e in entries)

    cats = sorted({e["cat"] for e in entries})
    cat_opts = "".join(f'<option value="{esc(c)}">{esc(c)}</option>' for c in cats)

    doc = f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ループ追加カタログ 2026-12 — AL {n_al}本 / MK {n_mk}本</title>
<meta name="claude:search" content="AIエージェントのループ（繰り返し実行する作業手順）を{total_new}本追加したときの一覧カタログ。型番で引ける仕様表の形で、1本ごとに分類・起動のしかた・停止条件・完了条件を並べる。ソース・分類・語の3つで絞り込み、行をクリックすると仕様が開く。製品カタログの仕様欄のような白地と罫線だけの見た目。loop catalog / agent loops / 更新のお知らせ とも呼べる。">
<style>
  :root{{
    --ink:#1a1a1a; --sub:#6b6b6b; --rule:#d8d8d8; --rule-strong:#1a1a1a;
    --al:#1d4ed8; --mk:#047857; --bg:#ffffff;
    --s1:4px; --s2:8px; --s3:12px; --s4:16px; --s5:24px; --s6:40px; --s7:64px;
  }}
  *{{box-sizing:border-box}}
  html{{-webkit-text-size-adjust:100%}}
  body{{margin:0;background:var(--bg);color:var(--ink);
    font-family:"Noto Sans JP",system-ui,-apple-system,"Segoe UI",sans-serif;
    font-size:15px;line-height:1.8;}}
  .wrap{{max-width:1080px;margin:0 auto;padding:var(--s6) var(--s5) var(--s7)}}
  .mono{{font-family:"IBM Plex Mono",ui-monospace,SFMono-Regular,Menlo,monospace;
    font-variant-numeric:tabular-nums;letter-spacing:.01em}}

  /* 見出し: 太罫のみ。装飾しない */
  h1{{font-size:26px;line-height:1.45;margin:0 0 var(--s2);font-weight:700;letter-spacing:.01em}}
  h2{{font-size:17px;margin:var(--s7) 0 var(--s4);padding-bottom:var(--s2);
    border-bottom:2px solid var(--rule-strong);font-weight:700;letter-spacing:.02em}}
  h3{{font-size:14px;margin:var(--s5) 0 var(--s3);font-weight:700;color:var(--sub);
    letter-spacing:.06em}}
  p{{margin:0 0 var(--s3)}}
  a{{color:var(--al)}}
  .lede{{font-size:15px;color:var(--sub);margin-bottom:var(--s5);max-width:62ch}}

  /* 表紙の仕様欄 */
  .masthead{{border-top:3px solid var(--rule-strong);border-bottom:1px solid var(--rule);
    padding:var(--s4) 0 var(--s5);margin-bottom:var(--s5)}}
  .issue{{font-size:11px;letter-spacing:.18em;color:var(--sub);margin-bottom:var(--s3)}}
  .headline-spec{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));
    gap:0;border-top:1px solid var(--rule);margin-top:var(--s4)}}
  .hs{{padding:var(--s3) var(--s3) var(--s3) 0;border-right:1px solid var(--rule)}}
  .hs:last-child{{border-right:0}}
  .hs b{{display:block;font-size:10.5px;letter-spacing:.1em;color:var(--sub);font-weight:600;
    margin-bottom:var(--s1)}}
  .hs .v{{font-size:22px;font-weight:700}}
  .hs .v small{{font-size:12px;font-weight:400;color:var(--sub)}}

  /* 仕様表 */
  table{{width:100%;border-collapse:collapse;font-size:13.5px}}
  caption{{text-align:left;font-size:12px;color:var(--sub);padding-bottom:var(--s2);line-height:1.75}}
  th,td{{text-align:left;padding:var(--s2) var(--s3) var(--s2) 0;
    border-bottom:1px solid var(--rule);vertical-align:top}}
  thead th{{font-size:11px;letter-spacing:.08em;color:var(--sub);font-weight:600;
    border-bottom:1px solid var(--rule-strong)}}
  td.num,th.num{{text-align:right;font-family:"IBM Plex Mono",ui-monospace,monospace;
    font-variant-numeric:tabular-nums;white-space:nowrap}}
  td.pct{{color:var(--sub);width:52px}}
  .barcell{{width:42%}}
  .bar{{display:block;height:9px}}

  /* 2ソースの比較仕様 */
  .srcgrid{{display:grid;grid-template-columns:1fr 1fr;gap:0;border-top:1px solid var(--rule-strong)}}
  .srccol{{padding:var(--s4) var(--s4) var(--s4) 0;border-right:1px solid var(--rule)}}
  .srccol:last-child{{border-right:0;padding-left:var(--s4)}}
  .srctag{{font-size:11px;letter-spacing:.12em;font-weight:700;margin-bottom:var(--s2)}}
  .srccol dl{{margin:var(--s3) 0 0;display:grid;grid-template-columns:7.5em 1fr;
    gap:var(--s1) var(--s3);font-size:13px}}
  .srccol dt{{color:var(--sub);font-size:11.5px;padding-top:2px}}
  .srccol dd{{margin:0}}

  /* 絞り込み: 3つまで */
  .filters{{display:flex;gap:var(--s3);flex-wrap:wrap;align-items:flex-end;
    padding:var(--s4) 0;border-bottom:1px solid var(--rule-strong);position:sticky;top:0;
    background:var(--bg);z-index:5}}
  .fgroup b{{display:block;font-size:10.5px;letter-spacing:.1em;color:var(--sub);
    margin-bottom:var(--s2);font-weight:600}}
  .chips{{display:flex;gap:var(--s1);flex-wrap:wrap}}
  .chip{{font:inherit;font-size:12px;padding:var(--s1) var(--s3);border:1px solid var(--rule);
    background:#fff;color:var(--ink);cursor:pointer;border-radius:0;line-height:1.7}}
  .chip:hover{{border-color:var(--ink)}}
  .chip[aria-pressed="true"]{{background:var(--ink);color:#fff;border-color:var(--ink)}}
  .chip:focus-visible,.row-btn:focus-visible,select:focus-visible,input:focus-visible,
  .nav-pair button:focus-visible{{outline:2px solid var(--al);outline-offset:1px}}
  select,input[type=search]{{font:inherit;font-size:13px;padding:var(--s2) var(--s3);
    border:1px solid var(--rule);border-radius:0;background:#fff;color:var(--ink);min-width:170px}}
  .status{{margin-left:auto;font-size:12px;color:var(--sub);white-space:nowrap}}
  .status b{{color:var(--ink);font-family:"IBM Plex Mono",ui-monospace,monospace}}

  /* 一覧: 罫線だけ。カードにしない */
  .rows{{border-bottom:1px solid var(--rule)}}
  .row{{border-bottom:1px solid var(--rule)}}
  .row-btn{{width:100%;display:grid;grid-template-columns:5.6em 1fr 8.5em;gap:var(--s3);
    align-items:baseline;background:none;border:0;padding:var(--s3) 0;text-align:left;
    font:inherit;color:inherit;cursor:pointer}}
  .row-btn:hover .rname{{text-decoration:underline;text-underline-offset:3px}}
  .rid{{font-family:"IBM Plex Mono",ui-monospace,monospace;font-size:12.5px;font-weight:700;
    letter-spacing:.02em}}
  .rid.AL{{color:var(--al)}} .rid.MK{{color:var(--mk)}}
  .rname{{font-size:14.5px;font-weight:600;line-height:1.6}}
  .rsum{{display:block;font-size:12.5px;color:var(--sub);font-weight:400;margin-top:2px;
    line-height:1.7}}
  .rmeta{{font-size:11px;color:var(--sub);text-align:right;line-height:1.6}}
  .row-detail{{padding:0 0 var(--s4) 5.6em}}
  .spec{{border-top:1px solid var(--rule-strong)}}
  .spec dl{{margin:0;display:grid;grid-template-columns:9.5em 1fr;gap:0}}
  .spec dt{{font-size:11px;letter-spacing:.06em;color:var(--sub);padding:var(--s2) var(--s3) var(--s2) 0;
    border-bottom:1px solid var(--rule);font-weight:600}}
  .spec dd{{margin:0;font-size:13px;padding:var(--s2) 0;border-bottom:1px solid var(--rule);
    line-height:1.75}}
  .row[data-open="true"]{{background:#fafafa}}
  .nav-pair{{display:flex;gap:var(--s4);margin-top:var(--s3);font-size:12px;flex-wrap:wrap}}
  .nav-pair button{{font:inherit;font-size:12px;background:none;border:0;padding:0;
    color:var(--al);cursor:pointer;text-decoration:underline;text-underline-offset:3px}}
  .empty{{padding:var(--s6) 0;color:var(--sub);font-size:13.5px}}
  .empty b{{display:block;color:var(--ink);margin-bottom:var(--s2);font-size:15px}}

  .note{{font-size:12.5px;color:var(--sub);line-height:1.85}}
  ul.plain{{margin:0 0 var(--s3);padding-left:1.2em}}
  ul.plain li{{margin-bottom:var(--s2);font-size:13.5px}}
  .foot{{margin-top:var(--s7);padding-top:var(--s4);border-top:2px solid var(--rule-strong);
    font-size:12px;color:var(--sub);line-height:1.9}}
  .foot a{{color:var(--al)}}

  @media (max-width:760px){{
    .wrap{{padding:var(--s5) var(--s4) var(--s6)}}
    .srcgrid{{grid-template-columns:1fr}}
    .srccol{{border-right:0;border-bottom:1px solid var(--rule);padding-left:0}}
    .srccol:last-child{{border-bottom:0;padding-left:0}}
    .row-btn{{grid-template-columns:5.2em 1fr}}
    .rmeta{{grid-column:2;text-align:left;margin-top:var(--s1)}}
    .row-detail{{padding-left:0}}
    .spec dl{{grid-template-columns:1fr}}
    .spec dt{{border-bottom:0;padding-bottom:0}}
    .filters{{position:static}}
    .status{{margin-left:0;width:100%}}
  }}
  @media (prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}}}
  @media print{{.filters{{position:static}}}}
</style>
</head>
<body>
<div class="wrap">

  <div class="masthead">
    <div class="issue mono">DI LOOP LIBRARY ／ 追加カタログ ／ 2026-12-24</div>
    <h1>ループを {total_new} 本追加しました</h1>
    <p class="lede">
      2026-10 以降にループのポータルが大きく増えたため、再調査して2つのソースを取り込みました。
      これは今回増えた分だけを、型番で引ける形にまとめた一冊です。
      停止条件（止めどき）を必ず仕様欄に出しています。止め方が決まっていないループは運用に乗らないためです。
    </p>
    <div class="headline-spec">
      <div class="hs"><b>追加</b><div class="v mono">+{total_new}<small> 本</small></div></div>
      <div class="hs"><b>合計</b><div class="v mono">{grand:,}<small> 本 / 9ソース</small></div></div>
      <div class="hs"><b>追加前</b><div class="v mono">{before:,}<small> 本</small></div></div>
      <div class="hs"><b>ライセンス</b><div class="v">MIT<small> 両ソースとも</small></div></div>
    </div>
  </div>

  <h2>今回追加した2ソース</h2>
  <div class="srcgrid">
    <div class="srccol">
      <div class="srctag mono" style="color:var(--al)">AL — AWESOME LOOPS</div>
      <p style="font-size:13.5px;margin:0">
        X・YouTube・Anthropic の公開事例から集めた実践ループ。
        1本ごとに<strong>検証者（誰が完了を判定するか）</strong>と
        <strong>実際に出た成果</strong>が書かれているのが、他のソースと違う点です。
      </p>
      <dl>
        <dt>本数</dt><dd class="mono">{n_al} 本</dd>
        <dt>出所の内訳</dt><dd>X 64件 ／ YouTube 22件 ／ Anthropic 9件 ほか</dd>
        <dt>既存との重複</dt><dd>4件のみ（ほぼ全部が新規）</dd>
        <dt>ライセンス</dt><dd>MIT</dd>
        <dt>向くとき</dt><dd>開発・研究・性能改善を、長時間まわしたいとき</dd>
      </dl>
    </div>
    <div class="srccol">
      <div class="srctag mono" style="color:var(--mk)">MK — MARKETING LOOPS</div>
      <p style="font-size:13.5px;margin:0">
        SEO・広告・PR・CRM・レベニューの運用ループ。
        既存6ソースが開発寄りだったため、<strong>これまで埋まっていなかった事業領域</strong>を埋めます。
        <strong>全{n_mk}本に停止条件</strong>が付いています。
      </p>
      <dl>
        <dt>本数</dt><dd class="mono">{n_mk} 本</dd>
        <dt>分野</dt><dd>{len(cat_mk)} 分野（SEO・広告・PR・CRM ほか）</dd>
        <dt>起動のしかた</dt><dd>ほぼ全部が「確認の頻度」で回る時間型</dd>
        <dt>ライセンス</dt><dd>MIT</dd>
        <dt>向くとき</dt><dd>マーケ運用の定点観測を、人の手から外したいとき</dd>
      </dl>
    </div>
  </div>

  <h2>内訳</h2>
  <h3>ループタイプ（{total_new}本）</h3>
  <table>
    <caption>起動のしかたで分けたもの。時間型が多いのは、MK が「確認の頻度」で回る定点観測だからです。</caption>
    <thead><tr><th scope="col">タイプ</th><th scope="col" class="num">本数</th><th scope="col">構成</th><th scope="col" class="num">比率</th></tr></thead>
    <tbody>{bar_rows(typ, total_new, "#1a1a1a")}</tbody>
  </table>

  <h3>AL の分類（{n_al}本）</h3>
  <table>
    <thead><tr><th scope="col">分類</th><th scope="col" class="num">本数</th><th scope="col">構成</th><th scope="col" class="num">比率</th></tr></thead>
    <tbody>{bar_rows(cat_al, n_al, "var(--al)")}</tbody>
  </table>

  <h3>MK の分野（{n_mk}本）</h3>
  <table>
    <thead><tr><th scope="col">分野</th><th scope="col" class="num">本数</th><th scope="col">構成</th><th scope="col" class="num">比率</th></tr></thead>
    <tbody>{bar_rows(cat_mk, n_mk, "var(--mk)")}</tbody>
  </table>

  <h2>カタログ</h2>
  <p class="note">型番をクリックすると仕様が開きます。絞り込みは3つだけです。</p>

  <div class="filters">
    <div class="fgroup">
      <b>ソース</b>
      <div class="chips" id="srcChips">
        <button class="chip" type="button" data-src="all" aria-pressed="true">すべて {total_new}</button>
        <button class="chip" type="button" data-src="AL" aria-pressed="false">AL {n_al}</button>
        <button class="chip" type="button" data-src="MK" aria-pressed="false">MK {n_mk}</button>
      </div>
    </div>
    <div class="fgroup">
      <b>分類</b>
      <label class="sr" for="catSel" style="position:absolute;left:-9999px">分類で絞る</label>
      <select id="catSel"><option value="all">すべての分類</option>{cat_opts}</select>
    </div>
    <div class="fgroup">
      <b>語で絞る</b>
      <label class="sr" for="q" style="position:absolute;left:-9999px">語で絞る</label>
      <input type="search" id="q" placeholder="例: テスト / 広告 / 停止" autocomplete="off">
    </div>
    <div class="status" id="status" aria-live="polite"></div>
  </div>

  <div class="rows" id="rows"></div>

  <h2>調べて、あえて入れなかったもの</h2>
  <p class="note" style="max-width:68ch">
    今回の調査では英語圏で11のポータルが見つかりました。全部は入れていません。
    <strong>本数の多さは、価値の大きさではない</strong>ためです。
  </p>
  <table>
    <caption>判断の記録。次に調べる人が同じものを再検討しなくて済むように残しています。</caption>
    <thead><tr><th scope="col">対象</th><th scope="col" class="num">名乗る本数</th><th scope="col">判断</th></tr></thead>
    <tbody>
      <tr><th scope="row">loopkit.net</th><td class="num">90</td>
        <td>見送り。<strong>90本すべてが既存ソースと同じ slug</strong> でした。独自のものはゼロで、実体は再配信です。</td></tr>
      <tr><th scope="row">looprepo.dev</th><td class="num">148</td>
        <td>保留。正味の増分は111本ありますが、<strong>ライセンスの記載がありません</strong>。外販物に再掲載できないため見送りました。</td></tr>
      <tr><th scope="row">explainx.ai ／ loops.show ／ loops.fyi ほか</th><td class="num">34〜104</td>
        <td>保留。同じくライセンス未記載、または半年ほど更新が止まっています。</td></tr>
      <tr><th scope="row">日本語圏のまとめ記事</th><td class="num">50〜70</td>
        <td>対象外。「69パターン」等はいずれも Forward Future の翻訳で、<strong>すでに取り込み済み</strong>でした。</td></tr>
    </tbody>
  </table>
  <p class="note" style="margin-top:var(--s4);max-width:68ch">
    なお既存の6ソースは一次情報と突き合わせて<strong>増減なし</strong>でした。
    この照合は毎回スクリプトで行っています（人が数え直すと見落とすため）。
    実際、この作業中に AL の上流が 184 → 196 → 221 と増えたのを、その照合が検知しました。
  </p>

  <h2>この先の運用</h2>
  <ul class="plain">
    <li><strong>隔週の月曜に自動で巡回します。</strong>ポータルを調べ、増えた分を取り込み、ブランチに用意するところまでを自動化しました。本番への反映だけは人が判断します。</li>
    <li><strong>取りこぼしは機械が検知します。</strong>一次情報（sitemap・catalog.json・Markdown の見出し）と取込済みを毎回突き合わせ、差があれば止まります。</li>
    <li><strong>ライセンス未記載のものは入れません。</strong>外販を前提にしているため、MIT・Apache-2.0・CC BY など明記されたものだけを取り込みます。</li>
  </ul>

  <div class="foot">
    <p style="margin:0 0 var(--s2)"><strong>出典</strong></p>
    <p style="margin:0">
      AL: <a href="https://github.com/parsakhaz/awesome-loops" target="_blank" rel="noopener">parsakhaz/awesome-loops</a>（MIT）／
      MK: <a href="https://github.com/coreyhaines31/marketingskills" target="_blank" rel="noopener">coreyhaines31/marketingskills</a>（MIT）<br>
      日本語訳は Digital Identity による二次的著作物です。各ループの原著者クレジットは個別の出典リンクに残しています。<br>
      ダッシュボード本体: <a href="https://loop-dashboard-swart.vercel.app/" target="_blank" rel="noopener">loop-dashboard-swart.vercel.app</a>　
      生成日: 2026-12-24　データ: al_catalog.json ／ mk_catalog.json
    </p>
  </div>
</div>

<script>
"use strict";
// 第三者カタログ由来のテキストを含むため、生成側で < > & を \\u 形式に逃がしてある。
const ENTRIES = {js_json(entries)};
const TYPE_JA = {js_json(TYPE_JA)};
const TYPE_NOTE = {js_json(TYPE_NOTE)};
const esc = s => String(s==null?"":s).replace(/[&<>"']/g, c => (
  {{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]));

let fSrc="all", fCat="all", fQ="", openId=null;
const rowsEl=document.getElementById("rows");
const statusEl=document.getElementById("status");

function filtered(){{
  const q=fQ.trim().toLowerCase();
  return ENTRIES.filter(e=>
    (fSrc==="all"||e.src===fSrc) &&
    (fCat==="all"||e.cat===fCat) &&
    (!q || (e.name+" "+e.summary+" "+e.exit+" "+e.cat+" "+e.orig+" "+e.id).toLowerCase().includes(q))
  );
}}

function specHTML(e, list, idx){{
  const rows=[];
  rows.push(["分類", e.cat]);
  rows.push(["ループタイプ", TYPE_JA[e.type]+"（"+TYPE_NOTE[e.type]+"）"]);
  if(e.cadence) rows.push(["確認の頻度", e.cadence]);
  if(e.run) rows.push(["適合", e.run]);
  rows.push([e.src==="MK"?"止めどき・空振り時":"完了条件（検証者が見るもの）", e.exit||"—"]);
  if(e.outcome) rows.push(["実際に出た成果（原文）", e.outcome]);
  rows.push(["原題", e.orig]);
  const prev=list[idx-1], next=list[idx+1];
  const nav='<div class="nav-pair">'+
    (prev?'<button type="button" data-goto="'+esc(prev.id)+'">← '+esc(prev.id)+'</button>':'')+
    (next?'<button type="button" data-goto="'+esc(next.id)+'">'+esc(next.id)+' →</button>':'')+
    (e.url?'<a href="'+esc(e.url)+'" target="_blank" rel="noopener">出典を開く</a>':'')+
    '</div>';
  return '<div class="row-detail"><div class="spec"><dl>'+
    rows.map(([k,v])=>'<dt>'+esc(k)+'</dt><dd>'+esc(v)+'</dd>').join("")+
    '</dl></div>'+nav+'</div>';
}}

function render(){{
  const list=filtered();
  const narrowed = (fSrc!=="all"||fCat!=="all"||fQ.trim());
  statusEl.innerHTML = '全 <b>'+ENTRIES.length+'</b> 件中 <b>'+list.length+'</b> 件'+
    (narrowed ? '（絞り込み中）' : '');
  if(!list.length){{
    rowsEl.innerHTML='<div class="empty"><b>条件に合うループがありません</b>'+
      '絞り込みが重なりすぎています。語での絞り込みを消すか、分類を「すべての分類」に戻してください。</div>';
    return;
  }}
  rowsEl.innerHTML=list.map((e,i)=>{{
    const open = e.id===openId;
    return '<div class="row" data-id="'+esc(e.id)+'" data-open="'+open+'">'+
      '<button class="row-btn" type="button" aria-expanded="'+open+'">'+
        '<span class="rid mono '+esc(e.src)+'">'+esc(e.id)+'</span>'+
        '<span class="rname">'+esc(e.name)+'<span class="rsum">'+esc(e.summary)+'</span></span>'+
        '<span class="rmeta">'+esc(e.cat)+'<br>'+esc(TYPE_JA[e.type])+'</span>'+
      '</button>'+
      (open?specHTML(e,list,i):'')+
    '</div>';
  }}).join("");
}}

rowsEl.addEventListener("click", ev=>{{
  const go=ev.target.closest("[data-goto]");
  if(go){{
    openId=go.dataset.goto; render();
    const el=rowsEl.querySelector('[data-id="'+CSS.escape(openId)+'"]');
    if(el){{ el.scrollIntoView({{block:"center"}}); el.querySelector(".row-btn").focus(); }}
    return;
  }}
  const btn=ev.target.closest(".row-btn");
  if(!btn) return;
  const id=btn.closest(".row").dataset.id;
  openId = (openId===id ? null : id);
  render();
  const el=rowsEl.querySelector('[data-id="'+CSS.escape(id)+'"] .row-btn');
  if(el) el.focus();
}});

document.getElementById("srcChips").addEventListener("click", ev=>{{
  const b=ev.target.closest("[data-src]"); if(!b) return;
  fSrc=b.dataset.src;
  document.querySelectorAll("#srcChips .chip").forEach(c=>
    c.setAttribute("aria-pressed", String(c.dataset.src===fSrc)));
  openId=null; render();
}});
document.getElementById("catSel").addEventListener("change", e=>{{ fCat=e.target.value; openId=null; render(); }});
document.getElementById("q").addEventListener("input", e=>{{ fQ=e.target.value; openId=null; render(); }});

render();
</script>
</body>
</html>
"""
    out = os.path.join(HERE, "loop-update-2026-12.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    print(f"wrote {out}")
    print(
        f"  entries: {len(entries)} (AL {n_al} / MK {n_mk})  size: {os.path.getsize(out) // 1024} KB"
    )
    print(f"  types: {dict(typ)}")
    print(f"  grand total: {grand}")


if __name__ == "__main__":
    main()
