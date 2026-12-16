import importlib
import sys

import pytest


@pytest.fixture
def backend(tmp_path, monkeypatch):
    # The backend creates posts.db at import. Never open the developer's database.
    monkeypatch.chdir(tmp_path)
    monkeypatch.delitem(sys.modules, "backend", raising=False)
    module = importlib.import_module("backend")
    try:
        yield module
    finally:
        module.conn.close()
        sys.modules.pop("backend", None)


def test_save_search_and_order(backend):
    assert backend.get_all() == []
    for text in ("Python coding", "fitness training"):
        backend.save_post(backend.SaveRequest(link=text))
    assert [row["category"] for row in backend.get_all()] == ["Fitness", "Tech"]
    assert [row["link"] for row in backend.search_posts("Tech")] == ["Python coding"]
    assert backend.search_posts("absent") == []


def test_general_category(backend):
    category, score, reason = backend.classify_and_score("misc")
    assert (category, score) == ("General", 0)
    assert "none" in reason
