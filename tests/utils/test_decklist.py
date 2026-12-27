"""Tests for decklist parsing utility."""

from hypothesis import given
from hypothesis import strategies as st

from mtg_mcp_server.utils.decklist import parse_decklist


class TestParseDecklist:
    """parse_decklist handles various entry formats."""

    def test_quantity_x_format(self) -> None:
        result = parse_decklist(["4x Lightning Bolt"])
        assert result == [(4, "Lightning Bolt")]

    def test_quantity_space_format(self) -> None:
        result = parse_decklist(["4 Lightning Bolt"])
        assert result == [(4, "Lightning Bolt")]

    def test_no_quantity_defaults_to_1(self) -> None:
        result = parse_decklist(["Sol Ring"])
        assert result == [(1, "Sol Ring")]

    def test_multiple_entries(self) -> None:
        result = parse_decklist(["4x Lightning Bolt", "2x Counterspell", "Sol Ring"])
        assert result == [(4, "Lightning Bolt"), (2, "Counterspell"), (1, "Sol Ring")]

    def test_empty_entries_skipped(self) -> None:
        result = parse_decklist(["", "  ", "Sol Ring", ""])
        assert result == [(1, "Sol Ring")]

    def test_empty_list(self) -> None:
        result = parse_decklist([])
        assert result == []

    def test_whitespace_trimmed(self) -> None:
        result = parse_decklist(["  4x Lightning Bolt  "])
        assert result == [(4, "Lightning Bolt")]

    def test_single_digit_quantity(self) -> None:
        result = parse_decklist(["1x Sol Ring"])
        assert result == [(1, "Sol Ring")]

    def test_large_quantity(self) -> None:
        result = parse_decklist(["20x Plains"])
        assert result == [(20, "Plains")]

    def test_card_with_comma(self) -> None:
        result = parse_decklist(["1x Muldrotha, the Gravetide"])
        assert result == [(1, "Muldrotha, the Gravetide")]

    def test_card_with_apostrophe(self) -> None:
        result = parse_decklist(["1x Urza's Saga"])
        assert result == [(1, "Urza's Saga")]

    def test_too_long_quantity_is_part_of_the_name(self) -> None:
        entry = f"{'9' * 5000} Island"
        assert parse_decklist([entry]) == [(1, entry)]

    @given(st.text() | st.from_regex(r"\d+x?\s+\w+", fullmatch=True))
    def test_any_text_gives_at_most_one_named_card(self, entry: str) -> None:
        parsed = parse_decklist([entry])
        assert len(parsed) == (1 if entry.strip() else 0)
        assert all(name for _, name in parsed)
