# AI Service Reliability & Incident Triage System
# Part 2: batch processing with loops, lists and dictionaries

sla_ms = 2000  # latency target in milliseconds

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

valid_incidents = []  # one dictionary per good record
invalid_records = []  # one dictionary per rejected record
severity_counts = {"P1": 0, "P2": 0, "P3": 0}

for line_number, raw_record in enumerate(raw_records, start=1):
    fields = raw_record.split("|")

    if len(fields) != 5:
        invalid_records.append({"line": line_number, "reason": "expected five fields"})
        continue  # skip to the next record

    request_id = fields[0].strip().upper()
    task = fields[1].strip().lower()
    latency_text = fields[2].strip()
    status = fields[3].strip().lower()
    message = fields[4].strip()

    prefix = request_id[:4]
    serial = request_id[4:]

    error = ""
    if not (
        prefix == "RUN-"
        and len(serial) == 4
        and serial.isascii()
        and serial.isdecimal()
    ):
        error = "bad request_id"
    elif task not in ("invoice", "ticket", "search"):
        error = "unsupported task"
    elif not (latency_text.isascii() and latency_text.isdecimal()):
        error = "bad latency_ms"
    elif status not in ("ok", "error"):
        error = "unsupported status"
    elif message == "":
        error = "empty message"

    if error:
        invalid_records.append({"line": line_number, "reason": error})
        continue

    latency_ms = int(latency_text)

    if status == "error":
        severity = "P1"
    elif latency_ms > sla_ms:
        severity = "P2"
    else:
        severity = "P3"

    valid_incidents.append(
        {
            "request_id": request_id,
            "task": task,
            "latency_ms": latency_ms,
            "status": status,
            "message": message,
            "severity": severity,
        }
    )
    severity_counts[severity] += 1

# The report runs once, after the loop has finished
print("VALID INCIDENTS")
for incident in valid_incidents:
    print(
        f"{incident['severity']} | {incident['request_id']} | "
        f"{incident['task']} | {incident['latency_ms']} ms | "
        f"{incident['message']}"
    )

print("\nREJECTED RECORDS")
for rejected in invalid_records:
    print(f"Line {rejected['line']}: {rejected['reason']}")

print("\nSUMMARY")
print(f"Total: {len(raw_records)}")
print(f"Valid: {len(valid_incidents)}")
print(f"Invalid: {len(invalid_records)}")
for level, count in severity_counts.items():
    print(f"{level}: {count}")
