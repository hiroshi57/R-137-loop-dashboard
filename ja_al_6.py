# -*- coding: utf-8 -*-
"""AL（Awesome Loops）の日本語訳 6。2026-12-24 の巡回で上流に増えた分。"""

JA = {
    "sebmck-react-one-update-path-fuzz-loop": {
        "titleJa": "単一更新経路への自律リファクタとファジング",
        "descriptionJa": "進行状況を書いた制御ファイルと、決定的な乱択アプリ生成を渡し、更新経路を1本に畳む。",
        "exitConditionJa": "上流のテスト一式と、200シードの乱択アプリによる差分ファジング。",
    },
    "anmoltukrel-100-agent-manhattan-robot-cyclist-swarm": {
        "titleJa": "100体超の3D世界構築スウォーム",
        "descriptionJa": "各作業役に極端に狭い役目を1つだけ与えることで、3D世界の構築を100体超まで広げる。",
        "exitConditionJa": "サブシステムごとの全数点検（対象物を漏れなく確認）と、自律的な検証。",
    },
    "alexalbert-opus-3d-reference-critic-loop": {
        "titleJa": "参考資料の精読と厳しい批評役による視覚改善",
        "descriptionJa": "実物の参考資料を先に読み込ませ、文脈を共有しない批評役に繰り返し見比べさせる。",
        "exitConditionJa": "実物の参考資料との並置比較と、連続して合格すること。",
    },
    "noam-brown-gpt-ada-48h-poker-research-loop": {
        "titleJa": "48時間の無監督自律研究",
        "descriptionJa": "手順を指示せず、48時間の目標を1つだけ与えて研究させる。",
        "exitConditionJa": "統計的に有意な直接対戦の評価。",
    },
    "tensorfold-myelin-hive-p2p-kernel-genomes": {
        "titleJa": "遊休GPUを使う分散カーネル研究",
        "descriptionJa": "手元のGPUが空いている間に、発熱の上限内でより速いカーネルを合成する。",
        "exitConditionJa": "基準実装に対して、出力がビット単位で完全に一致すること。",
    },
    "huggingface-smolswarm-self-distilled-team-loop": {
        "titleJa": "数で押さない協調スウォーム",
        "descriptionJa": "体数を力任せに増やすのをやめ、隔離環境で平坦な掲示板型のやり取りをさせる。",
        "exitConditionJa": "タスクごとの決定的な検証器が、スウォームの記録を採点すること。",
    },
    "aha-agent-hacks-agents-vcg-redteam-loop": {
        "titleJa": "反証条件を関門にしたレッドチーム研究",
        "descriptionJa": "本番エージェントへの攻撃検証を、反証可能な自律研究として組み直す。",
        "exitConditionJa": "攻撃の前に反証条件を明示すること（外すと伏せデータの成績が落ちる）。",
    },
    "masterzhou-autoresearch-scaling-laws-and-forgetting": {
        "titleJa": "研究ループの頭打ちと定期的な忘却",
        "descriptionJa": "長期の研究ループが文脈の慣性で頭打ちになる理由と、それを解く2つの実証的な手。",
        "exitConditionJa": "固定予算のもとで、多数の実験を通した統制された採点。",
    },
    "posthog-self-driving-product-scouts-pr-loop": {
        "titleJa": "計測データ起点の自走改善ループ",
        "descriptionJa": "本番の計測データを多数つなぎ、例外・操作記録・問い合わせから改善点を見つけさせる。",
        "exitConditionJa": "複数の情報源をまたぐ裏取り（エラー記録と操作再生の突き合わせ）。",
    },
    "wbc-agent-humanoid-self-improvement-grounding-loop": {
        "titleJa": "1,300時間の自己改善ロボット制御",
        "descriptionJa": "探索役がより難しい課題を考案し、3者の役割分担で物理制御を自己改善させる。",
        "exitConditionJa": "物理シミュレーション上の成功基準を、多数の課題にわたって自動判定すること。",
    },
    "phyharness-smt-mus-multiphysics-hardware-loop": {
        "titleJa": "求解の前に物理制約を検査するハードウェアループ",
        "descriptionJa": "物理法則と熱の制約を、トークンを消費せずに守らせる仕組みを先に置く。",
        "exitConditionJa": "求解前の形式的な矛盾検査（1ミリ秒未満）と、多物理シミュレーション。",
    },
    "anthropic-mhs-physical-ai-hardware-loops": {
        "titleJa": "安全境界つき物理デバイス制御ループ",
        "descriptionJa": "機器側で強制される安全プロトコルを1つ与え、ネットワーク越しに物理ループを閉じる。",
        "exitConditionJa": "物理計測機器から直接得られる測定値。",
    },
    "opus-5-6-token-budget-countdown-harness-loop": {
        "titleJa": "残トークンを伝えて収束させる仕組み",
        "descriptionJa": "長時間のループに「残りいくら」を毎回伝えるだけの、1行で効く収束の仕掛け。",
        "exitConditionJa": "長期タスクのベンチマークで、この要素だけを外した比較を行うこと。",
    },
    "jgsops-overnight-archive-discovery-swarm": {
        "titleJa": "夜間の史料探索スウォーム（反証役つき）",
        "descriptionJa": "未翻刻の史料にスウォームを当て、発見候補を集めたうえで別働の反証役に潰させる。",
        "exitConditionJa": "独立した反証スウォームと、目隠しの二重翻刻による突き合わせ。",
    },
    "ox-sqlite-qa-plant-bugs-first-hunter": {
        "titleJa": "先にバグを仕込んで検知力を測るQA",
        "descriptionJa": "本物のバグを探す前に偽のバグを多数仕込み、自分のテストが何件捕まえるかを数える。",
        "exitConditionJa": "元エンジンとの完全一致と、仕込んだバグに対するハーネスの自己検査。",
    },
    "gran-turismo-sabotage-gated-decompilation": {
        "titleJa": "わざと壊して確かめる逆コンパイル",
        "descriptionJa": "関数を1つずつ読めるコードに置き換え、同じ振る舞いであることを毎回確かめる。",
        "exitConditionJa": "同じ入力に対する戻り値・メモリ・呼び出しの比較。",
    },
    "big2-identical-output-speed-audit": {
        "titleJa": "出力同一を条件にした高速化監査",
        "descriptionJa": "高速化を「出力が同一／等価／実験が変わる」に仕分け、同一のものだけ採用する。",
        "exitConditionJa": "新旧ビルドの出力を1件ずつ突き合わせ、交互に実行して比べること。",
    },
    "anthropic-python-markdown-measure-first-speedup": {
        "titleJa": "まず計測し、最大の原因だけ直す",
        "descriptionJa": "平易な5文だけで、5回中5回とも同じ隠れた計算量の問題を見つけた指示。",
        "exitConditionJa": "前後の計測値と、プロジェクトのテスト一式。",
    },
    "anthropic-score-not-steps-chess-engine": {
        "titleJa": "手順ではなく採点基準だけを与える",
        "descriptionJa": "目標・期限・採点方法だけを述べ、やり方には一切触れない。",
        "exitConditionJa": "モデルが操作できない外部の採点者による評価。",
    },
    "anthropic-blue-pen-pcb-motor-change-request": {
        "titleJa": "赤入れだけを変更指示にする設計ループ",
        "descriptionJa": "完成した設計に印を付けて返し、印の無い箇所は変えさせない。",
        "exitConditionJa": "変更後の設計に対する自動チェック一覧の通過。",
    },
    "voxyz-100-round-original-can-win": {
        "titleJa": "100回戦・原案が勝ってもよい改善ループ",
        "descriptionJa": "負けることを許す。最良版は勝たれるまで残り、最大100回戦で競わせる。",
        "exitConditionJa": "各回を現行の最良版と比べ、勝ったときだけ採用すること。",
    },
    "gwevans-correction-archaeology-to-skill": {
        "titleJa": "過去の指摘を掘り起こしてスキルにする",
        "descriptionJa": "これまでの会話履歴は自分の好みの正解データである。一度だけ全部読み、規則に変える。",
        "exitConditionJa": "規則が、実際のセッションで繰り返された指摘までたどれること。",
    },
    "nazik-expired-rule-canary-audit": {
        "titleJa": "期限切れルールのカナリア監査",
        "descriptionJa": "すでに無効な指示をわざと混ぜ、エージェントが何件それに従ってしまうかを数える。",
        "exitConditionJa": "正解の分かっている期限切れルールと、対照群となる有効なルールを置くこと。",
    },
    "bogoch-night-shift-taste-memory": {
        "titleJa": "好みファイルを渡す夜間作業ループ",
        "descriptionJa": "朝に1本のブランチと前後比較の画面を受け取る。可否の判断がそのまま好みとして蓄積される。",
        "exitConditionJa": "変更ごとのテストとビルド、そして独立したレビュー役。",
    },
    "flyjack-gated-experiment-refusal": {
        "titleJa": "事前に関門を決め、満たさなければ走らせない",
        "descriptionJa": "実験が意味を持つための合格条件を、実行する前に書く。満たさなければ走らせない。",
        "exitConditionJa": "実験前に確定させた数値の関門を、実行側が強制すること。",
    },
}
