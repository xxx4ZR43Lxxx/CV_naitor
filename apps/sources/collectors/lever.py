from urllib.parse import quote

from apps.sources.collectors.http import get_json
from apps.sources.collectors.normalize import normalize_job, parse_datetime, text_from_html


def fetch_lever(source) -> list[dict]:
    if not source.identifier:
        raise ValueError("Lever necesita el slug público del tablero de una empresa.")
    site = quote(source.identifier, safe="")
    payload = get_json(f"https://api.lever.co/v0/postings/{site}", params={"mode": "json"})
    results = []
    for item in payload:
        categories = item.get("categories") or {}
        results.append(
            normalize_job(
                source,
                external_id=item["id"],
                title=item.get("text", "Sin título"),
                job_url=item.get("hostedUrl", ""),
                company=source.name,
                apply_url=item.get("applyUrl", ""),
                location=categories.get("location", ""),
                workplace_type=categories.get("commitment", ""),
                description=text_from_html(item.get("description", ""))
                or item.get("descriptionPlain", ""),
                published_at=parse_datetime(item.get("createdAt")),
                raw_data=item,
            )
        )
    return results
