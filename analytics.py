from mitmproxy import http
import json
import csv
from datetime import datetime
import os

OUTPUT_FILE = "analytics_events.csv"

# Create CSV file with headers (only once)
if not os.path.exists(OUTPUT_FILE):
    with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "timestamp",
            "url",
            "event_name",
            "request_payload",
            "response_payload",
            "status_code"
        ])

def response(flow: http.HTTPFlow):
    try:
        url = flow.request.pretty_url.lower()

        # 🔍 Filter analytics / telemetry endpoints
        keywords = ["analytics", "event", "track", "telemetry", "collect"]
        if not any(k in url for k in keywords):
            return

        timestamp = datetime.now().isoformat()
        status_code = flow.response.status_code

        request_payload = ""
        response_payload = ""
        event_name = ""

        # 📥 Request payload
        if flow.request.content:
            try:
                request_json = json.loads(flow.request.content)
                request_payload = json.dumps(request_json)

                # Try to auto-detect event name
                if isinstance(request_json, dict):
                    event_name = (
                        request_json.get("event")
                        or request_json.get("event_name")
                        or request_json.get("name")
                        or ""
                    )
            except Exception:
                request_payload = flow.request.content.decode("utf-8", errors="ignore")

        # 📤 Response payload
        if flow.response.content:
            try:
                response_json = json.loads(flow.response.content)
                response_payload = json.dumps(response_json)
            except Exception:
                response_payload = flow.response.content.decode("utf-8", errors="ignore")

        # ✍️ Write to CSV
        with open(OUTPUT_FILE, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                timestamp,
                flow.request.pretty_url,
                event_name,
                request_payload,
                response_payload,
                status_code
            ])

        print(f"📊 Captured event → {event_name or 'UNKNOWN'}")

    except Exception as e:
        print("❌ Error capturing analytics:", e)
