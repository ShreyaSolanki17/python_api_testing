CREATE_USER_PAYLOAD = {
    "name": "XYZ",
    "job": "QA Engineer"
}

INCOMPLETE_USER_PAYLOADS = [
    {"job": "QA Engineer"},
    {"name": "XYZ"},
    {}
]

INCOMPLETE_USER_PAYLOAD_IDS = [
    "missing_name",
    "missing_job",
    "empty_payload"
]