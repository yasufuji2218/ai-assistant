# AI コーディングツールの設定ガイド（人間向け）

このリポジトリでは Codex / Claude Code / Gemini CLI / Antigravity を使います。
AI 向けの共通ルールは `AGENTS.md`、このファイルは**人が設定するときの手引き**です。

## 共通の方針

- ファイルの編集はリポジトリ内だけに限る。
- 自動で実行してよいのは、チェック用のコマンド（`./scripts/check.sh`、`uv run pytest`、`uv run ruff`）だけ。
- それ以外のコマンド、ライブラリ追加、コミット・push は毎回確認する。
- 確認を全部飛ばすモード（YOLO / bypass / Turbo など）は使わない。
- `.env`（API キー）は AI に読ませない。

## ツールごとの設定

| ツール | 設定ファイル | 内容 |
|---|---|---|
| Claude Code | `.claude/settings.json` | チェック用コマンドは自動で許可。依存追加・コミット・push は確認。`.env` の読み取りを禁止。確認を全部飛ばすモードを無効化。 |
| Codex | `.codex/config.toml` | 書込みはリポジトリ内だけ（`workspace-write`）。必要なときに確認（`on-request`）。 |
| Gemini CLI | `.gemini/settings.json` | 通常の確認モード。YOLO モードを無効化。チェック用コマンドだけ確認なしで実行可。 |
| Antigravity | （アプリの画面で設定） | 下の手順を参照。 |

### Codex の注意

- `.codex/config.toml` は、初回起動時にこのリポジトリを**信頼する（trust）**と選んだときだけ読まれます。
- Codex には `.env` の読み取りを禁止する設定がないため、`.env` に API キー以外の秘密情報を置かないでください。

### Gemini CLI の注意

- Gemini CLI は標準で `.gitignore` に書かれたファイルを無視するため、`.env` は読み込まれません。

### Antigravity の推奨設定

Antigravity は設定ファイルではなく、アプリの画面で設定します。

1. Settings > General > Global Permissions > Permission Preset を **Request Review**（初期値）のままにする。
   - `Auto` や `Turbo` は、確認なしで実行する範囲が広がるので使わない。
2. Settings > Projects でこのリポジトリが **Inherit Global** になっていることを確認する。
3. 必要なら、許可ルールに `./scripts/check.sh` を追加する（チェック用コマンドだけ確認なしにしたい場合）。

参考: [Antigravity Agent settings](https://antigravity.google/docs/agent-settings)

## Codex による PR の自動レビュー

PR を出すと、Codex が自動でレビューコメントを付けるようにします。
レビューで重視する点は `AGENTS.md` の「Code Review Rules」に書いてあります。

### 設定手順（人が行う）

1. ChatGPT にログインした状態で Codex を開き、GitHub と連携して `ai-assistant` リポジトリへのアクセスを許可する。
2. Codex の code review の設定画面で、Personal preferences の **Automatic review** をオンにし、Review trigger（レビューするタイミング）を選ぶ。
3. 試しに PR を1つ出し、Codex のレビューコメントが付くことを確認する。

- 自動レビューを使わず、PR に `@codex review` とコメントして手動で頼むこともできます。
- Codex の利用枠（ChatGPT のプラン）を使います。Gemini API の無料枠とは別です。
- 付いたレビューへの修正は、Claude Code などのツールに依頼します。

参考: [Codex code review in GitHub](https://learn.chatgpt.com/docs/third-party/github)
