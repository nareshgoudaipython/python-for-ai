# AI Service Reliability & Incident Triage System
# Part 1: single-record processing

sla_ms = 2000  # latency target in milliseconds

print("AI Service Incident Monitor")
print("-" * 32)

raw_record = input("Enter request record: ")
fields = raw_record.split("|")

if len(fields) != 5:
    print("Invalid record: expected five fields.")
else:
    # Normalize: remove extra spaces and fix letter case
    request_id = fields[0].strip().upper()
    task = fields[1].strip().lower()
    latency_text = fields[2].strip()
    status = fields[3].strip().lower()
    message = fields[4].strip()

    prefix = request_id[:4]
    serial = request_id[4:]

    # Validate in field order; only the first failure is reported
    error = ""
    if not (
        prefix == "RUN-"
        and len(serial) == 4
        and serial.isascii()
        and serial.isdecimal()
    ):
        error = "request_id must be RUN- followed by four digits."
    elif task not in ("invoice", "ticket", "search"):
        error = "task must be invoice, ticket or search."
    elif not (latency_text.isascii() and latency_text.isdecimal()):
        error = "latency_ms must be a non-negative whole number."
    elif status not in ("ok", "error"):
        error = "status must be ok or error."
    elif message == "":
        error = "message must not be empty."

    if error:
        print(f"Invalid record: {error}")
    else:
        # Safe to convert, because the text was validated above
        latency_ms = int(latency_text)
        latency_seconds = latency_ms / 1000

        # A failure outranks slowness, so check it first
        if status == "error":
            severity = "P1 - Critical"
        elif latency_ms > sla_ms:
            severity = "P2 - Warning"
        else:
            severity = "P3 - Normal"

        print(f"Request ID: {request_id}")
        print(f"Task: {task}")
        print(f"Status: {status}")
        print(f"Latency: {latency_ms} ms ({latency_seconds:.2f} s)")
        print(f"SLA target: {sla_ms} ms")
        print(f"Severity: {severity}")
        print(f"Message: {message}")
