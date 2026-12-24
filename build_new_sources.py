# -*- coding: utf-8 -*-
"""新規2ソース（AL: Awesome Loops / MK: Marketing Loops）を取り込んでカタログ化する。

- AL: parsakhaz/awesome-loops の catalog.json（184本・MIT）
- MK: coreyhaines31/marketingskills の marketing-loops カタログ（61本・MIT）

既存6ソースと同じスキーマに正規化する。日本語訳は ja_new_sources.py から合流させる。
再実行しても同じ結果になる（翻訳は別ファイルに持つ）。

使い方: python build_new_sources.py
"""

import json, os, re, sys, urllib.request

sys.stdout.reconfigure(encoding="utf-8")
UA = {"User-Agent": "Mozilla/5.0 (loop-dashboard builder)"}

AL_URL = "https://raw.githubusercontent.com/parsakhaz/awesome-loops/main/catalog.json"
MK_URL = (
    "https://raw.githubusercontent.com/coreyhaines31/marketingskills/main/"
    "skills/marketing-loops/references/loop-catalog.md"
)
MK_HTML = "https://github.com/coreyhaines31/marketingskills"


def fetch(url, timeout=90):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", str(s or "").lower()).strip("-")
    return re.sub(r"-+", "-", s)[:80] or "loop"


def aslist(v):
    """catalog.json は配列を "['a', 'b']" の文字列で持つことがある"""
    if isinstance(v, list):
        return [str(x) for x in v if str(x).strip()]
    s = str(v or "").strip()
    if not s:
        return []
    if s.startswith("["):
        try:
            import ast

            out = ast.literal_eval(s)
            if isinstance(out, (list, tuple)):
                return [str(x) for x in out if str(x).strip()]
        except Exception:
            pass
    return [s]


# ---------------------------------------------------------------- 分類
# index.html / audit_quality.py の classifyLoopType と整合する4タイプへ寄せる。
_PRO = [
    "monitor",
    "telemetry",
    "incident",
    "production",
    "continuously",
    "triage",
    "unattended",
    "on failure",
    "alerting",
    " live ",
    "streaming",
    "24/7",
    "watch ",
    "sentry",
    "pager",
    "on-call",
    "alert",
]
_SCHED = [
    "scheduled",
    "every ",
    "nightly",
    " daily",
    "weekly",
    "hourly",
    "monthly",
    "on a schedule",
    "cron",
    " cadence",
    "periodic",
    "recurring",
    "overnight",
    "quarterly",
    "per sprint",
]
_GOAL = [
    "until",
    "passes",
    "tests pass",
    "threshold",
    " score",
    "coverage",
    "acceptance",
    "checklist",
    "verify",
    "converge",
    "benchmark",
    "regression",
    "green",
    "zero ",
    "100%",
    "budget",
]

# --- 厳密版の判定 -----------------------------------------------------------
# 旧版は部分一致だったため誤判定が多かった（実測）:
#   "every " 104件 … 中身は "every candidate / every iteration" で時間ではない
#   "production" 30件 … 「本番コードを直す」の意味で、本番監視ではない
#   " live " 27件 … 「live site」等。常時監視とは限らない
# そのため、時間語は必ず時間の単位を伴うことを要求し、監視語は監視の文脈を要求する。
RE_TIME = re.compile(
    r"\b(?:every\s+(?:\d+\s*)?(?:second|minute|hour|day|night|week|month|morning|sprint)s?"
    r"|nightly|overnight|daily|weekly|hourly|monthly|quarterly"
    r"|cron\b|on a schedule|scheduled\s+(?:run|job|task|sweep)"
    r"|periodic(?:ally)?|recurring|at a (?:fixed|set) (?:interval|cadence))\b"
)
RE_PRO = re.compile(
    r"\b(?:monitors?\b|monitoring\b|telemetry|incident|on-call|pagerduty|pager\b"
    r"|alerts?\b|alerting|watch(?:es|ing)?\s+for|continuously\s+(?:watch|monitor|scan|poll)"
    r"|unattended|24/7|streaming\s+(?:log|event)|sentry"
    r"|on\s+failure|when\s+\w+\s+fails|webhook)\b"
)
RE_GOAL = re.compile(
    r"\b(?:until\b|converges?|convergence|tests?\s+pass|threshold|coverage"
    r"|acceptance|green\b|zero\b|100%|benchmark|regressions?|hill-?climb"
    r"|score\b|passes\b|verifier?\b|verified\b)\b"
)
# MK の "Check cadence" に書かれる値。
# "Every 15–30 minutes" のように全角ダッシュで範囲を書く例があるため、数値範囲も拾う。
RE_CADENCE_TIME = re.compile(
    r"\b(?:daily|weekly|monthly|quarterly|hourly|nightly|per sprint|annually|biweekly"
    r"|every\s+[\d\s‐-―-]*(?:second|minute|hour|day|week|month)s?)\b"
)


