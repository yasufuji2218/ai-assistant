#!/usr/bin/env bash
# 作業の最後に実行する共通チェック。AI ツール・CI のどれからもこれを呼ぶ。
# 自動修正したいときは: uv run ruff check --fix . && uv run ruff format .
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== ruff check (書き方の誤り) =="
uv run ruff check .
echo "== ruff format --check (書式) =="
uv run ruff format --check .
echo "== pytest (テスト) =="
env -u GEMINI_API_KEY -u GOOGLE_API_KEY uv run pytest
