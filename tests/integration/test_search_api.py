import pytest

pytestmark = pytest.mark.integration


@pytest.mark.parametrize("mode", ["bm25", "vector", "hybrid"])
def test_search_modes_return_hits(api_client, mode):
    response = api_client.post(
        "/search", json={"query": "429 Too Many Requests", "mode": mode, "top_k": 3}
    )

    assert response.status_code == 200
    body = response.json()
    assert body["mode"] == mode
    assert len(body["hits"]) > 0
    assert body["latency_ms"] > 0


def test_search_with_metadata_filter(api_client):
    response = api_client.post(
        "/search",
        json={
            "query": "error",
            "mode": "bm25",
            "top_k": 5,
            "filters": {"document_id": "data/raw/24_api_error_codes.md"},
        },
    )

    assert response.status_code == 200
    body = response.json()
    assert len(body["hits"]) > 0
    assert all(
        hit["document_id"] == "data/raw/24_api_error_codes.md" for hit in body["hits"]
    )