def classify(blob, cadence=""):
    """4タイプ（turn / goal / time / proactive）へ寄せる。

    優先順位は「明示のスケジュール > 明示のイベント/監視 > 完了条件 > 単発」。
    明示の時間指定がいちばん強い信号なので先に見る。
    """
    b = " " + str(blob or "").lower() + " "
    c = str(cadence or "").lower()
    # MK は "Check cadence" を持つ。これが最も確かな信号
    if c:
        if "continuous" in c or "real-time" in c or "realtime" in c:
            return "proactive"
        if RE_CADENCE_TIME.search(c):
            return "time"
        if "per " in c or "each " in c or "on " in c:
            return "proactive"
    if RE_TIME.search(b):
        return "time"
    if RE_PRO.search(b):
        return "proactive"
    if RE_GOAL.search(b):
        return "goal"
    return "turn"


# ---------------------------------------------------------------- AL
AL_CAT_JA = {
    "01-delusional-mega-prompts": "超大型プロンプト",
    "02-performance-swarms": "性能最適化",
    "03-architecture-and-purges": "アーキテクチャ整理",
    "04-verification-and-security": "検証とセキュリティ",
    "05-autoresearch-and-science": "自律研究・科学",
    "06-shipping-and-ci-loops": "出荷とCI",
    "07-growth-ops-and-personal": "グロース・業務",
}
AMBITION_JA = {
    "everyday": "日常",
    "production": "実務",
    "high": "高負荷",
    "moonshot": "野心的",
    "delusional": "無謀",
    "frontier": "最前線",
}


def build_al():
    d = json.loads(fetch(AL_URL))
    items = d["loops"]
    cats, seen = [], set()
    for c in d.get("categories", []):
        cid = c["id"]
        if cid in seen:
            continue
        seen.add(cid)
        cats.append(
            {
                "slug": cid,
                "label": c.get("title", cid),
                "labelJa": AL_CAT_JA.get(cid, c.get("title", cid)),
            }
        )
    loops, used = [], set()
    for n, it in enumerate(items, 1):
        slug = slugify(it.get("id") or it.get("title"))
        base = slug
        k = 2
        while slug in used:
            slug = f"{base}-{k}"
            k += 1
        used.add(slug)
        cid = it.get("category", "")
        blob = " ".join(
            str(it.get(k2, ""))
            for k2 in ("title", "tagline", "prompt", "verifier", "outcome")
        )
        loops.append(
            {
                "number": f"{n:03d}",
                "slug": slug,
                "title": (it.get("title") or "").strip(),
                "titleJa": "",
                "url": it.get("source_url")
                or "https://github.com/parsakhaz/awesome-loops",
                "category": {
                    "slug": cid,
                    "label": cid,
                    "labelJa": AL_CAT_JA.get(cid, cid),
                },
                "author": (it.get("author") or "awesome-loops").strip(),
                "ambition": it.get("ambition", ""),
                "ambitionJa": AMBITION_JA.get(it.get("ambition", ""), ""),
                "runtimes": aslist(it.get("runtimes")),
                "channels": aslist(it.get("channels")),
                "triggerType": classify(blob),
                "description": (it.get("tagline") or "").strip(),
                "descriptionJa": "",
                # 上流の outcome は「停止条件」ではなく「実際に出た成果・反響」だった
                # （例: "49.5k views, 1.1k bookmarks on X"）。完了条件は verifier が担う。
                "exitCondition": (it.get("verifier") or "").strip(),
                "exitConditionJa": "",
                "outcome": (it.get("outcome") or "").strip(),
                "outcomeJa": "",
                "kickoffPrompt": (it.get("prompt") or "").strip(),
                "receipts": aslist(it.get("receipts")),
                "keywords": aslist(it.get("tags")),
            }
        )
    return {
        "schemaVersion": 1,
        "name": "Awesome Loops",
        "publisher": "parsakhaz/awesome-loops",
        "license": "MIT",
        "description": "X・YouTube・Anthropic 由来の実践ループ184本（検証者と成果の定義つき・日本語訳付き）",
        "url": "https://github.com/parsakhaz/awesome-loops",
        "sourceUpdatedAt": d.get("updated_at", ""),
        "loopCount": len(loops),
        "categories": cats,
        "loops": loops,
    }


