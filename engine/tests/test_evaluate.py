import json

import pytest

from minisearch.evaluate import main, markdown, ndcg_at, precision_at, reciprocal_rank, svg_chart

GRADES = {"a": 2, "b": 1, "c": 1}


def test_metrics():
    assert precision_at(["a", "x", "b"], GRADES) == pytest.approx(0.2)
    assert reciprocal_rank(["x", "y", "b"], GRADES) == pytest.approx(1 / 3)
    assert reciprocal_rank(["x"], GRADES) == 0
    assert ndcg_at(["a", "b", "c"], GRADES) == pytest.approx(1)
    assert ndcg_at(["b", "a"], GRADES) < ndcg_at(["a", "b"], GRADES)
    assert ndcg_at(["a"], {}) == 0


@pytest.fixture
def queries(tmp_path):
    path = tmp_path / "queries.json"
    labels = [
        {"query": "binary search", "relevant": {"Binary search algorithm": 2, "Binary search tree": 1}},
        {
            "query": "programming language",
            "relevant": {"Python (programming language)": 2, "Java (programming language)": 2},
        },
    ]
    path.write_text(json.dumps({"queries": labels}))
    return path


def test_scoring_writes_every_output(tmp_path, index_path, queries):
    root = tmp_path / "repo"
    for d in ("engine/eval", "web/src/data"):
        (root / d).mkdir(parents=True)
    (root / "README.md").write_text("intro\n<!-- eval:start -->\nold\n<!-- eval:end -->\nend\n")
    main(["--index", str(index_path), "--queries", str(queries), "--root", str(root)])

    result = json.loads((root / "engine/eval/results.json").read_text())
    assert result["queries"] == 2 and len(result["per_query"]) == 2
    assert [m["label"] for m in result["methods"]] == ["TF-IDF", "BM25", "BM25 + PageRank"]
    for m in result["methods"]:
        assert m["mrr"] == 1.0 and 0 < m["p10"] <= 0.2
    web = json.loads((root / "web/src/data/eval.json").read_text())
    assert "per_query" not in web and web["methods"] == result["methods"]
    readme = (root / "README.md").read_text()
    assert "old" not in readme and "| BM25 + PageRank | 0.200 | 1.000 |" in readme and readme.endswith("end\n")
    assert (root / "docs/eval-chart.svg").read_text().count("<path") == 9


def test_pool_lists_candidates_with_existing_labels(tmp_path, index_path, queries):
    out = tmp_path / "pool.json"
    main(["--index", str(index_path), "--queries", str(queries), "--pool", str(out)])
    pooled = json.loads(out.read_text())
    assert pooled[0]["candidates"]["Binary search algorithm"] == 2
    assert pooled[1]["candidates"]["Machine learning"] is None


def test_markdown_and_svg_escape_nothing_unexpected():
    result = {
        "date": "2026-12-19",
        "queries": 1,
        "documents": 1234,
        "pr_weight": 0.2,
        "methods": [{"mode": "bm25", "label": "BM25", "p10": 0.5, "mrr": 1.0, "ndcg10": 0.0}],
    }
    assert "1,234 documents" in markdown(result)
    svg = svg_chart(result)
    assert svg.startswith("<svg") and "BM25, nDCG@10: 0.000" in svg


def test_review_round_trip(tmp_path, index_path, queries):
    out = tmp_path / "review.md"
    main(["--index", str(index_path), "--queries", str(queries), "--review", str(out)])
    text = out.read_text(encoding="utf-8")
    assert "## 1. binary search" in text and "## 2. programming language" in text
    assert "| 2 | [Binary search algorithm](https://en.wikipedia.org/wiki/Binary_search) |" in text
    assert "| 0 | [Machine learning](" in text

    edited = text.replace("| 2 | [Binary search algorithm]", "| 1 | [Binary search algorithm]")
    edited = edited.replace("| 0 | [Machine learning](", "| 1 | [Machine learning](")
    out.write_text(edited, encoding="utf-8")
    main(["--queries", str(queries), "--apply", str(out)])
    labels = json.loads(queries.read_text())["queries"]
    assert labels[0]["relevant"] == {"Binary search algorithm": 1, "Binary search tree": 1}
    assert labels[1]["relevant"]["Machine learning"] == 1


def test_apply_rejects_a_mismatched_review(tmp_path, queries):
    bad = tmp_path / "bad.md"
    bad.write_text("## 1. something else\n\n| 2 | [X](u) | s | 1 |\n## 2. programming language\n")
    with pytest.raises(ValueError, match="does not match"):
        main(["--queries", str(queries), "--apply", str(bad)])
    bad.write_text("## 1. binary search\n")
    with pytest.raises(ValueError, match="expected 2"):
        main(["--queries", str(queries), "--apply", str(bad)])
