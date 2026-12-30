"""Compare keyword, vector and hybrid search. CI fails when the app's mode is too weak.

uv run python evals/retrieval.py --min-hit-rate 0.8
uv run --group eval python evals/retrieval.py --mlflow
"""

import argparse
import json
import sys
from pathlib import Path

from ragapp.config import get_settings
from ragapp.data import fetch_documents
from ragapp.evaluation import evaluate_search
from ragapp.search import MODES, build_searcher, fastembed_embedder


def main() -> int:
    settings = get_settings()
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default=settings.data_source)
    parser.add_argument("--ground-truth", default="data/ground_truth.json")
    parser.add_argument("--limit", type=int, default=3)
    parser.add_argument("--min-hit-rate", type=float, default=0.0)
    parser.add_argument("--mlflow", action="store_true", help="log every mode as an MLflow run")
    args = parser.parse_args()

    documents = fetch_documents(args.data)
    ground_truth = json.loads(Path(args.ground_truth).read_text(encoding="utf-8"))
    embed = fastembed_embedder(settings.embedding_model)
    results = {
        mode: evaluate_search(ground_truth, build_searcher(mode, documents, embed), args.limit)
        for mode in MODES
    }

    print(f"{'mode':<10}{'hit_rate':>10}{'mrr':>8}")
    for mode, metrics in results.items():
        print(f"{mode:<10}{metrics['hit_rate']:>10.3f}{metrics['mrr']:>8.3f}")

    if args.mlflow:
        import mlflow

        mlflow.set_tracking_uri("sqlite:///mlflow.db")
        mlflow.set_experiment("retrieval")
        for mode, metrics in results.items():
            with mlflow.start_run(run_name=mode):
                mlflow.log_params({"mode": mode, "limit": args.limit, "data": args.data})
                mlflow.log_metrics(metrics)

    score = results[settings.search_mode]["hit_rate"]
    if score < args.min_hit_rate:
        print(f"{settings.search_mode} hit rate {score:.3f} is below {args.min_hit_rate}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
