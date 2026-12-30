import pytest

from conftest import fake_embed
from ragapp.evaluation import evaluate_search, hit_rate, mrr
from ragapp.search import MODES, build_searcher, reciprocal_rank_fusion


@pytest.mark.parametrize("mode", MODES)
def test_every_mode_finds_the_exact_question(mode, documents):
    results = build_searcher(mode, documents, fake_embed).search("What does pgvector do?", limit=3)
    assert results[0]["id"] == "vec-3"
    assert len(results) <= 3


def test_unknown_mode_is_rejected(documents):
    with pytest.raises(ValueError, match="Unknown search mode"):
        build_searcher("magic", documents, fake_embed)


def test_rrf_prefers_documents_found_by_both_searches():
    a, b, c = {"id": "a"}, {"id": "b"}, {"id": "c"}
    assert reciprocal_rank_fusion([[a, b], [c, b]], limit=2)[0] == b


def test_metrics():
    relevance = [[True, False], [False, True], [False, False]]
    assert hit_rate(relevance) == pytest.approx(2 / 3)
    assert mrr(relevance) == pytest.approx(0.5)


def test_evaluate_search(documents):
    truth = [{"question": "What does hit rate measure?", "document": "eval-1"}]
    searcher = build_searcher("keyword", documents, fake_embed)
    assert evaluate_search(truth, searcher) == {"hit_rate": 1.0, "mrr": 1.0}
