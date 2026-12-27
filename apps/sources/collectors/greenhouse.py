from urllib.parse import quote

from apps.sources.collectors.http import get_json
from apps.sources.collectors.normalize import normalize_job, parse_datetime, text_from_html


def fetch_greenhouse(source) -> list[dict]:
    if not source.identifier:
        raise ValueError("Greenhouse necesita el slug público del tablero de una empresa.")
    token = quote(source.identifier, safe="")
    payload = get_json(f"https://boards-api.greenhouse.io/v1/boards/{token}/jobs", params={"content": "true"})
    results = []
    for item in payload.get("jobs", []):
        location = (item.get("location") or {}).get("name", "")
        results.append(
            normalize_job(
                source,
                external_id=item["id"],
                title=item.get("title", "Sin título"),
                job_url=item.get("absolute_url", ""),
                company=source.name,
                location=location,
                description=text_from_html(item.get("content", "")),
                published_at=parse_datetime(item.get("updated_at")),
                raw_data=item,
            )
        )
    return results
