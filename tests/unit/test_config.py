from rag_eval.core.config import get_settings


def test_setting_override(monkeypatch):
    monkeypatch.setenv("OPENSEARCH_PORT", "9999")

    settings = get_settings()

    assert settings.opensearch_port == 9999
