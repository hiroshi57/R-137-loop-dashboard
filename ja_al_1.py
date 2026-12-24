# -*- coding: utf-8 -*-
"""AL（Awesome Loops）の日本語訳 1/4。

固有名詞（人名・プロダクト名・リポジトリ名）はそのまま残す。
exitCondition は上流の verifier（完了をどう確かめるか）に対応する。
"""

JA = {
    "meta-loop-hunter": {
        "titleJa": "ループ探索ループ（OSINT・検索戦略）",
        "descriptionJa": "X の高度な検索・スクリーンショットの画像読み取り・引用/返信のつながり・YouTube を組み合わせて、良いループを見つけ出す、モデル非依存の探索手順。",
        "exitConditionJa": "採用する各ループが、原文そのままのプロンプト・実際に収束する仕組み・一次情報の裏取りを備え、人の目の基準を通ること。",
    },
    "crossfall-faithful-game-recreation-loop": {
        "titleJa": "Crossfall ループ：ゲームの忠実な再現",
        "descriptionJa": "ゲーム名だけを渡し（既存コード不要）、1時間以上プレイ映像を観察してから実装に入る。",
        "exitConditionJa": "操作感の判定（足の滑り m/s、4,437フレームのビット単位一致、217k ポーズのカメラ掃引）を満たすこと。",
    },
    "prototype-fusion-visual-hillclimb-master-loop": {
        "titleJa": "2試作の統合と見た目の山登りループ",
        "descriptionJa": "粗い2つの試作を1本の完成度の高いゲームへ融合する。良い1割の抽出と、仕上げの山登りを組み合わせる。",
        "exitConditionJa": "4段階の実行ゲート。まず両試作の面白さの核だけを抽出した設計文書を作り、旧実装の重複を残さないこと。",
    },
    "delusional-prompts-manifesto": {
        "titleJa": "無謀なプロンプトのすすめ",
        "descriptionJa": "速度・簡潔さ・正しさに非線形の飛躍を起こす、1行の「無謀な」起爆剤4種。",
        "exitConditionJa": "ベンチマーク・既存テスト・性質テストの生成器・形式的な反例のいずれかで裏を取ること。",
    },
    "master-prompt-fix-vibecoded": {
        "titleJa": "マスタープロンプト（勢いで作った実装の立て直し）",
        "descriptionJa": "そのプロジェクトに書かれた全プロンプトと記録を読み、本来の意図の1割を推定し、徹底して簡潔に作り直す。",
        "exitConditionJa": "抽象化の数とコード量を大幅に減らしたうえで、主要な動線が端から端まで動くことを証明すること。",
    },
    "mvp-100m-finish-line-orchestrator": {
        "titleJa": "MVPから製品化までの完走オーケストレーター",
        "descriptionJa": "試作を指揮役に渡し、競合に勝つところまでを目標として徹底的にやり切らせる。",
        "exitConditionJa": "機能の端から端までの検証、競合ベンチマークの監査、そして本番ビルドが通ること。",
    },
    "minimal-semantic-model-recovery": {
        "titleJa": "最小の意味モデル復元ループ",
        "descriptionJa": "状態・遷移・依存・隠れた非決定性を形式的に取り出し、リファクタを「等価と証明できるもの」と「できないもの」に分ける。",
        "exitConditionJa": "等価でないリファクタすべてに具体的な反例入力があり、ずれた記述すべてに file:line の根拠が付くこと。",
    },
    "delusional-prompt-maxxing-list": {
        "titleJa": "無謀プロンプト集（順位つき一行版）",
        "descriptionJa": "競合状態・ファジング・メモリ・表現できないバグ状態を狙う、高密度な一文のプロンプト群。",
        "exitConditionJa": "型検査の通過、100万入力のファジングでパニック0件、モデル検査の通過、メモリ・スループットのベンチのいずれか。",
    },
    "anthropic-ownership-unlock": {
        "titleJa": "当事者意識を引き出す一文",
        "descriptionJa": "指示ファイルに1文足すだけで、エージェントが「遠慮する客」から「当事者」に変わる（整理の実施が5倍）。",
        "exitConditionJa": "実際のPR実行を通じて、能動的な重複排除と周辺バグの修正を測ること。",
    },
    "new-model-full-project-audit": {
        "titleJa": "新モデル投入時の全リポジトリ監査",
        "descriptionJa": "賢い新モデルが出るたびに回す、リポジトリ全体の総ざらい。",
        "exitConditionJa": "自動修正した項目でテストが通り、残りは優先順位つきのレビュー一覧として提示されること。",
    },
    "prefer-deleting-over-simplifying": {
        "titleJa": "削除優先の階層監査（削除→簡素化→最適化→自動化）",
        "descriptionJa": "弱い前提に反論させ、何よりもまず「削除」を優先させる。",
        "exitConditionJa": "本番の不変条件とテストが保たれたまま、正味のコード量と構造の複雑さが下がること。",
    },
    "boris-scrap-and-implement-elegant": {
        "titleJa": "作り直して洗練させるループ",
        "descriptionJa": "動く下書きを、きれいなコードへ変えるための強力な追い込みプロンプト3種。",
        "exitConditionJa": "main と作業ブランチの振る舞いの差分を取り、人またはエージェントによる追及に耐えること。",
    },
    "theo-bold-recommendations-suffix": {
        "titleJa": "大胆さを引き出す接尾プロンプト",
        "descriptionJa": "及び腰の小さな改善から押し出しつつ、本当に無茶な案には反論させる。",
        "exitConditionJa": "着手前に具体的なトレードオフ分析があり、提案の踏み込みが測れるほど上がること。",
    },
    "nbr-neon-byte-reduction": {
        "titleJa": "通信量削減スウォーム（-50%〜-77%）",
        "descriptionJa": "転送・WebSocket のフレーム・HTTP 圧縮・差分・先読みに多数のエージェントを投入し、通信バイト数を削る。",
        "exitConditionJa": "代表的なセッション区分ごとの送受信バイト数を自動集計し、CI で後退を検知すること。",
    },
    "theo-12h-mobile-perf-loop": {
        "titleJa": "12時間の性能追い込みスウォーム（-86%）",
        "descriptionJa": "まず計測の土台を作らせ、そのうえでミリ秒の予算を超える処理を執拗に潰させる。",
        "exitConditionJa": "自作した再現可能な計測台で、起動・スレッド開始・20ms を超える処理を追跡できること。",
    },
    "theo-ts-rust-binary-speed-swarm": {
        "titleJa": "コンパイラ移植とバイナリ削減スウォーム",
        "descriptionJa": "コンパイラを移植し、その後スウォームでバイナリを6分の1、起動を20倍にする。",
        "exitConditionJa": "互換性テスト一式の通過と、リリースバイナリのバイト数・実時間の中央値の計測。",
    },
    "devin-100x-performance-goal": {
        "titleJa": "100倍性能と再設計の複合ゴール",
        "descriptionJa": "100倍の高速化・コード半減・エッジケース探索・時間無制限の再評価を1つのループにまとめる。",
        "exitConditionJa": "高速化を裏づけるベンチマーク一式と、機能が保たれていることを示す回帰テスト一式。",
    },
    "fast-anything-rust-hotpaths": {
        "titleJa": "遅い部分だけ Rust に置き換えるループ",
        "descriptionJa": "全体を書き直さず、計測でボトルネックを特定し、遅い部分だけ移植して同値性を確認する。",
        "exitConditionJa": "同値性テスト一式と、2倍以上を基準とする前後のベンチマーク。",
    },
    "sequential-async-hotpath-scan": {
        "titleJa": "逐次 await の並列化ループ",
        "descriptionJa": "よく通る経路に紛れ込んだ、不要な直列待ちを洗い出して並列化する、低リスクで効果の見える掃除。",
        "exitConditionJa": "レビューしやすい差分と、意味が変わらないことと p95 の改善を示すテスト。",
    },
    "api-db-query-index-audit": {
        "titleJa": "API からDBクエリまでのN+1・索引監査",
        "descriptionJa": "全エンドポイントをSQLの実行計画まで辿り、N+1と全表走査を潰して必要な索引を足す。",
        "exitConditionJa": "実行計画が索引走査を示すこと、マイグレーションの検証、経路テストの通過。",
    },
    "custom-metal4-inference-engine": {
        "titleJa": "評価基盤を先に作る推論エンジン自作ループ",
        "descriptionJa": "まず厳密な正答・推論の評価一式を作り、そのうえで GPU カーネルを山登りで改善させる。",
        "exitConditionJa": "推論精度のベンチ（96.4%以上・退化ループ0件）と、実機で計測した処理速度。",
    },
    "shopify-liquid-autoresearch": {
        "titleJa": "テンプレートエンジンの割り当て削減ループ（-53%）",
        "descriptionJa": "編集→テスト→計測→採否の自動サイクルを120回まわし、15年もののエンジンからオブジェクト生成を削る。",
        "exitConditionJa": "974件のテスト一式の通過と、解析・描画の時間とオブジェクト生成数のベンチマーク。",
    },
    "homelab-python-to-go-swarm": {
        "titleJa": "自宅サーバ群の Python→Go 書き換えスウォーム",
        "descriptionJa": "肥大化した自ホスト型サービスに投入し、小さく省メモリな Go バイナリへ書き換える。",
        "exitConditionJa": "API・UI の振る舞いの同値テストと、イメージ容量・定常メモリ使用量の計測。",
    },
    "theo-usage-tab-90pct-speedup": {
        "titleJa": "初回読み込みとキャッシュ設計の改善（-90%）",
        "descriptionJa": "6秒かかる複数DBのダッシュボード読み込みを、ディスクキャッシュと選択的デコードで1秒未満にする。",
        "exitConditionJa": "キャッシュ無し走査との数値完全一致テストと、実トレースでの初回読み込み・画面切替の計測。",
    },
    "bundle-size-budget-loop": {
        "titleJa": "バンドルサイズ予算ループ",
        "descriptionJa": "未使用コードの除去・遅延読み込み・重い依存の置換を、本番バンドルが上限KBに収まるまで繰り返す。",
        "exitConditionJa": "本番ビルドの圧縮後サイズを出力するスクリプトと、E2E・単体テストの通過。",
    },
    "implicit-state-machines-one-liner": {
        "titleJa": "隠れた状態機械の洗い出し（一行プロンプト）",
        "descriptionJa": "真偽値が入り乱れた暗黙の状態を暴き出す、9語の有名なプロンプト。",
        "exitConditionJa": "真偽値フラグや副作用で駆動される暗黙の状態機械を、ありえない状態の例とともに一覧化すること。",
    },
    "expanded-state-machine-audit-fix": {
        "titleJa": "状態遷移表と並行バグの修正ループ",
        "descriptionJa": "明示・暗黙の状態機械を文書化し、リトライと並行実行で到達しうる不正状態を見つけ、回帰テストつきで直す。",
        "exitConditionJa": "単一の状態機械仕様ファイルと、確認できた不正遷移すべての再現証拠と回帰テスト。",
    },
    "state-machines-tla-plus": {
        "titleJa": "暗黙の状態機械を形式手法で検証する",
        "descriptionJa": "散らかった状態を明示的な状態機械にし、モデル検査で数学的に確かめる。",
        "exitConditionJa": "モデル検査器が不変条件違反もデッドロックも0で通ること、仕様と一致する単体テストがあること。",
    },
    "theo-thanos-snap-test-purge": {
        "titleJa": "テスト一括削減スウォーム（-43%〜-55%）",
        "descriptionJa": "165以上の並列サブエージェントに厳密な基準と削りすぎ検査役を付け、価値の低いテストを大量に削る。",
        "exitConditionJa": "テスト一式・型検査・未使用検出の通過と、削りすぎ監査、そしてCI実時間の短縮の計測。",
    },
    "nanolize-whole-repo-rewrite": {
        "titleJa": "リポジトリ全体を半分のトークンで書き直す",
        "descriptionJa": "削るのではなく、選んだ振る舞いがすべて通ることを示しながら、最小構成で一から書き直す。",
        "exitConditionJa": "元リポジトリに対する振る舞いの自動同値検査と、トークン数の削減（約50%）。",
    },
    "post-mortem-start-over-architecture": {
        "titleJa": "バグ履歴からの再設計ループ",
        "descriptionJa": "直近1週間の修正をモデルに読ませ、そのバグ群を丸ごと消す構造変更を問う。",
        "exitConditionJa": "過去の実際の修正コミットから、構造的な簡素化への因果を辿れること。",
    },
    "matt-pocock-comment-ratchet-delete": {
        "titleJa": "コメント整理と決定記録の抽出ループ",
        "descriptionJa": "全コメントを分類し（同語反復・言い訳・陳腐化・決定記録）、不要分を消し、言い訳は課題化し、lint で後戻りを防ぐ。",
        "exitConditionJa": "CI の lint ルール、生成された決定記録、起票された課題、再利用できるスキル。",
    },
    "pontus-dead-weight-purge": {
        "titleJa": "働いていないものを全部消す",
        "descriptionJa": "死んだコード・未使用の依存・役目を終えたフラグ・重複ヘルパーを、前後比較つきで一掃する。",
        "exitConditionJa": "テスト・型検査・本番ビルドがすべて通り、コード量と依存の前後比較表が出ること。",
    },
    "gabriel-vibecode-2x4x-loc-cut": {
        "titleJa": "判別可能な型で分岐を2〜4分の1にする",
        "descriptionJa": "分岐を厳密な型に畳み込み、勢いで膨らんだリポジトリをAIが再び理解できる状態に戻す。",
        "exitConditionJa": "厳密な型検査・lint・テストが通り、コード量と分岐が2〜4分の1になった報告が出ること。",
    },
    "untangle-codebase-skill": {
        "titleJa": "漏れた抽象と薄いラッパーの解体",
        "descriptionJa": "コピペのずれ・暫定の回避策・意味のない素通しラッパーを、順に解きほぐす。",
        "exitConditionJa": "テストと型検査が通り、依存のつながりが整理されること。",
    },
    "fewer-deeper-modules": {
        "titleJa": "モジュールを少なく深くする",
        "descriptionJa": "薄いラッパーを畳み、検証を境界で一度だけ行い、使い捨てヘルパーを展開し、不要な例外処理を外す。",
        "exitConditionJa": "テストと型検査が通り、公開シンボルが大きく減って呼び出しが浅くなること。",
    },
    "de-sloppify-pass": {
        "titleJa": "散らかり掃除パス",
        "descriptionJa": "エージェントが書いた差分から、デバッグ出力・死んだ分岐・不自然な命名を、4ターン以内で落とす。",
        "exitConditionJa": "lint とテストが終了コード0で通り、差分が最小限に収まること。",
    },
    "emanuele-deep-test-legacy-purge": {
        "titleJa": "証明を先に行う旧コード・旧テスト削除",
        "descriptionJa": "サブエージェントを展開し、本当に不要だと証明してから削る。バグは隠さず直す。",
        "exitConditionJa": "不要であることの根拠、各種チェックの通過、意味のあるカバレッジが保たれていること。",
    },
    "golden-user-paths-formal-lock": {
        "titleJa": "主要動線を形式仕様とCIで固定する",
        "descriptionJa": "主要動線を監査し、形式手法で証明し、仕様を実コードに結び付け、CI で迂回できない形で強制する。",
        "exitConditionJa": "変異検査。主要動線をわざと壊し、CI・モデル検査・lint が自動で落ちることを確認する。",
    },
    "stabilitymaxxing-timeouts-backoff-pools": {
        "titleJa": "タイムアウト・再試行・接続プール監査",
        "descriptionJa": "HTTP・DB・キュー・LLM API の全呼び出しを、タイムアウト漏れ・無制限リトライ・プール不整合の観点で点検する。",
        "exitConditionJa": "全外部クライアントの一覧表と、タイムアウトの単体テスト、そしてビルドの通過。",
    },
    "kitze-adversarial-staff-security-audit": {
        "titleJa": "敵対的な上級エンジニア視点の深掘り監査",
        "descriptionJa": "競合状態・TOCTOU・認可の迂回・暗号の誤用・性能の崖を、file:line の根拠つきで洗い出す。",
        "exitConditionJa": "主張する指摘すべてに file:line と再現可能な失敗の記録が付き、自ら反証を試みていること。",
    },
    "deepsec-247-plus-council-loop": {
        "titleJa": "常時スキャンと複数モデル合議の修正ループ",
        "descriptionJa": "ローカルモデルで脆弱性スキャンを回し続け、確認済みの指摘を複数モデルの合議で修正する。",
        "exitConditionJa": "再スキャンの通過、脆弱性の回帰テストの通過、3モデルの合議による承認。",
    },
    "wasps-in-a-bag-exploit-swarm": {
        "titleJa": "10体同時の攻撃探索スウォーム",
        "descriptionJa": "隔離した仮想環境に10体を放ち、相互に連絡を取らせながら「攻撃経路を見つけろ」とだけ命じる。",
        "exitConditionJa": "隔離環境に対して実際に成立することを示す、実行可能な検証スクリプト。",
    },
    "redamon-autonomous-red-team-pr": {
        "titleJa": "偵察から修正PRまでの自律レッドチーム",
        "descriptionJa": "人の介入なしに、偵察・攻撃・侵入後調査を連鎖させ、検証済みの修正PRまで出す。",
        "exitConditionJa": "修正後に攻撃が再現しないこと、CI一式の通過、マージ前の人による承認。",
    },
    "theo-sol-loop-adversarial-review": {
        "titleJa": "予算つき異モデル敵対レビューループ",
        "descriptionJa": "別系統のモデルに自分の差分を厳しくレビューさせ、指摘台帳が空になるまで3〜5周で回す。",
        "exitConditionJa": "レビュー側の判定が承認（未解決の指摘0件）で、ローカルの全チェックが通ること。",
    },
    "anthropic-firefox-glasswing-security": {
        "titleJa": "大規模OSSの脆弱性探索ループ",
        "descriptionJa": "重要なオープンソースに対し、未知の深刻な脆弱性の発見・検証・修正の振り分けを自律的に回す。",
        "exitConditionJa": "決定的に再現するクラッシュ・攻撃の再現手順、検査ツールによる確認、メンテナによる振り分け。",
    },
}
