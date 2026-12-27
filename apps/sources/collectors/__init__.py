from apps.sources.collectors.ashby import fetch_ashby
from apps.sources.collectors.greenhouse import fetch_greenhouse
from apps.sources.collectors.hacker_news import fetch_hacker_news
from apps.sources.collectors.lever import fetch_lever
from apps.sources.models import Source


def collect(source: Source) -> list[dict]:
    if source.platform == Source.Platform.GREENHOUSE:
        return fetch_greenhouse(source)
    if source.platform == Source.Platform.LEVER:
        return fetch_lever(source)
    if source.platform == Source.Platform.ASHBY:
        return fetch_ashby(source)
    if source.platform == Source.Platform.HACKER_NEWS:
        return fetch_hacker_news(source)
    raise ValueError(f"Plataforma no compatible: {source.platform}")
