# -*- coding: utf-8 -*-
"""AL（Awesome Loops）の日本語訳 2/4。"""

JA = {
    "shopify-security-test-oracle": {
        "titleJa": "脆弱性をテストで証明する監査ハーネス",
        "descriptionJa": "巨大なモノリスから脆弱性を見つけ、1件ずつ自動テストを書いて成立を証明してから直す。",
        "exitConditionJa": "修正前に脆弱性の成立を示し、修正後に通る、実行可能なテストがあること。",
    },
    "karpathy-autoresearch-loop": {
        "titleJa": "予算固定の採否判定ループ（Karpathy 方式）",
        "descriptionJa": "編集できるファイル1つ・変更不可の評価基盤1つ・5分の固定予算・指標1つで、実験を100回まわす。",
        "exitConditionJa": "評価関数を変更不可のまま、厳格な5分の実時間予算の中で判定すること。",
    },
    "anthropic-dwarf-planet-discovery": {
        "titleJa": "公開望遠鏡データからの新天体発見ループ",
        "descriptionJa": "保管データから実在する直径700〜900kmの準惑星を見つけた、一段落の科学探索プロンプト。",
        "exitConditionJa": "複数の観測画像をまたいで動く天体であることを、独立した天文学的検証で確かめること。",
    },
    "anthropic-nine-loops-amplitude": {
        "titleJa": "9ループ振幅の計算ループ",
        "descriptionJa": "素粒子物理の最前線の計算課題を、研究室規模の計算資源で解く。",
        "exitConditionJa": "厳密な数学的整合関係と、既知の低次の結果との突き合わせ。",
    },
    "anthropic-black-holes-and-bootloops": {
        "titleJa": "ブラックホール未解決問題の自律研究ループ",
        "descriptionJa": "数週間に及ぶ自律物理ループで量子重力の未解決問題2件を解き、分野をまたぐ厳密計算の橋渡しも行う。",
        "exitConditionJa": "厳密な記号的証明、任意精度の数値収束、そして分野の専門家による検証。",
    },
    "yuchen-8gpu-chief-scientist": {
        "titleJa": "8GPU の並列自律研究ループ",
        "descriptionJa": "8枚のGPUを渡し、「並列で実験し、次に何を試すかを自分で決めろ」と指示する。",
        "exitConditionJa": "並列ワーカー間で固定した検証指標と、複数シードでの最終検証。",
    },
    "neon-24h-lean-math-swarm": {
        "titleJa": "24時間の未解決数学スウォーム（証明器で検証）",
        "descriptionJa": "未解決の数学問題に24時間スウォームを走らせ、ごまかしの効かない証明器を検証役に置く。",
        "exitConditionJa": "証明器のカーネルが未証明箇所0件で通ること、独立した評価器での確認。",
    },
    "gpumode-eigh-kernel-autoresearch": {
        "titleJa": "GPUカーネル自律最適化ループ（8.56倍）",
        "descriptionJa": "2週間で1,293回の自律的なカーネル実験。報酬のごまかしを検知する教訓つき。",
        "exitConditionJa": "伏せたデータでの数値許容誤差チェック（報酬ハック対策）と、実機でのカーネル計測。",
    },
    "game-decompilation-byte-match": {
        "titleJa": "逆コンパイルのバイト完全一致ループ",
        "descriptionJa": "コンパイル結果のアセンブリが元のバイト列と完全一致するまで、関数単位で逆コンパイルを繰り返す。",
        "exitConditionJa": "命令の100%一致、またはコンパイル成果物のハッシュの完全一致。",
    },
    "anthropic-16-claude-c-compiler": {
        "titleJa": "16体並列での10万行Cコンパイラ構築",
        "descriptionJa": "隔離コンテナ内の16体が1つのリポジトリを共有し、既存コンパイラを正解役にして実用カーネルまで通す。",
        "exitConditionJa": "既存コンパイラとの差分検証、実カーネルの起動、主要OSSのテスト一式の通過。",
    },
    "bitcoin-shrincs-and-zk-loops": {
        "titleJa": "暗号・ゼロ知識証明の最適化ループ",
        "descriptionJa": "ハーネス側が採否を決め、証明結果がバイト単位で一致することを保ったまま回路を最適化する。",
        "exitConditionJa": "外部ハーネスが証明の妥当性を検証し、サイクル数とバイト効率を測ること。",
    },
    "agon-prompt-economy-research-loop": {
        "titleJa": "テーマから実験までの研究ループ",
        "descriptionJa": "18の再利用できる役割が、1行のテーマを着想・提案・実験へ運ぶ。最長で30日連続稼働した。",
        "exitConditionJa": "各段階が生成とレビューの往復になっていること（研究者・実装者・監査役・レビュー役）。",
    },
    "autosr-research-state-mcts": {
        "titleJa": "研究状態を探索する記号回帰ループ",
        "descriptionJa": "提案役とレビュー役が研究状態の木を育てる。既知のベンチマークの式を3つ復元した。",
        "exitConditionJa": "独立したレビュー役が主要な計算を再実行し、採点つきの講評を書くこと。",
    },
    "agonalpha-adversarial-alpha-mcts": {
        "titleJa": "敵対的レビューつき探索ループ",
        "descriptionJa": "提案役が候補を作り、文脈を共有しないレビュー役が評価をやり直して拒否権を持つ。",
        "exitConditionJa": "レビュー役が報告と根拠を点検し、利用者が指定した評価を自分で再実行すること。",
    },
    "nested-perfect-loop-pattern": {
        "titleJa": "入れ子ループの基本形（時間→ゴール→スキル）",
        "descriptionJa": "外側にタイマー、内側に検証可能な完了条件、最も内側に専門スキルを置く3層構成。",
        "exitConditionJa": "レビューの指摘がすべて解消し、CIが通り、10ターンの上限で確実に止まること。",
    },
    "poteto-context-ablation-eval": {
        "titleJa": "指示文の寄与を測る削除実験ループ",
        "descriptionJa": "文章のルールを検査に落とし込み、目隠しした3条件の比較で、効いていない記述を削る。",
        "exitConditionJa": "目隠し3条件の採点表、記録の公開監査、そして検査一式の通過。",
    },
    "kill-flaky-tests-5-greens": {
        "titleJa": "不安定テストを5連続成功まで潰す",
        "descriptionJa": "20回の実行で断続的な失敗を追い、5回連続で成功するまで止まらない。",
        "exitConditionJa": "テスト一式が5回連続で終了コード0、かつ回帰の読み飛ばしが0件であること。",
    },
    "ship-pr-until-green": {
        "titleJa": "CIが全部通るまでPRを出し切る",
        "descriptionJa": "実装・ローカルテスト・push・PR作成を経て、CIの失敗を直し続ける完全自律の出荷ループ。",
        "exitConditionJa": "必須チェックがすべて通過していると報告されること。",
    },
    "theo-full-send-and-full-stop": {
        "titleJa": "無人出荷の自律契約（full-send / full-stop）",
        "descriptionJa": "自律の範囲を明文化する。一方はマージ可能なPRまで、もう一方はマージまで進める。",
        "exitConditionJa": "CIが全て通り、敵対的レビューが承認し、実際の画面・動作で確認できていること。",
    },
    "ralph-wiggum-fresh-context-loop": {
        "titleJa": "Ralph ループ（毎回まっさらな文脈・記憶はファイル）",
        "descriptionJa": "毎回新しいエージェントを起こし、状態は計画ファイルとGitに置く、ループの原典。",
        "exitConditionJa": "テスト・型・lint による決定的な歯止めと、2種類の終了信号。",
    },
    "single-codex-goal-api-migration": {
        "titleJa": "範囲を区切ったAPI移行ゴール",
        "descriptionJa": "全呼び出し箇所を旧APIから新APIへ移す。終了条件が明確なので、複雑な多エージェント構成より速いことが多い。",
        "exitConditionJa": "旧API名の検索結果が空になり、型検査とテスト一式が終了コード0になること。",
    },
    "cloud-schedule-triage-and-docs-sync": {
        "titleJa": "クラウド定期実行の朝のトリアージとドキュメント同期",
        "descriptionJa": "手元のPCが閉じていても、課題の仕分けとドキュメントのずれ修正を回し続ける常駐ループ。",
        "exitConditionJa": "課題にラベルが付くこと、ずれを検知したら修正PRが自動で立つこと。",
    },
    "anthropic-dreaming-memory-loop": {
        "titleJa": "オフラインの記憶整理ループ",
        "descriptionJa": "直近の作業記録をまとめて振り返り、繰り返す誤りを直し、古くなったメモを整理する。",
        "exitConditionJa": "ツール呼び出しの再発エラーが減り、後続の評価で収束が速くなること。",
    },
    "anthropic-long-running-app-harness": {
        "titleJa": "計画・生成・評価を分けた長時間アプリ構築",
        "descriptionJa": "生成役と厳格な評価役を分け、1プロンプトでは届かない数時間規模の構築に挑む。",
        "exitConditionJa": "読み取り専用の独立した評価役が、実際のブラウザ操作を採点し基準を満たすこと。",
    },
    "anthropic-pr-review-voting-loop": {
        "titleJa": "並列バグ探索と投票つきレビューループ",
        "descriptionJa": "複数体が並行してバグを探し、別の審査団が雑音を投票で落とし、セキュリティ検査がマージを止める。",
        "exitConditionJa": "ブロッキングの指摘が0件、CIが通過、誤検知率が1%未満であること。",
    },
    "stripe-minions-blueprint-loop": {
        "titleJa": "決定的ゲートと敵対レビューの交互ループ",
        "descriptionJa": "lint・型検査・環境構築といった決定的な関門と、範囲を区切ったエージェントの往復を交互に置く。",
        "exitConditionJa": "決定的な関門の通過、敵対的レビューの承認、CIの通過、そして人によるマージ承認。",
    },
    "cursor-fastrender-hierarchical-swarm": {
        "titleJa": "階層型スウォーム（計画役・作業役・判定役）",
        "descriptionJa": "数百体規模に広げるときに効く構成。平坦な排他制御をやめ、計画役から作業役への階層にする。",
        "exitConditionJa": "継続的な統合、描画・見た目のテスト、そして判定役によるサイクル評価。",
    },
    "theo-ui-council-hillclimb": {
        "titleJa": "18時間の複数モデルUI合議ループ",
        "descriptionJa": "1モデルの美的判断を信用せず、複数モデルで見比べて改善を繰り返す。",
        "exitConditionJa": "並べたスクリーンショットと、独立した3モデルの合意（10点中9点以上）。",
    },
    "threejs-overnight-visual-critique": {
        "titleJa": "夜間の3D描画の講評ループ",
        "descriptionJa": "4時間かけて3D場面のスクリーンショットを撮り、講評し、作り直すスウォームを夜間に走らせる。",
        "exitConditionJa": "複数アングルの描画結果と、目標フレームレートの計測値。",
    },
    "brian-lovin-machine-hygiene-audit": {
        "titleJa": "作業環境とエージェントの衛生監査",
        "descriptionJa": "放置された作業ツリーやセッションを片付け、怪しい常駐プロセスを探し、スキルと連携設定の漏えいを点検する。",
        "exitConditionJa": "破壊的な停止・削除の前に項目別の監査報告を出し、平文の秘密が0件であること。",
    },
    "illyism-autonomous-seo-growth-loops": {
        "titleJa": "自律SEO・コンテンツ更新ループ12種",
        "descriptionJa": "検索コンソールとリポジトリをつなぎ、技術SEO・あと一歩記事の更新を日次で回す。",
        "exitConditionJa": "検索コンソールのCTRと掲載順位の変化、ビルドの成功とリンク切れ0件。",
    },
    "hourly-deal-radar-stackable-discounts": {
        "titleJa": "毎時の割引・還元監視ループ",
        "descriptionJa": "半年分の購入メールから好みのブランドを割り出し、複数の還元経路を毎時監視する。",
        "exitConditionJa": "1日2〜5件の通知上限、重複除去の記録、そして併用可能と確認できた割引であること。",
    },
    "hardware-jlink-firmware-goal": {
        "titleJa": "実機ファームウェア書き込みゴール",
        "descriptionJa": "組込みファームを書き、実機に書き込み、ハードの計測値を読み、期待どおり動くまで繰り返す。",
        "exitConditionJa": "デバッガの計測値、または物理ピンの状態が指定どおりであること。",
    },
    "anthropic-diode-electronics-pcb": {
        "titleJa": "指示から製造可能な基板までのループ",
        "descriptionJa": "短い要件から回路図・基板レイアウト・部品表・ファーム・筐体までを、製造可能な形で作る。",
        "exitConditionJa": "設計規則違反が0件、製造データと部品表の検証、そして実機の試作。",
    },
    "atlas-trading-sharpe-autoresearch": {
        "titleJa": "指標を1つに絞った自己改善ループ",
        "descriptionJa": "採否判定ループを、運用指標やランディングページのCVRといった1つの数値に適用する。",
        "exitConditionJa": "期間外データでの検証、または計測されたA/Bの結果と統計的な確からしさ。",
    },
    "anthropic-messages-api-rust-migration": {
        "titleJa": "本番トラフィックを伴う言語移行ループ",
        "descriptionJa": "重要な本番APIを移行する。難所は実装ではなく、エッジケースの同値をどう確かめるか。",
        "exitConditionJa": "影トラフィックの差分再生で振る舞いの差異が0件、かつ遅延とメモリの基準を満たすこと。",
    },
    "openai-harness-engineering-codex": {
        "titleJa": "失敗を仕組みに落とすハーネス設計ループ",
        "descriptionJa": "繰り返す失敗にプロンプトで対処せず、すべて機械的な検査・構造テストとして符号化する。",
        "exitConditionJa": "独自の構造検査とCI、そして隔離環境でのUI・計測の自動検証。",
    },
    "ramp-inspect-closed-loop-vm": {
        "titleJa": "クラウド隔離環境での計測・画面確認ループ",
        "descriptionJa": "隔離VM内の常駐エージェントが、監視系の指標とフラグを見ながら実際の画面も確認する。",
        "exitConditionJa": "テストと計測の突き合わせ、そしてPRに添付された実画面のプレビュー。",
    },
    "spotify-honk-fleet-migrations": {
        "titleJa": "依存グラフに沿った大量リポジトリ移行",
        "descriptionJa": "既存の基盤にエージェントを載せ、依存関係の順にリポジトリ群を移行する。",
        "exitConditionJa": "リポジトリごとのビルドとテスト、そして全体の進捗ダッシュボード。",
    },
    "pr-babysitter-multi-pr": {
        "titleJa": "複数PRのお守りループ",
        "descriptionJa": "対象の全PRを、15分間隔でCI通過・main追従・レビュー進行の状態に保つ。",
        "exitConditionJa": "CIが通り、未解決のレビュー指摘が0件で、main に追従していること。",
    },
    "proof-of-possibility-cross-model": {
        "titleJa": "可能性の証明とモデル間の引き継ぎ",
        "descriptionJa": "まず一方のモデルに数時間かけて「無理そうな高速化」を成立させ、その差分を別のモデルに渡して整える。",
        "exitConditionJa": "前段の高速化が保たれたまま、簡潔でレビューを通った構成になっていること。",
    },
    "coverage-threshold-bounded-goal": {
        "titleJa": "範囲を絞ったカバレッジ目標ゴール",
        "descriptionJa": "重要モジュールに限り、最も手薄な経路から順にテストを足して数値目標に到達させる。",
        "exitConditionJa": "計測ツールが対象ディレクトリで80%以上を報告し、全テストが終了コード0になること。",
    },
    "a11y-and-visual-regression-loop": {
        "titleJa": "アクセシビリティと見た目の回帰ループ",
        "descriptionJa": "変更のあった画面に対し、アクセシビリティ検査と見た目の差分検査を、違反が消えるまで回す。",
        "exitConditionJa": "検査ツールの重大・致命的な指摘が0件、キーボード操作と画面差分のテストが通ること。",
    },
    "npm-audit-one-by-one-loop": {
        "titleJa": "依存を1つずつ安全に更新するループ",
        "descriptionJa": "脆弱・古い依存を1件ずつ上げ、そのたびにビルドとテストを回し、壊れたら戻す。",
        "exitConditionJa": "監査の重大・致命的が0件になり、各コミットでテストとビルドが通ること。",
    },
    "research-to-public-artifact-loop": {
        "titleJa": "調査から公開成果物までの裏取りループ",
        "descriptionJa": "範囲を区切った調査を、主張ごとに出典を紐づけた公開物に変える。無断の外部発信は禁じる。",
        "exitConditionJa": "全ての主張が一次情報に結び付き、承認のない外部書き込みが0件であること。",
    },
    "cost-budget-and-mesh-health-loop": {
        "titleJa": "コスト上限とエージェント群の健全性監視",
        "descriptionJa": "暴走する消費・提供元の障害・停止したエージェント群を監視し、人が判断できる形に整える。",
        "exitConditionJa": "消費の速度・停止中のワーカー一覧・具体的な次の手を含む、構造化された健全性レポート。",
    },
}
