"""テスト全体の共通設定。

通常のテストで実際の Gemini API が呼ばれないことを仕組みで保証する。
- 環境変数 GEMINI_API_KEY をテスト中は外す。
- 実 API クライアント（google.genai.Client）が作られたら、そのテストを失敗させる。
"""

import pytest
from google import genai


class RealApiClientBlockedError(RuntimeError):
    """テスト中に実 API クライアントを作ろうとしたときのエラー。"""


@pytest.fixture(autouse=True)
def block_real_gemini_api(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)

    def _blocked(*args: object, **kwargs: object) -> None:
        raise RealApiClientBlockedError(
            "テスト中に実 API クライアント（genai.Client）が作られました。"
            "API 呼出し部分はテスト用の偽物に差し替えてください。"
        )

    monkeypatch.setattr(genai, "Client", _blocked)