# ---------------------------------------------------------------- MK
MK_SEC_JA = {
    "SEO & Content": "SEO・コンテンツ",
    "Paid": "運用型広告",
    "Earned, Social & Partnerships": "PR・SNS・提携",
    "Outbound": "アウトバウンド",
    "Activation": "アクティベーション",
    "Retention": "リテンション",
    "Revenue": "レベニュー",
    "Referral & Advocacy": "紹介・アドボカシー",
    "Ongoing Ops / Meta": "運用・メタ",
}


def _field(body, name):
    """- **Name**: value   （次の - ** まで、複数行も拾う）"""
    m = re.search(
        r"^-\s+\*\*" + re.escape(name) + r"\*\*\s*:?\s*(.*?)(?=\n-\s+\*\*|\Z)",
        body,
        re.S | re.M,
    )
    return re.sub(r"\s*\n\s*", " ", m.group(1)).strip() if m else ""


def _steps(body):
    m = re.search(
        r"^-\s+\*\*Loop body\*\*\s*:?\s*\n(.*?)(?=\n-\s+\*\*|\Z)", body, re.S | re.M
    )
    if not m:
        return []
    return [
        re.sub(r"\s+", " ", s).strip()
        for s in re.findall(r"^\s*\d+\.\s+(.*)$", m.group(1), re.M)
    ]


def build_mk():
    md = fetch(MK_URL)
    # セクション（##）とループ（###）を順に拾う
    sec = None
    loops, used, n = [], set(), 0
    parts = re.split(r"^(#{2,3})\s+(.+)$", md, flags=re.M)
    # parts = [前文, '##', 見出し, 本文, '###', 見出し, 本文, ...]
    i = 1
    while i + 2 < len(parts) + 1 and i + 2 <= len(parts):
        level, head, body = parts[i], parts[i + 1].strip(), parts[i + 2]
        if level == "##":
            sec = head
        elif level == "###" and sec and sec != "Adapting and authoring loops":
            n += 1
            slug = slugify(head)
            base, k = slug, 2
            while slug in used:
                slug = f"{base}-{k}"
                k += 1
            used.add(slug)
            cadence = _field(body, "Check cadence")
            acts = _field(body, "Acts when")
            purpose = _field(body, "Purpose")
            stop = (
                _field(body, "Stop")
                or _field(body, "Stop / bail-out")
                or _field(body, "Bail-out")
            )
            selfchk = _field(body, "Self-check")
            skills = [
                s.strip("` ")
                for s in _field(body, "Skills used").split(",")
                if s.strip()
            ]
            steps = _steps(body)
            loops.append(
                {
                    "number": f"{n:03d}",
                    "slug": slug,
                    "title": head,
                    "titleJa": "",
                    "url": MK_HTML
                    + "/blob/main/skills/marketing-loops/references/loop-catalog.md",
                    "category": {
                        "slug": slugify(sec),
                        "label": sec,
                        "labelJa": MK_SEC_JA.get(sec, sec),
                    },
                    "author": "Corey Haines / marketingskills",
                    "cadence": cadence,
                    "triggerType": classify(
                        " ".join([head, acts, purpose, stop]), cadence
                    ),
                    "trigger": acts,
                    "triggerJa": "",
                    "description": purpose,
                    "descriptionJa": "",
                    "exitCondition": stop,
                    "exitConditionJa": "",
                    "verification": selfchk,
                    "verificationJa": "",
                    "steps": steps,
                    "stepsJa": [],
                    "keywords": skills,
                }
            )
        i += 3
    cats, seen = [], set()
    for l in loops:
        c = l["category"]
        if c["slug"] not in seen:
            seen.add(c["slug"])
            cats.append(dict(c))
    return {
        "schemaVersion": 1,
        "name": "Marketing Loops",
        "publisher": "coreyhaines31/marketingskills",
        "license": "MIT",
        "description": "マーケ運用のループ61本（SEO・広告・PR・CRM・レベニュー。全件に停止条件つき・日本語訳付き）",
        "url": MK_HTML,
        "loopCount": len(loops),
        "categories": cats,
        "loops": loops,
    }


