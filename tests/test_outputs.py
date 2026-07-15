import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")

EXPECTED_KEYS = {
    "total_requests",
    "unique_ips",
    "top_path",
}


def calculate_expected_report() -> dict[str, object]:
    paths: Counter[str] = Counter()
    ips: set[str] = set()
    total_requests = 0

    for raw_line in LOG_PATH.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()

        if not line:
            continue

        fields = line.split()
        assert fields, "encountered an invalid nonempty log line"

        total_requests += 1
        ips.add(fields[0])

        match = re.search(
            r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS) (\S+) ',
            line,
        )

        if match:
            paths[match.group(1)] += 1

    assert paths, "access log contains no recognized request paths"

    return {
        "total_requests": total_requests,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def load_report() -> dict[str, object]:
    assert REPORT_PATH.is_file(), "missing /app/report.json"

    try:
        report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError("report.json is not valid JSON") from exc

    assert isinstance(report, dict), "report.json must contain a JSON object"
    return report


def test_report_has_exact_schema():
    report = load_report()

    assert set(report) == EXPECTED_KEYS, (
        f"expected exactly {sorted(EXPECTED_KEYS)}, "
        f"but found {sorted(report)}"
    )


def test_report_contains_correct_values():
    report = load_report()
    expected = calculate_expected_report()

    assert report == expected, f"expected {expected}, but found {report}"
