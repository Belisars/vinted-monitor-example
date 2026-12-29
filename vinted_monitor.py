"""Print new Vinted listings and price drops for one search.

pip install apify-client
export APIFY_TOKEN=...      # free Apify account: Settings > API & Integrations
python vinted_monitor.py "nike tech fleece" --site fr --max-price 50
"""

import argparse
import os

from apify_client import ApifyClient

ACTOR = "belizars/vinted-smart-monitor-scraper"


def main() -> None:
    parser = argparse.ArgumentParser(description="New Vinted listings and price drops for one search")
    parser.add_argument("keyword")
    parser.add_argument("--site", default="fr", help="fr, de, uk, it, es, pl, nl ...")
    parser.add_argument("--max-price", type=int)
    parser.add_argument("--limit", type=int, default=96)
    args = parser.parse_args()

    run_input = {
        "searchQueries": [args.keyword],
        "countries": [args.site],
        "maxItems": args.limit,
        "monitorMode": True,
        "onlyChanges": True,
        "monitorName": f"example-{args.site}-{args.keyword}"[:60],
    }
    if args.max_price:
        run_input["priceTo"] = args.max_price

    client = ApifyClient(os.environ["APIFY_TOKEN"])
    run = client.actor(ACTOR).call(run_input=run_input, logger=None)
    status = run["status"] if isinstance(run, dict) else run.status
    if status != "SUCCEEDED":
        raise SystemExit(f"Run ended with status {status}")
    dataset_id = run["defaultDatasetId"] if isinstance(run, dict) else run.default_dataset_id
    for item in client.dataset(dataset_id).iterate_items():
        label = "DROP" if item.get("changeType") == "price_drop" else "NEW "
        print(label, item["price"], item["currency"], "|", item["title"], "|", item["url"])


if __name__ == "__main__":
    main()
