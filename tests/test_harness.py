"""テストの土台（conftest.py）自体が正しく働くことの確認。"""

import os

import pytest
from conftest import RealApiClientBlockedError
from google import genai


def test_api_key_is_removed_during_tests() -> None:
    assert "GEMINI_API_KEY" not in os.environ


def test_real_api_client_is_blocked() -> None:
    with pytest.raises(RealApiClientBlockedError):
        genai.Client(api_key="dummy")
