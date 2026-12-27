import httpx


USER_AGENT = "Cazaempleo/0.1 (local personal job-search assistant)"


def new_client() -> httpx.Client:
    return httpx.Client(
        timeout=httpx.Timeout(20.0, connect=8.0),
        follow_redirects=False,
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
    )


def get_json(url: str, *, params: dict | None = None, client: httpx.Client | None = None) -> object:
    if client is not None:
        response = client.get(url, params=params)
        response.raise_for_status()
        return response.json()
    with new_client() as temporary_client:
        return get_json(url, params=params, client=temporary_client)
