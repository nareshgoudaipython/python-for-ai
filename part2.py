# AI Service Reliability & Incident Triage System
# Part 3: reusable functions and an external API

import json
import urllib.request

SLA_MS = 2000
# Free practice API: it replies as if it saved the data, but stores nothing
ALERT_URL = "https://jsonplaceholder.typicode.com/posts"

raw_records = [
    " run-0001 | INVOICE | 850 | OK | Invoice extraction completed ",
    "RUN-0002|ticket|2000|ok|Ticket classification completed",
    "RUN-0003|search|2001|ok|Search response delayed",
    "RUN-0004|invoice|3500|error|Model request timed out",
    "RUN-0005|ticket|0|ok|Cached response",
    "RUN-0006|search|abc|ok|Invalid latency field",
    "RUN-0007|ticket|-15|ok|Negative duration",
    "RUN-0008|invoice|1250|pending|Unexpected status",
    "RUN-09|search|800|ok|Invalid request identifier",
    "RUN-0010|unknown|1200|ok|Unknown task type",
    "RUN-0011|ticket|1350|ok|   ",
    "RUN-0012|invoice|950|ok",
    "RUN-0013|invoice|100|ok|extra|separator",
]


def parse_record(raw_record):
    """Return (incident, "") if valid, or (None, reason) if invalid."""
    fields = raw_record.split("|")
    if len(fields) != 5:
        return None, "expected five fields"

    request_id = fields[0].strip().upper()
    task = fields[1].strip().lower()
    latency_text = fields[2].strip()
    status = fields[3].strip().lower()
    message = fields[4].strip()
    serial = request_id[4:]

    if not (
        request_id[:4] == "RUN-"
        and len(serial) == 4
        and serial.isascii()
        and serial.isdecimal()
    ):
        return None, "bad request_id"
    if task not in ("invoice", "ticket", "search"):
        return None, "unsupported task"
    if not (latency_text.isascii() and latency_text.isdecimal()):
        return None, "bad latency_ms"
    if status not in ("ok", "error"):
        return None, "unsupported status"
    if message == "":
        return None, "empty message"

    incident = {
        "request_id": request_id,
        "task": task,
        "latency_ms": int(latency_text),
        "status": status,
        "message": message,
    }
    return incident, ""


def classify_severity(status, latency_ms, sla_ms=SLA_MS):
    """Apply the priority rules in order."""
    if status == "error":
        return "P1"
    if latency_ms > sla_ms:
        return "P2"
    return "P3"


def process_batch(records):
    """Split records into valid incidents and rejected records."""
    valid, invalid = [], []
    for line_number, raw_record in enumerate(records, start=1):
        incident, error = parse_record(raw_record)
        if error:
            invalid.append({"line": line_number, "reason": error})
            continue
        incident["severity"] = classify_severity(
            incident["status"], incident["latency_ms"]
        )
        valid.append(incident)
    return valid, invalid


def print_report(valid, invalid):
    print("VALID INCIDENTS")
    for item in valid:
        print(
            f"{item['severity']} | {item['request_id']} | "
            f"{item['task']} | {item['latency_ms']} ms | {item['message']}"
        )

    print("\nREJECTED RECORDS")
    for item in invalid:
        print(f"Line {item['line']}: {item['reason']}")

    print("\nSUMMARY")
    print(f"Total: {len(valid) + len(invalid)}")
    print(f"Valid: {len(valid)}")
    print(f"Invalid: {len(invalid)}")
    for level in ("P1", "P2", "P3"):
        count = sum(1 for item in valid if item["severity"] == level)
        print(f"{level}: {count}")


def send_alert(incident):
    """POST one incident as JSON. Return True if the API accepts it."""
    body = json.dumps(incident).encode("utf-8")
    request = urllib.request.Request(
        ALERT_URL,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            return response.status == 201  # 201 means "created"
    except OSError as problem:  # no internet, timeout or server error
        print(f"API problem: {problem}")
        return False


def main():
    valid, invalid = process_batch(raw_records)
    print_report(valid, invalid)

    print("\nALERTS")
    for incident in valid:
        if incident["severity"] == "P1":
            result = "sent" if send_alert(incident) else "not sent"
            print(f"{incident['request_id']}: {result}")


if __name__ == "__main__":
    main()
