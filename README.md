# Vinted monitor example (Python)

Get new listings and price drops for a Vinted search from Python. The script calls the [Vinted Scraper & Monitor](https://apify.com/belizars/vinted-smart-monitor-scraper) Actor on Apify, which I maintain. It does not need a Vinted account.

## Setup

```bash
pip install -r requirements.txt
export APIFY_TOKEN=your_token   # free Apify account: Settings > API & Integrations
python vinted_monitor.py "nike tech fleece" --site fr --max-price 50
```

The first run prints the current listings. Later runs print only new listings and price drops:

```
NEW  42 EUR | Veste Nike Tech Fleece noire à capuche M | https://www.vinted.fr/items/...
DROP 35 EUR | ...
```

Run it from cron to check regularly, or create a schedule in Apify.

## Telegram alerts with n8n

[n8n/vinted-telegram.json](n8n/vinted-telegram.json) is an n8n workflow that sends new listings and price drops to Telegram every 30 minutes. Import it, add your Apify token and Telegram bot, and fill in the "Settings" node. The setup steps are in the note inside the workflow.

## Cost

The Actor costs $0.30 per 1,000 returned listings plus $0.00005 per run. Listings that did not change are not charged in this mode.

## Limits

- Asking prices only. Vinted does not show sold prices in search.
- Price drops are found while the listing is still within the checked results.
- Use the data lawfully: listings can contain personal data.

Not affiliated with Vinted.
