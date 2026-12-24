# -*- coding: utf-8 -*-
"""AL（Awesome Loops）の日本語訳 4/5。"""

JA = {
    "ampcode-trestle-extract-resolve-survey": {
        "titleJa": "抽出→解決→棚卸しのグラフ駆動移行ループ",
        "descriptionJa": "コードベースを使い捨てのグラフDBに展開し、移行対象を機械的に数えながら進める。",
        "exitConditionJa": "何度流しても同じ結果になる事実抽出と、未解決件数の順位つき棚卸し。",
    },
    "hyperspace-p2p-gossip-autoresearch": {
        "titleJa": "機器間で知見を伝播させる自律研究",
        "descriptionJa": "単体の自律研究を複数マシンに広げ、実験結果を互いに伝え合わせる。",
        "exitConditionJa": "再現可能な実験差分と、目的関数が改善したときだけ共有を伝播させること。",
    },
    "greyhaven-autocontext-recursive-harness": {
        "titleJa": "ハーネス自体を進化させる評価駆動ループ",
        "descriptionJa": "ハーネスを可変の成果物として扱い、プロンプト・解析・実行層を世代ごとに進化させる。",
        "exitConditionJa": "モデルを固定したうえで世代間のベンチマーク得点を比べること（モデル差での誤認を防ぐ）。",
    },
    "tobi-dgx-station-autoresearch-500toks": {
        "titleJa": "ハードウェア特化の自作スタック研究",
        "descriptionJa": "可搬性の層もモデル群も作らず、特定ハードに特化した実装を自律的に作らせる。",
        "exitConditionJa": "既存実装との数値同値性と、スループット・起動時間の直接比較。",
    },
    "danielsapkota-50ms-polymarket-hft": {
        "titleJa": "8時間の低遅延インフラ追い込みループ",
        "descriptionJa": "インフラとSDKの全権限を渡し、「無理」とされる遅延目標を達成するまで回す。",
        "exitConditionJa": "実際の端から端までの往復遅延の中央値と95パーセンタイルの計測値。",
    },
    "mycharmspace-m2-ultra-7x-metal-kernels": {
        "titleJa": "一晩のGPUカーネル合成（7倍）",
        "descriptionJa": "一晩で2万行の専用カーネルを書かせ、数年前の民生機から性能を引き出す。",
        "exitConditionJa": "固定した数値正当性のテスト一式と、実測のデコード速度。",
    },
    "tomosman-canonical-user-story-qa-loop": {
        "titleJa": "ユーザーストーリー台帳によるQAループ",
        "descriptionJa": "コードベースから全機能のユーザーストーリーを導出し、1つの台帳で状態を追う。",
        "exitConditionJa": "単一の台帳上で、全ての画面・機能が所定の状態に到達すること。",
    },
    "scarletkc-46h-89-agent-ml-swarm": {
        "titleJa": "46時間・89体の機械学習スウォーム",
        "descriptionJa": "89体と580以上のやり取りで、7系統の比較実験を並行させる限界試行。",
        "exitConditionJa": "隔離環境での単体テスト、目隠し評価基盤、そしてリリース検証。",
    },
    "voxyz-self-driving-l1-l5-issue-goal": {
        "titleJa": "自律度L1〜L5で課題を仕分けるループ",
        "descriptionJa": "未解決の課題を「どこまで人なしで進められるか」で5段階に格付けしてから着手する。",
        "exitConditionJa": "課題ごとに作業ツリーを分け、テスト一式の通過と自律度の明示を満たすこと。",
    },
    "doodlestein-5-day-codex-goal-marathon": {
        "titleJa": "5日間の自律実行マラソン",
        "descriptionJa": "複数日の自律稼働の鍵は巧いプロンプトではなく、スキルの備えとバックログの用意にある。",
        "exitConditionJa": "スキルごとの継続的な検証と、無人のまま進捗が続いていること。",
    },
    "kzdagoof-game-autoresearch-bench": {
        "titleJa": "ゲームAIの自律強化学習ループ",
        "descriptionJa": "計算資源と規則を固定した条件下で、任意のゲームの強化学習エージェントを自律的に鍛える。",
        "exitConditionJa": "固定した計算資源の契約と、決定的な再生による対戦成績の評価。",
    },
    "pollen-microduck-sim2real-rl-loop": {
        "titleJa": "シミュレーションから実機へのロボット学習",
        "descriptionJa": "GPU加速の物理シミュレーションで二足歩行の方策を学習させ、実機へ移す。",
        "exitConditionJa": "条件をばらつかせた物理シミュレーションでの安定性と、実機での動作確認。",
    },
    "trevin-autoresearch-mlx-apple-silicon": {
        "titleJa": "手元のMacで回す採否判定研究ループ",
        "descriptionJa": "5分予算の研究ループを、外部依存なしにローカル環境だけで走らせる。",
        "exitConditionJa": "5分の実時間予算の固定と、検証指標に基づく採否の記録。",
    },
    "codila-double-loop-meta-autoresearch": {
        "titleJa": "内側のループを書き換える二重研究ループ",
        "descriptionJa": "単一の研究ループはやがて同じ発想を繰り返して頭打ちになる。外側のループに内側を書き換えさせる。",
        "exitConditionJa": "書き換え後、一定試行あたりの改善速度が上がっていること。",
    },
    "ole-lehmann-marketing-skill-autoresearch": {
        "titleJa": "マーケ文面の自律改善ループ（56%→92%）",
        "descriptionJa": "採否判定ループをコード以外に適用し、LPの文面や広告を継続的に改善する。",
        "exitConditionJa": "固定した評価群に対する、決定的な二値基準での通過率。",
    },
    "ratchet-typecheck-agent-guardrails": {
        "titleJa": "指示文を実行前ポリシーにコンパイルする",
        "descriptionJa": "4時間後にもルールを覚えていることを期待せず、指示文を型検査して実行前の強制に変える。",
        "exitConditionJa": "決定的な実行前ポリシー機構が、違反を確実に遮断すること。",
    },
    "relai-verdict-agent-eval-loop": {
        "titleJa": "実ログから評価を作るエージェント比較ループ",
        "descriptionJa": "どのエージェントが自分のリポジトリに合うかを、推測ではなく実行記録から作った評価で決める。",
        "exitConditionJa": "記録から導いた、そのリポジトリ固有の実行可能な評価一式での比較。",
    },
    "wevm-uphill-applied-lighthouse": {
        "titleJa": "指針を継続計測のゲージに変えるループ",
        "descriptionJa": "曖昧な指示文を、性能・CPU・メモリなどの履歴つき計測値に変える。",
        "exitConditionJa": "複数観点のゲージを継続的に出力し、履歴として追えること。",
    },
    "paarangat-weekly-codebase-gardener": {
        "titleJa": "週次のリポジトリ手入れループ",
        "descriptionJa": "直近にマージされたPRだけを対象に、死んだコードと繰り返す誤りを見つけて恒久ルール化する。",
        "exitConditionJa": "人が承認した整理PRと、再発を止める恒久的な強制ルールの追加。",
    },
    "morluto-rea-ghidra-re-loop": {
        "titleJa": "逆アセンブル環境と連携した解析ループ",
        "descriptionJa": "解析ツールにエージェントをつなぎ、バイナリの挙動を自律的に調べさせる。",
        "exitConditionJa": "アドレスと逆コンパイル結果という根拠、そして入出力の振る舞いの一致。",
    },
    "anthropic-claude-code-routines-and-pruned-claudemd": {
        "titleJa": "常駐ルーチンへの移行と指示文の削減",
        "descriptionJa": "対話で張り付く運用から、スケジュールとイベントで動く無人ルーチンへ移す。",
        "exitConditionJa": "OSレベルの隔離、決定的な拒否ルール、そして検証フックによる確認。",
    },
    "cloudflare-security-audit-skill-v2": {
        "titleJa": "並列分割によるセキュリティ監査スキル",
        "descriptionJa": "ファイル群を単位に分けて並列監査し、独立した二次チェックを挟む。",
        "exitConditionJa": "独立した二次検証役の確認と、信頼境界の具体的な分析。",
    },
    "google-research-harness2-recursive": {
        "titleJa": "二層構造のハーネス自動最適化",
        "descriptionJa": "モデルの重みを固定したまま、ハーネスの構成要素8つを対比的に最適化する。",
        "exitConditionJa": "並列に実行した候補どうしの、振る舞いの対比評価。",
    },
    "microsoft-freehand-bitter-lesson-harness": {
        "titleJa": "200語・単一ツールの最小ハーネス",
        "descriptionJa": "既製の手順とツールの包装を削ぎ落とし、約200語と1つのシェルだけにする。",
        "exitConditionJa": "端から端までのベンチマーク一式と、実行中の文脈・コスト・時間の計測。",
    },
    "anthropic-unhobbling-harness-prompt-audit": {
        "titleJa": "古くなった制約の棚卸し監査",
        "descriptionJa": "ハーネスの防御とプロンプトの規則を、モデルごとに期限切れする資産として扱う。",
        "exitConditionJa": "削除の前後で、正確さ・消費・遅延を比べる評価一式。",
    },
    "weco-aide2-recursive-self-improvement": {
        "titleJa": "8日間の再帰的自己改善ループ",
        "descriptionJa": "外側の研究ループが、内側の研究エージェントのハーネスそのものを100回書き換える。",
        "exitConditionJa": "トークンと計算量の固定予算、そして多様な評価一式での測定。",
    },
    "posthog-builtin-autoresearch-product": {
        "titleJa": "製品に組み込まれた予測モデル研究ループ",
        "descriptionJa": "採否判定ループを解析製品の中に載せ、利用者が目的変数を選ぶだけで回るようにする。",
        "exitConditionJa": "隔離環境での、伏せた履歴データに対する固定の評価指標。",
    },
    "autozyme-bioinformatics-cpu-accelerator": {
        "titleJa": "科学計算パッケージの自律高速化",
        "descriptionJa": "複数エージェントの最適化ループで、既存の解析パッケージを大幅に高速化する。",
        "exitConditionJa": "上流の数値出力との一致と、ピークメモリの確認。",
    },
    "chszlab-agentic-algorithm-engineering": {
        "titleJa": "反証可能な仮説に基づくアルゴリズム改善",
        "descriptionJa": "反証できる仮説を立ててから改善を当てる、形式的なアルゴリズム工学の手順。",
        "exitConditionJa": "元の実装との出力完全一致の確認（ごまかしを防ぐ）。",
    },
    "jumperz-adaptive-6-phase-neon-swarm": {
        "titleJa": "複雑さで規模を変える6段階スウォーム",
        "descriptionJa": "まず複雑さを判定し、必要最小限の規模のスウォームだけを立ち上げる。",
        "exitConditionJa": "文脈を共有しない検証役が実際の差分・テスト・ビルドを走らせ、2回失敗で打ち切ること。",
    },
}
