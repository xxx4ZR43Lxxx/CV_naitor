import re

from apps.sources.collectors.http import get_json, new_client
from apps.sources.collectors.normalize import normalize_job, parse_datetime, text_from_html

BASE_URL = "https://hacker-news.firebaseio.com/v0"


def fetch_hacker_news(source) -> list[dict]:
    results = []
    seen_ids = set()
    configuration = source.configuration
    item_limit = min(max(int(configuration.get("item_limit", 30)), 1), 60)
    ask_search_limit = min(max(int(configuration.get("ask_search_limit", 40)), 1), 60)
    comment_limit = min(max(int(configuration.get("comment_limit", 30)), 1), 50)

    with new_client() as client:
        ids = get_json(f"{BASE_URL}/jobstories.json", client=client)
        for item_id in ids[:item_limit]:
            item = get_json(f"{BASE_URL}/item/{item_id}.json", client=client)
            if not item or item.get("deleted") or item.get("dead"):
                continue
            seen_ids.add(str(item_id))
            results.append(
                normalize_job(
                    source,
                    external_id=f"job-{item_id}",
                    title=item.get("title") or "Publicación de empleo en Hacker News",
                    job_url=item.get("url") or f"https://news.ycombinator.com/item?id={item_id}",
                    description=text_from_html(item.get("text", "")),
                    published_at=parse_datetime(item.get("time")),
                    raw_data=item,
                )
            )

        ask_ids = get_json(f"{BASE_URL}/askstories.json", client=client)
        hiring_thread = None
        for story_id in ask_ids[:ask_search_limit]:
            story = get_json(f"{BASE_URL}/item/{story_id}.json", client=client)
            if story and re.search(r"\bwho is hiring\b", story.get("title", ""), re.IGNORECASE):
                hiring_thread = story
                break

        if hiring_thread:
            thread_id = hiring_thread["id"]
            for comment_id in (hiring_thread.get("kids") or [])[:comment_limit]:
                comment = get_json(f"{BASE_URL}/item/{comment_id}.json", client=client)
                if not comment or comment.get("deleted") or comment.get("dead"):
                    continue
                if str(comment_id) in seen_ids:
                    continue
                text = text_from_html(comment.get("text", ""))
                if not text:
                    continue
                first_line = text.split("\n", 1)[0].strip()
                results.append(
                    normalize_job(
                        source,
                        external_id=f"hiring-{comment_id}",
                        title=first_line or "Vacante publicada en Who is Hiring",
                        job_url=f"https://news.ycombinator.com/item?id={comment_id}",
                        description=text,
                        published_at=parse_datetime(comment.get("time")),
                        raw_data={"thread_id": thread_id, "comment": comment},
                    )
                )
    return results
