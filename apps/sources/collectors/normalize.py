import hashlib
import re
from datetime import UTC, datetime
from html import unescape
from html.parser import HTMLParser
from urllib.parse import urlsplit, urlunsplit


class _TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []

    def handle_data(self, data: str) -> None:
        if data.strip():
            self.parts.append(data.strip())


def text_from_html(value: str | None) -> str:
    parser = _TextExtractor()
    parser.feed(value or "")
    return re.sub(r"\s+", " ", unescape(" ".join(parser.parts))).strip()


def parse_datetime(value: object) -> datetime | None:
    if isinstance(value, (int, float)):
        # Lever publishes milliseconds; Hacker News publishes seconds.
        seconds = value / 1000 if value > 10_000_000_000 else value
        return datetime.fromtimestamp(seconds, tz=UTC)
    if not isinstance(value, str) or not value.strip():
        return None
    cleaned = value.strip().replace("Z", "+00:00")
    try:
        parsed = datetime.fromisoformat(cleaned)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=UTC)
    return parsed


def normalize_job(source, *, external_id: object, title: str, job_url: str, **values) -> dict:
    parts = urlsplit(job_url.strip())
    stable_url = urlunsplit(
        (parts.scheme.lower(), parts.netloc.lower(), parts.path.rstrip("/"), parts.query, "")
    )
    fingerprint_source = stable_url or f"{source.platform}:{source.identifier}:{external_id}"
    return {
        "external_id": str(external_id),
        "title": title.strip()[:240],
        "company": (values.pop("company", "") or "").strip()[:180],
        "job_url": job_url.strip()[:1000],
        "fingerprint": hashlib.sha256(fingerprint_source.encode("utf-8")).hexdigest(),
        "location": values.pop("location", "").strip()[:240],
        "workplace_type": values.pop("workplace_type", "").strip()[:40],
        "apply_url": values.pop("apply_url", "").strip()[:1000],
        "description": values.pop("description", "").strip(),
        "published_at": values.pop("published_at", None),
        "salary_min": values.pop("salary_min", None),
        "salary_max": values.pop("salary_max", None),
        "salary_currency": values.pop("salary_currency", "").strip()[:8],
        "raw_data": values,
    }
