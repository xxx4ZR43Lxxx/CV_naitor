from urllib.parse import quote

from apps.sources.collectors.http import get_json
from apps.sources.collectors.normalize import normalize_job, parse_datetime, text_from_html


def fetch_ashby(source) -> list[dict]:
    if not source.identifier:
        raise ValueError("Ashby necesita el slug público del tablero de una empresa.")
    board = quote(source.identifier, safe="")
    payload = get_json(
        f"https://api.ashbyhq.com/posting-api/job-board/{board}",
        params={"includeCompensation": "true"},
    )
    results = []
    for item in payload.get("jobs", []):
        if item.get("isListed") is False:
            continue
        location = item.get("location", "")
        results.append(
            normalize_job(
                source,
                external_id=item.get("id") or item.get("jobUrl", ""),
                title=item.get("title", "Sin título"),
                job_url=item.get("jobUrl", ""),
                company=source.name,
                apply_url=item.get("applyUrl", ""),
                location=location,
                workplace_type=item.get("workplaceType", ""),
                description=text_from_html(item.get("descriptionHtml", ""))
                or item.get("descriptionPlain", ""),
                published_at=parse_datetime(item.get("publishedAt")),
                raw_data=item,
            )
        )
    return results
