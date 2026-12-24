# -*- coding: utf-8 -*-
"""AL（Awesome Loops）の日本語訳 5/5。"""

JA = {
    "arvidkahl-ssh-gpu-vps-50pct-faster": {
        "titleJa": "GPUサーバへのSSH直結・高速化ループ",
        "descriptionJa": "実際に稼働するGPUサーバへSSHで直接つなぎ、「50%速くしろ」という指示だけで追い込ませる。",
        "exitConditionJa": "実機GPUサーバのスループット計測と、処理品質の確認。",
    },
    "akaalias-k4-kryptos-negative-result-autoresearch": {
        "titleJa": "未解読暗号への自律解析ループ（否定結果の公開つき）",
        "descriptionJa": "未解読の暗号に採否判定型の解析を当て、事前登録した手順で挑む。",
        "exitConditionJa": "並べ替えた暗号文を対照群に置き、それを上回らなければ成果と認めないこと。",
    },
    "csinva-weight-space-programming-autoresearch": {
        "titleJa": "重み空間を直接書く解釈可能モデル研究",
        "descriptionJa": "勾配降下を禁じ、自律研究ループに解釈可能な重みを直接書かせる。",
        "exitConditionJa": "固定した伏せ検証データでの成績と、未知データへの転移の確認。",
    },
    "anomalyco-tear-deterministic-simulation": {
        "titleJa": "決定的シミュレーションによるバグ探索",
        "descriptionJa": "実アプリを数千通りの非同期の絡み合いで動かし、再現可能な形でバグを出す。",
        "exitConditionJa": "わざとバグを仕込む健全性チェックと、決定的な多重実行シミュレーション。",
    },
    "blacklight-lintmaxxing-pr-comments-to-lints": {
        "titleJa": "過去のレビュー指摘を検査ルールに変える",
        "descriptionJa": "同じ指摘を何十回も繰り返す消耗から抜けるため、履歴上の指摘を自動検査に落とし込む。",
        "exitConditionJa": "過去の指摘群の網羅率と、1段目の検査をマージの阻止条件にすること。",
    },
    "shopify-90day-rust-storefront-factory": {
        "titleJa": "90日の閉ループ・ソフトウェア工場",
        "descriptionJa": "エージェント群を、通過テスト20件から大規模本番稼働まで90日で引き上げた運用。",
        "exitConditionJa": "共通の同値仕様テスト一式と、既知の失敗の厳格な管理。",
    },
    "ramp-harness-opt-browser-code-optimization": {
        "titleJa": "ブラウザ操作をコード最適化問題に変える",
        "descriptionJa": "13個のクリック・待機ツールを1つのコード実行ツールに畳み、オフラインで最適化させる。",
        "exitConditionJa": "無変更時のばらつきの計測と、候補と基準を交互に走らせる比較。",
    },
    "defuse-fourfold-property-security-audit": {
        "titleJa": "不変条件駆動の無人セキュリティ監査",
        "descriptionJa": "重要な不変条件を1つ定め、それが破れる経路を無人で探させる。",
        "exitConditionJa": "不変条件の分解木と、死角を探す役による網羅の確認。",
    },
    "weco-performance-without-slop-merge-oracle": {
        "titleJa": "マージ可否を判定する性能改善ゲート",
        "descriptionJa": "自律的な性能改善PRを、較正済みの二重判定器とモデルによるマージ可否判定で絞る。",
        "exitConditionJa": "再現可能な高速化ベンチ、テスト一式の通過、そして二重判定器の合意。",
    },
    "cinna-davis-astra-persistent-erdos-math-swarm": {
        "titleJa": "未解決予想への常駐推論スウォーム",
        "descriptionJa": "組合せ論・数論の未解決予想に、数時間規模の常駐スウォームを当てる。",
        "exitConditionJa": "標準ライブラリだけで再現できる、恒等式・上下界の検査器による確認。",
    },
    "sensengao-fast-h3-vae-neon-100x-autoresearch": {
        "titleJa": "厳密1回・封印つき自律研究ループ",
        "descriptionJa": "学習なしの単一GPU研究ループ。ハーネスを固定し、静的解析で漏れを防ぐ。",
        "exitConditionJa": "ハーネスの差分が0バイトであること、静的解析で学習・漏えいがないこと。",
    },
    "outerloop-nyu-independent-kernel-autoresearch": {
        "titleJa": "独立再計測とPR関門つき自律研究",
        "descriptionJa": "信頼できる独立したカーネルが、すべての計測をやり直す自己ホスト型ハーネス。",
        "exitConditionJa": "基準実装に対する独立した再計測と、計算量の強制。",
    },
    "mikamikasuki-forest-editable-research-graph": {
        "titleJa": "編集可能な研究グラフによる長期科学探索",
        "descriptionJa": "流れていく直線的な会話履歴を、検査でき分岐もできる研究グラフに置き換える。",
        "exitConditionJa": "実際の計算の出力、基準・比較実験のノード、そして厳密な整理。",
    },
    "r3drun3-loop-k8s-gvisor-redteam": {
        "titleJa": "隔離環境での自律レッドチームグラフ",
        "descriptionJa": "承認済みの攻撃目標をクラスタに与え、計画役が並列に展開する。",
        "exitConditionJa": "共有された証拠グラフ、サンドボックスによる封じ込め、そして再現性。",
    },
    "sairahul1-slack-dual-claude-agency-loop": {
        "titleJa": "二重レビュー構成のチャット常駐業務ループ",
        "descriptionJa": "隔離したチャンネルごとに顧客を担当させ、別のエージェントが編集レビューを行う。",
        "exitConditionJa": "2体目による敵対的な編集レビューと、明示的な承認の取得。",
    },
    "mattshumer-1000x-game-gauntlet-loop": {
        "titleJa": "目隠し審査の映像比較ガントレット",
        "descriptionJa": "サブエージェントに視覚的な試遊と実映像の比較をさせ、品質を競わせる。",
        "exitConditionJa": "映像理解による試遊と、並べた比較による目隠し審査。",
    },
    "anthropic-rattle-proof-carrying-mutation-loop": {
        "titleJa": "証明を伴うシステムコードのループ",
        "descriptionJa": "事前条件・事後条件の契約を機械で検査しながら、低レベルのコードを書く。",
        "exitConditionJa": "機械検査された証明のコンパイルが成功すること。",
    },
    "anthropic-claude-conjectures-genome-gazing-swarm": {
        "titleJa": "自己組織化する生物情報スウォーム",
        "descriptionJa": "多数の自己組織化エージェントで、生の塩基配列を走査して仮説を立てる。",
        "exitConditionJa": "複数段階の計算的な裏づけ（配列の走査とタンパク質側の確認）。",
    },
    "capy-swarms-persistent-captain-vuln-hunt": {
        "titleJa": "常駐指揮役つき多人数脆弱性スウォーム",
        "descriptionJa": "平坦なグループ会話をやめ、常駐する指揮役と高速な共有状態に置き換える。",
        "exitConditionJa": "新しい隔離環境での、独立した目隠しの実証コード再現。",
    },
    "antinuous-monitor-pair-alignment-loop": {
        "titleJa": "常駐ペアモデルによる不正防止ループ",
        "descriptionJa": "長時間の作業の傍らに軽量なペアモデルを置き、ごまかしを即座に捕まえる。",
        "exitConditionJa": "独立したペアモデルが、ツール呼び出しと差分をその場で遮断できること。",
    },
    "openai-dynamic-weird-machine-live-exploit-loop": {
        "titleJa": "推論モデルを組み込んだ動的攻撃ループ",
        "descriptionJa": "壊れやすい静的な攻撃手順をやめ、実行時の情報を読んで組み立て直す。",
        "exitConditionJa": "無作為化された実行環境をまたいで、遠隔実行が成立することの検証。",
    },
    "plumb-51-agent-closed-source-0day-pipeline": {
        "titleJa": "51体構成の脆弱性研究ラボ",
        "descriptionJa": "承認された防御目的の監査として、実アプリを隔離ラボに展開して調べる。",
        "exitConditionJa": "隔離ラボでの実機展開と、ホスト側から観測したハッシュによる確認。",
    },
    "rustlab-sfxlab-16-agent-offline-gpu-vfx-swarm": {
        "titleJa": "16体並列のオフライン映像生成スウォーム",
        "descriptionJa": "ヘッドレスのレンダラをあらかじめ用意し、16体が並行して映像を作れるようにする。",
        "exitConditionJa": "事前構築したレンダラが、バイト単位で同一の出力を生むこと。",
    },
    "assert-kth-osaudit-holdout-autoresearch": {
        "titleJa": "隔離とノイズ対策を入れた自律研究ループ",
        "descriptionJa": "自律研究の2つの静かな失敗要因（1回計測のノイズと評価の汚染）を塞ぐ。",
        "exitConditionJa": "OSレベルのサンドボックスと、可変・不変の面を厳密に分けること。",
    },
    "hkust-mlevolver-context-folding-skill-deletion": {
        "titleJa": "文脈の畳み込みと未使用スキル削除",
        "descriptionJa": "自己進化エージェントが100反復で劣化する問題に対し、過去の試行を畳み込んで対処する。",
        "exitConditionJa": "タスクごとに100回の試行を通した、自動ベンチマークによる検証。",
    },
    "lucid-yukon-tpow-tensor-core-autoresearch-bounty": {
        "titleJa": "ビット完全一致のカーネル最適化コンペ",
        "descriptionJa": "賞金つきの共同GPUカーネル研究。ビット単位の完全一致を保ったまま性能を競う。",
        "exitConditionJa": "許容誤差ゼロの整数累算オラクルと、試行ごとに新しい環境での検証。",
    },
    "cinematic-city-21-agent-8k-blender-code-loop": {
        "titleJa": "21体による純コード映像制作ループ",
        "descriptionJa": "「推測せず計測せよ。そしてプレビューではなく実ピクセルを見よ」を原則に、21体で映像を作る。",
        "exitConditionJa": "カメラ・レンズ・光源の数値合わせと、実レンダリング結果のピクセル確認。",
    },
    "theo-tstack-catchup-and-swarm-vetting-loop": {
        "titleJa": "並行作業の棚卸しと選別ループ",
        "descriptionJa": "数十の並行スレッドに溺れないよう、古い作業を最新の本流と突き合わせて選別する。",
        "exitConditionJa": "リモートの最新状態とPR状況の確認、そして差分の突き合わせ。",
    },
}
