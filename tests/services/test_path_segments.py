"""An ID from a caller must stay 1 segment of the request path."""

from __future__ import annotations

import httpx
import pytest
import respx
from hypothesis import given
from hypothesis import strategies as st

from mtg_mcp_server.services.base import BaseClient, ServiceError, path_segment
from mtg_mcp_server.services.moxfield import MoxfieldClient
from mtg_mcp_server.services.mtggoldfish import MTGGoldfishClient
from mtg_mcp_server.services.scryfall import ScryfallClient
from mtg_mcp_server.services.spellbook import SpellbookClient
from mtg_mcp_server.services.topdeck import TopDeckClient

BASE_URL = "https://api.test"

# Client, method, arguments with "{}" for the hostile ID, expected path
CALLS = [
    (ScryfallClient, "get_rulings", ["{}"], "/cards/{}/rulings"),
    (ScryfallClient, "get_set", ["{}"], "/sets/{}"),
    (SpellbookClient, "get_combo", ["{}"], "/variants/{}/"),
    (MoxfieldClient, "get_deck", ["{}"], "/v3/decks/all/{}"),
    (MTGGoldfishClient, "get_metagame", ["{}"], "/metagame/{}/full"),
    (MTGGoldfishClient, "get_archetype", ["{}", "Boros Energy"], "/archetype/{}-boros-energy"),
    (MTGGoldfishClient, "get_format_staples", ["{}"], "/format-staples/{}"),
    (TopDeckClient, "get_player", ["{}", "p1"], "/v2/tournaments/{}/players/p1"),
    (TopDeckClient, "get_player", ["t1", "{}"], "/v2/tournaments/t1/players/{}"),
]


def _client(cls: type[BaseClient]) -> BaseClient:
    client = cls(BASE_URL, api_key="key") if cls is TopDeckClient else cls(BASE_URL)
    client.rate_limit_rps = 1000
    return client


@pytest.mark.parametrize(("cls", "method", "args", "path"), CALLS)
@respx.mock
async def test_id_cannot_change_the_path(
    cls: type[BaseClient], method: str, args: list[str], path: str
) -> None:
    route = respx.route(host="api.test").mock(return_value=httpx.Response(404))
    async with _client(cls) as client:
        with pytest.raises(ServiceError):
            await getattr(client, method)(*[a.format("../../users/x?y=1#z") for a in args])

    sent = route.calls.last.request.url.raw_path.decode()
    assert sent == path.format("..%2F..%2Fusers%2Fx%3Fy%3D1%23z")


@pytest.mark.parametrize(
    ("cls", "method", "args"), [c[:3] for c in CALLS if c[1] != "get_archetype"]
)
@respx.mock
async def test_dot_segment_is_rejected_before_the_request(
    cls: type[BaseClient], method: str, args: list[str]
) -> None:
    route = respx.route(host="api.test").mock(return_value=httpx.Response(200))
    async with _client(cls) as client:
        with pytest.raises(ServiceError, match="Invalid ID"):
            await getattr(client, method)(*[a.format("..") for a in args])

    assert not route.called


@given(st.text() | st.text(alphabet="./\\?#%:@ a"))
def test_any_text_stays_one_segment(value: str) -> None:
    try:
        segment = path_segment(value)
    except ServiceError:
        return

    url = httpx.URL(BASE_URL).join(f"/before/{segment}/after")
    assert url.host == "api.test"
    assert url.raw_path.decode() == f"/before/{segment}/after"
    assert "/" not in segment
    assert url.path == f"/before/{value}/after"