# ---------------------------------------------------------------- 翻訳の合流
def merge_ja(cat, table):
    """ja_new_sources.py の辞書を合流。訳が無いものは空のまま（監査が検出する）"""
    hit = 0
    for l in cat["loops"]:
        t = table.get(l["slug"])
        if not t:
            continue
        hit += 1
        for k_en, k_ja in (
            ("outcome", "outcomeJa"),
            ("title", "titleJa"),
            ("description", "descriptionJa"),
            ("exitCondition", "exitConditionJa"),
            ("trigger", "triggerJa"),
            ("verification", "verificationJa"),
        ):
            if k_ja in l and t.get(k_ja):
                l[k_ja] = t[k_ja]
        if "stepsJa" in l and t.get("stepsJa"):
            l["stepsJa"] = t["stepsJa"]
    return hit


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, here)
    # 訳は ja_*.py に分割して置く（1ファイルが大きいと編集が壊れやすいため）。
    # 見つかったものを全部まとめて1つの表にする。
    table = {}
    import glob
    import importlib

    for p in sorted(glob.glob(os.path.join(here, "ja_*.py"))):
        mod = os.path.splitext(os.path.basename(p))[0]
        try:
            m = importlib.import_module(mod)
            part = getattr(m, "JA", {})
            dup = set(part) & set(table)
            if dup:
                print(
                    f"  ! {mod}: 既出キーが {len(dup)} 件（後勝ちで上書き）: {sorted(dup)[:3]}"
                )
            table.update(part)
            print(f"  + {mod}: {len(part)} 件")
        except Exception as e:
            print(f"  ! {mod} 読込失敗 {type(e).__name__}: {e}")
    print(f"日本語訳テーブル: 合計 {len(table)} 件")

    for name, fn, path in [
        ("AL", build_al, "al_catalog.json"),
        ("MK", build_mk, "mk_catalog.json"),
    ]:
        cat = fn()
        hit = merge_ja(cat, table)
        out = os.path.join(here, path)
        with open(out, "w", encoding="utf-8") as f:
            json.dump(cat, f, ensure_ascii=False, indent=1)
        miss = [l["slug"] for l in cat["loops"] if not l["titleJa"]]
        types = {}
        for l in cat["loops"]:
            types[l["triggerType"]] = types.get(l["triggerType"], 0) + 1
        print(
            f"{name}: {len(cat['loops'])}本 -> {path} / 訳あり {hit} / 訳なし {len(miss)}"
        )
        print(f"    タイプ分布: {types}")
        if miss:
            print(f"    訳が無い slug（先頭5）: {miss[:5]}")


if __name__ == "__main__":
    main()
