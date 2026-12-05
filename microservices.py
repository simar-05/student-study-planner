import json
from urllib.request import Request, urlopen
from datetime import date

DATE_URL = "http://127.0.0.1:3001"
EXPORT_URL = "http://127.0.0.1:5001"
STATISTICS_URL = "http://127.0.0.1:5002"
QUOTE_URL = "http://127.0.0.1:5003"


def send_request(url, data=None):
    if data is None:
        request = Request(url, method="GET")
    else:
        request = Request(
            url,
            data=json.dumps(data).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )

    with urlopen(request, timeout=3) as response:
        return response.read()


def get_quote():
    response = send_request(
        f"{QUOTE_URL}/quote?tag=motivation"
    )
    result = json.loads(response)
    return result["quote"], result["author"]


def get_completion(completed, total):
    response = send_request(
        f"{STATISTICS_URL}/completion",
        {"completed": completed, "total": total}
    )
    return json.loads(response)["completion_percentage"]


def get_days_remaining(due_date):
    response = send_request(
        f"{DATE_URL}/daysRemaining",
        {
            "initial_date": date.today().isoformat(),
            "target_date": due_date
        }
    )
    return json.loads(response)["days_remaining"]


def export_assignments(records, file_format):
    return send_request(
        f"{EXPORT_URL}/export",
        {
            "format": file_format,
            "records": records
        }
    )
