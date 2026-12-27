# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [5.2.1] - 2026-12-27

v5.2.1 hardens API requests against crafted IDs and stops `budget_upgrade` from timing out.

### Changed
- The fallback Comprehensive Rules URL points to the 6 November 2026 file. The server uses it only when it cannot find the current file on the official rules page.

### Fixed
- A bulk data download with a damaged gzip body now fails with a bulk data error. Before, the raw `zlib.error` escaped, so a failed refresh did not fall back to the cached cards.
- Board wipes include "each creature gets -X/-X" (The Meathook Massacre). `sideboard_guide` and `sideboard_matrix` mark such cards IN against aggro, and `suggest_sideboard` searches find them.
- `sideboard_guide` and `sideboard_matrix` classify a matchup by its strategy word before its colour or guild words. "Esper Midrange" is midrange, "UW Tempo" is tempo and "Esper Combo" is combo; before, all three were control. The guide and the matrix now agree on these names.
- An ID, set code or format with a `/`, `?`, `#` or `..` can no longer request another address on the same API. It is encoded or rejected. This covers the Scryfall, Commander Spellbook, Moxfield, MTGGoldfish and TopDeck.gg tools.
- A card quantity or an "N-drop" number with more than 9 digits is read as text. Before, a very long number stopped the tool with a Python error.
- `budget_upgrade` looks up prices in bulk data first and calls Scryfall only for cards bulk data lacks. Before, it made 1 live Scryfall call per EDHREC staple (often 200+), hit Scryfall's rate limit and timed out.

[5.2.1]: https://github.com/joaocarmo/mtg-mcp-server/compare/v5.2.0...v5.2.1

## [5.2.0] - 2026-10-28

v5.2.0 adds a TopDeck.gg backend for paper tournament results and the cEDH metagame.

### Added
- TopDeck.gg backend with 4 tools: `topdeck_search_tournaments`, `topdeck_tournament`, `topdeck_player_deck` and `topdeck_metagame`. They give completed tournament results, standings, decklists and the commander or archetype metagame with top-cut conversion. The tools appear only when `MTG_MCP_TOPDECK_API_KEY` is set; keys are free from the [TopDeck.gg developer portal](https://topdeck.gg/developers).

[5.2.0]: https://github.com/joaocarmo/mtg-mcp-server/compare/v5.1.3...v5.2.0

## [5.1.3] - 2026-10-27

v5.1.3 recognises more colour hoser wordings in the sideboard guide and matrix.

### Fixed
- `sideboard_guide` and `sideboard_matrix` also recognise hosers worded "target X …" or "target X or Y …", such as Red and Blue Elemental Blast, Celestial Purge and Flashfreeze. They now get the colour-based verdict.

[5.1.3]: https://github.com/joaocarmo/mtg-mcp-server/compare/v5.1.2...v5.1.3

## [5.1.2] - 2026-10-27

v5.1.2 lets `precon_upgrade` and `commander_comparison` run with bulk data disabled.

### Fixed
- `precon_upgrade` and `commander_comparison` work with bulk data disabled (`MTG_MCP_ENABLE_BULK_DATA=false`). They look cards up through the Scryfall API instead. Their footer now names Scryfall, since either source may have answered.

[5.1.2]: https://github.com/joaocarmo/mtg-mcp-server/compare/v5.1.1...v5.1.2

## [5.1.1] - 2026-10-27

v5.1.1 makes the sideboard guide and matrix judge colour hosers by the matchup's colours.

### Fixed
- `sideboard_guide` and `sideboard_matrix` judge colour hosers by the matchup's colours. A card with "protection from X", "and from X" or "if it's X" is IN when the matchup plays X and OUT when it doesn't. The colours come from MTGGoldfish when the matchup is a metagame archetype, otherwise from the matchup name ("Izzet Prowess", "Mono-Green Tron", "BUG Delver"). Unknown colours keep the strategy-based verdict.
- Graveyard hate now includes "exile target player's graveyard" (Tormod's Crypt) and board wipes include "damage to each creature" (Pyroclasm). This also widens `suggest_sideboard` searches.
- More archetype names map to a strategy: Goblins, Merfolk, Initiative and Ocelot Pride as aggro; Show and Tell, Sneak and Show, Oops All Spells, Doomsday, Painter and Lands as combo. Ported from upstream ([j4th/mtg-mcp-server#63](https://github.com/j4th/mtg-mcp-server/issues/63)).

[5.1.1]: https://github.com/joaocarmo/mtg-mcp-server/compare/v5.1.0...v5.1.1

## [5.1.0] - 2026-10-26

v5.1.0 keeps sideboard suggestions on colour and lets three workflows work while bulk data is down.

### Fixed
- `suggest_sideboard` now only suggests cards within the deck's colour identity. Colourless cards still qualify. Categories with no on-colour answer are listed in `data["empty_categories"]` and noted in the output. Ported from upstream ([j4th/mtg-mcp-server#64](https://github.com/j4th/mtg-mcp-server/issues/64)).
- `complete_deck`, `precon_upgrade` and `commander_comparison` fall back to the Scryfall API for card lookups when bulk data can't load, instead of failing. `complete_deck` notes when it can't search for suggestions. Card resolution now makes one bulk-data call per request, so an outage costs one failed load instead of one per card. Ported from upstream.

[5.1.0]: https://github.com/joaocarmo/mtg-mcp-server/compare/v5.0.0...v5.1.0

## [5.0.0] - 2026-10-22

v5.0.0 moves to FastMCP 4 and fixes `complete_deck`.
This is a breaking change: `sideboard_matrix` no longer accepts `decklist` (see Removed).

### Changed
- Upgraded to FastMCP 4 (MCP Python SDK v2). The server negotiates the 2026-07-28 protocol with new clients; older clients keep working. The upgrade leaves tool input schemas unchanged; `ping` no longer advertises an output schema.
- Refreshed all dependencies to their latest releases. Python 3.14 and 3.15 are now tested and supported.

### Removed
- **Breaking:** `sideboard_matrix` no longer takes `decklist`. The tool never read it: the matrix uses only the sideboard. Calls that still pass it are rejected.

### Fixed
- `complete_deck` now resolves format aliases such as `edh` and `cedh`. They get the 100-card target, the commander ratios and the right legality filter.
- `complete_deck` now uses `commander` in the commander format. Suggestions stay within its colour identity. An unknown commander is reported, and suggestions are then not colour-filtered.

## [4.0.0] - 2026-10-21

v4.0.0 trims the client-visible surface to one way of getting each piece of data.
This is a breaking change: the tools, resources, prompts and settings below are gone.
The server now exposes 61 tools (incl. `ping`), 18 prompts and 5 resources
(3 templates, 2 static).

### Removed

#### Tools (and what to use instead)
- `scryfall_card_price` → `scryfall_card_details` (now prints USD, USD foil and EUR)
- `scryfall_whats_new` → `scryfall_search_cards` with a date query, e.g. `date>=2026-10-01 s:fdn f:standard`
- `bulk_card_in_formats` → `bulk_card_lookup` (legalities line now also lists banned and restricted formats)
- `moxfield_deck_info` → `moxfield_decklist` (now prints description, created/updated dates and URL)
- `goldfish_deck_price` → `goldfish_metagame` (paper price per archetype) and `goldfish_archetype_list` (decklist)
- `bulk_format_staples(ranking_mode="tournament")` → `goldfish_format_staples`; `ranking_mode` now accepts `auto`, `edhrec` or `competitive`

#### Resources (and what to use instead)
- `mtg://scryfall/card/{name}` → `scryfall_card_details`
- `mtg://scryfall/card/{name}/rulings` → `scryfall_card_rulings`
- `mtg://scryfall/set/{code}` → `scryfall_set_info`
- `mtg://bulk/card-data/{name}` and `mtg://bulk/card/{name}/formats` → `bulk_card_lookup`
- `mtg://bulk/card/{name}/similar` → `bulk_similar_cards`
- `mtg://bulk/format/{format}/banned` → `bulk_ban_list`
- `mtg://bulk/format/{format}/legal-cards` (a count only) → no replacement
- `mtg://spellbook/combo/{combo_id}` → `spellbook_combo_details`
- `mtg://edhrec/commander/{name}/staples` → `edhrec_commander_staples`
- `mtg://moxfield/moxfield/{deck_id}` → `moxfield_decklist`
- `mtg://goldfish/metagame/{format}` → `goldfish_metagame`
- `mtg://draft/draft/{set_code}/ratings` → `draft_card_ratings` (`limit=0` for all)
- `mtg://tribe/{tribe}/staples` → `tribal_staples`
- `mtg://draft/{set_code}/signals` → `draft_signal_read`
- Structured-content keys that pointed at removed resources: `card_detail_uri_template` (`scryfall_search_cards`) and `full_data_uri` (`draft_card_ratings`)

#### Prompts
- `sealed_session` → call `sealed_pool_build` directly

#### Configuration
- `MTG_MCP_ENABLE_CODE_MODE` and the `code-mode` optional extra (experimental FastMCP CodeMode transform)

#### Other
- Claude Code GitHub workflows and Codecov upload (no secrets configured)
- Spicerack backend (`spicerack_*` tools, `mtg://tournament/{event_format}/recent`, `MTG_MCP_ENABLE_SPICERACK`): the service shut down on 2026-05-27
- Hosted/remote option: Smithery adapter, `smithery.yaml`, FastMCP Horizon and Smithery publish jobs
- Streamable HTTP transport (`MTG_MCP_TRANSPORT`, `MTG_MCP_HTTP_PORT`, `serve:http`); the server is stdio only
- PyPI and MCP Registry publishing (`publish.yml`, `server.json`); install from git instead (see README)

### Changed
- `scryfall_card_details`, `bulk_card_lookup` and `bulk_random_card` print EUR prices (and the foil price when there is no USD price)
- The legalities line of `scryfall_card_details`, `bulk_card_lookup` and `bulk_random_card` lists banned and restricted formats after the legal ones
- `moxfield_decklist` prints the deck description, created/updated dates and URL
- `bulk_format_staples` `auto` mode always uses the competitive heuristic for non-singleton formats (no MTGGoldfish lookup)
- Live tests drive the server over stdio instead of HTTP
- Project URLs point at `joaocarmo/mtg-mcp-server`

### Fixed
- Server crashed on import with selectolax 1.0+ (which `uvx` installs); MTGGoldfish parsing now uses the lexbor backend
- Comprehensive Rules were served from the April 2025 file; the current URL is now discovered from the official rules page on each load, falling back to `MTG_MCP_RULES_URL` (default bumped to 2026-09-25)

### Security
- Upgraded certifi to 2026.10.19 to resolve PYSEC-2026-4320

[5.0.0]: https://github.com/joaocarmo/mtg-mcp-server/compare/v4.0.0...v5.0.0
[4.0.0]: https://github.com/joaocarmo/mtg-mcp-server/compare/v3.0.0...v4.0.0

## [3.0.0] - 2026-04-03

v3.0.0 marks the constructed metagame milestone. The server now covers all major
MTG domains -- Commander, draft/limited, competitive constructed, sideboard strategy,
and deck sharing -- across 8 data sources. This is not a breaking change. All existing
tools retain their parameters and behavior.

### Added

#### Metagame Workflows (4 tools)
- `metagame_snapshot` -- Tiered metagame breakdown (T1/T2/T3) with MTGGoldfish primary, Spicerack fallback
- `archetype_decklist` -- Stock decklist for a competitive archetype with fuzzy name matching
- `archetype_comparison` -- Side-by-side comparison of 2-4 competitive archetypes
- `format_entry_guide` -- Beginner guide for entering a competitive format with budget options

#### Sideboard Workflows (3 tools)
- `suggest_sideboard` -- 15-card sideboard suggestions with format staple markers
- `sideboard_guide` -- In/out plan for a specific matchup with reasoning
- `sideboard_matrix` -- Full sideboard matrix across common matchups

#### Moxfield Provider (2 new tools)
- `moxfield_search_decks` -- Search public Moxfield decks by format, keyword, or sort order
- `moxfield_user_decks` -- List a user's public decks on Moxfield

#### Prompts (2 new, 19 total)
- `explore_format` -- Explore a competitive format's metagame and find your deck
- `build_constructed_deck` -- Build a competitive deck with metagame awareness

#### Infrastructure
- Fuzzy matching utility (`utils/fuzzy.py`) for archetype and matchup name resolution
- `parse_decklist` utility consolidated from duplicated implementations

### Changed
- Moxfield provider: added `search_decks` and `user_decks` tools alongside existing `decklist` and `deck_info`

### Fixed
- `archetype_decklist` double-slug generation causing 404s on MTGGoldfish lookups
- Moxfield `user_decks` search parameter (`filter` not `q`)

### Security
- Upgraded pygments >=2.20.0 to resolve CVE-2026-4539

[3.0.0]: https://github.com/j4th/mtg-mcp-server/compare/v2.2.0...v3.0.0

## [2.1.0] - 2026-04-02

### Added
- `limit` parameter on `scryfall_search_cards` (default 30), `draft_card_ratings` (default 50), and `edhrec_commander_staples` (default 10 per category) — pass `limit=0` for all results
- `sort_by` parameter on `draft_card_ratings` — sort by `gih_wr` (default), `alsa`, `iwd`, or `name`
- `response_format` parameter on `draft_card_ratings` and `edhrec_commander_staples` — `"concise"` mode for shorter output
- Resource URI hints in structured_content: `full_data_uri` on `draft_card_ratings`, `card_detail_uri_template` on `scryfall_search_cards`
- `showing` count in structured_content for tools with limit parameters
- Middleware tool name verification test in orchestrator

### Changed
- Structured_content uses slim field sets instead of full `model_dump()` — 83-97% size reduction on heavy tools
  - `slim_card()`: name, mana_cost, type_line, rarity, price_usd, edhrec_rank
  - `slim_rating()`: name, color, rarity, gih_wr, alsa, iwd, game_count
  - `slim_edhrec_card()`: name, synergy, inclusion, num_decks
  - `slim_combo()`: id, card names, result feature_names, color_identity
  - `slim_rule()`: number, text (drops recursive subrules)
- All 5 rules workflow tools (`rules_lookup`, `keyword_explain`, `rules_interaction`, `rules_scenario`, `combat_calculator`) use `slim_rule()` in structured_content
- Response middleware tightened: per-tool 30KB limit on 3 heaviest tools + global 100KB safety net (was 500KB global)
- Input validation: `sort_by` raises `ToolError` on invalid values, `limit` raises on negative values

### Fixed
- `test_sol_ring_has_prices` live test no longer fails when Oracle Cards printing lacks USD price

[2.1.0]: https://github.com/j4th/mtg-mcp-server/compare/v2.0.0...v2.1.0

## [2.0.0] - 2026-03-29

v2.0.0 marks the feature-complete milestone for the MTG MCP server. This is not a
breaking change -- all existing tools retain their parameters and behavior. The major
version signals the scope of new capabilities added since v1.0.0.

### Added

#### Scryfall Bulk Data Provider (9 tools, namespace: `bulk`)
- `bulk_card_lookup` -- Rate-limit-free card lookup from Scryfall Oracle Cards bulk data
- `bulk_card_search` -- Rate-limit-free card search by name, type, or oracle text
- `bulk_format_legality` -- Check card legality in a format
- `bulk_format_search` -- Search for cards legal in a specific format
- `bulk_format_staples` -- Top-played cards in a format by EDHREC rank
- `bulk_ban_list` -- Banned/restricted cards for a format
- `bulk_card_in_formats` -- Card legality across all formats
- `bulk_random_card` -- Random card with optional format/type filter
- `bulk_similar_cards` -- Find cards similar by type, keywords, or mana cost

#### Scryfall Tools
- `scryfall_whats_new` -- Recently released or previewed cards
- `scryfall_set_info` -- Set metadata by set code

#### Rules Engine (5 tools)
- `rules_lookup` -- Look up rules by number or keyword search
- `keyword_explain` -- Explain a keyword with rules, glossary, and example cards
- `rules_interaction` -- How two mechanics interact with rule citations
- `rules_scenario` -- Resolve a game scenario with relevant rules framework
- `combat_calculator` -- Step-by-step combat phases with keyword interactions
- Local Comprehensive Rules parser service (RulesService)

#### Deck Building Workflows (3 tools)
- `theme_search` -- Search for cards matching a mechanical or tribal theme via oracle text
- `build_around` -- Detect synergies from key cards and find cards that work with them
- `complete_deck` -- Gap analysis and card suggestions to fill out a partial decklist

#### Commander Depth Workflows (4 tools)
- `commander_comparison` -- Compare 2-5 commanders head-to-head across data, combos, popularity
- `tribal_staples` -- Best cards for a creature type within a color identity
- `precon_upgrade` -- Analyze a precon decklist and suggest swap pairs
- `color_identity_staples` -- Top-played cards across all commanders in a color identity

#### Limited Workflows (3 tools)
- `sealed_pool_build` -- Suggest best 40-card sealed deck builds from a card pool
- `draft_signal_read` -- Analyze draft picks to detect open color signals
- `draft_log_review` -- Review a completed draft with pick-by-pick GIH WR analysis and grade

#### Constructed Workflow
- `rotation_check` -- Check Standard rotation status and which cards are in rotating sets

#### Cross-Format Tools (3 tools)
- `deck_validate` -- Validate a decklist against format construction rules
- `suggest_mana_base` -- Suggest lands based on color pip distribution
- `price_comparison` -- Compare prices across multiple cards

#### Prompts (13 new, 17 total)
- `build_deck` -- Guide building a deck from scratch for any format
- `evaluate_collection` -- Evaluate a card collection for trade and deck-building value
- `format_intro` -- Introduction to a Magic format with key cards and strategies
- `card_alternatives` -- Find alternatives to a card for budget or format reasons
- `rules_question` -- Ask a rules question with Comprehensive Rules citations
- `build_around_deck` -- Build a deck around specific cards or a win condition
- `build_tribal_deck` -- Build a tribal deck for any format
- `build_theme_deck` -- Build a themed deck around a strategy or archetype
- `upgrade_precon` -- Upgrade a precon Commander deck with a budget
- `sealed_session` -- Guide a sealed deck building session
- `draft_review` -- Review a completed draft with analysis and grade
- `compare_commanders` -- Compare commanders to choose between them
- `rotation_plan` -- Plan for Standard rotation with replacements

#### Resources (12 new templates, 18 total)
- `mtg://set/{code}` -- Set metadata as JSON
- `mtg://format/{format}/legal-cards` -- Legal cards in a format
- `mtg://format/{format}/banned` -- Banned cards in a format
- `mtg://card/{name}/formats` -- Format legality for a card
- `mtg://card/{name}/similar` -- Similar cards by type, keywords, or mana cost
- `mtg://rules/{number}` -- Rule text by number
- `mtg://rules/glossary/{term}` -- Glossary definition for a term
- `mtg://rules/keywords` -- List of all keywords with rule references
- `mtg://rules/sections` -- List of all rule sections
- `mtg://theme/{theme}` -- Cards matching a theme
- `mtg://tribe/{tribe}/staples` -- Staple cards for a creature type
- `mtg://draft/{set_code}/signals` -- Draft color openness signals

#### Infrastructure
- Structured output: all tools return `ToolResult` with structured `data` dict alongside markdown
- `ResponseFormat` support (markdown/json) via shared formatters
- Utility modules: color identity parser, format rules, query parser, mana cost parser, decklist parser
- CodeMode transform behind feature flag (`MTG_MCP_ENABLE_CODE_MODE`)
- Live smoke tests in CI on pull requests
- Claude Code review integration
- Dependabot enabled

### Changed
- Replaced MTGJSON with Scryfall Oracle Cards bulk data (~30MB) for richer card info including prices, legalities, images, and EDHREC rank. The `mtgjson_` namespace is replaced by `bulk_`. The `MTG_MCP_ENABLE_MTGJSON` flag is replaced by `MTG_MCP_ENABLE_BULK_DATA`.
- `mtg://card-data/{name}` resource now backed by Scryfall bulk data instead of MTGJSON
- Card resolver utility uses Scryfall bulk data first (instead of MTGJSON) with Scryfall API fallback

[2.0.0]: https://github.com/j4th/mtg-mcp-server/compare/v1.2.3...v2.0.0

## [1.2.0] - 2026-03-24

### Added
- Smithery Python SDK integration for proper config schema discovery and session configuration
- `smithery` dependency for Smithery platform deployment support
- `[tool.smithery]` configuration in pyproject.toml pointing to server factory

### Changed
- `smithery.yaml` simplified to `runtime: "python"` (replaces old `startCommand`/`commandFunction` format)

[1.2.0]: https://github.com/j4th/mtg-mcp-server/compare/v1.1.1...v1.2.0

## [1.1.1] - 2026-03-24

### Fixed
- Smithery `startCommand` and `commandFunction` for proper server launch and configuration UX
- Server `website_url` metadata for Smithery homepage detection
- Prompt parameter descriptions (all 4 prompts now have `Field(description=...)` on every argument)

[1.1.1]: https://github.com/j4th/mtg-mcp-server/compare/v1.1.0...v1.1.1

## [1.1.0] - 2026-03-24

### Added
- smithery.yaml with configSchema for Smithery registry integration
- Server icon via MCP `icons` field for Smithery and client display
- Parameter descriptions on all 22 parameterized tools for MCP schema compliance

[1.1.0]: https://github.com/j4th/mtg-mcp-server/compare/v1.0.1...v1.1.0

## [1.0.0] - 2026-03-23

### Added

#### Backend Tools (14 tools across 5 data sources)

**Scryfall** (namespace: `scryfall`)
- `scryfall_search_cards` -- Search for cards using Scryfall's full query syntax
- `scryfall_card_details` -- Get full card data by exact or fuzzy name
- `scryfall_card_price` -- Get current USD, EUR, and foil prices
- `scryfall_card_rulings` -- Get official rulings and clarifications

**Commander Spellbook** (namespace: `spellbook`)
- `spellbook_find_combos` -- Search for combos by card name or color identity
- `spellbook_combo_details` -- Get step-by-step combo instructions by ID
- `spellbook_find_decklist_combos` -- Find combos present in a decklist
- `spellbook_estimate_bracket` -- Estimate Commander bracket for a decklist

**17Lands** (namespace: `draft`)
- `draft_card_ratings` -- Get draft win rates and pick data for a set
- `draft_archetype_stats` -- Get win rates by color pair/archetype

**EDHREC** (namespace: `edhrec`)
- `edhrec_commander_staples` -- Get most-played cards with synergy scores
- `edhrec_card_synergy` -- Get synergy data for a card with a commander

**MTGJSON** (namespace: `mtgjson`)
- `mtgjson_card_lookup` -- Rate-limit-free card lookup from bulk data
- `mtgjson_card_search` -- Rate-limit-free card search by name, type, or text

#### Workflow Tools (8 cross-backend composition tools)

- `commander_overview` -- Comprehensive commander profile from all sources
- `evaluate_upgrade` -- Assess whether a card is worth adding to a deck
- `draft_pack_pick` -- Rank cards in a draft pack using 17Lands data
- `suggest_cuts` -- Identify weakest cards to cut from a decklist
- `card_comparison` -- Compare 2-5 cards side-by-side for a commander
- `budget_upgrade` -- Suggest budget-friendly upgrades ranked by synergy/$
- `deck_analysis` -- Full decklist health check (curve, colors, combos, bracket, budget)
- `set_overview` -- Draft format overview with top commons/uncommons and trap rares

#### Prompts (4 guided analysis workflows)

- `evaluate_commander_swap` -- Guide for evaluating a card swap
- `deck_health_check` -- Guide for comprehensive deck assessment
- `draft_strategy` -- Guide for draft format preparation
- `find_upgrades` -- Guide for budget upgrade sessions

#### Resources (6 `mtg://` URI endpoints)

- `mtg://card/{name}` -- Card data as JSON
- `mtg://card/{name}/rulings` -- Card rulings as JSON
- `mtg://combo/{combo_id}` -- Combo details as JSON
- `mtg://draft/{set_code}/ratings` -- Draft card ratings as JSON
- `mtg://commander/{name}/staples` -- Commander staples as JSON
- `mtg://card-data/{name}` -- MTGJSON card data as JSON

#### Infrastructure

- TTL caching on all service methods (1-24 hour TTLs per method)
- Feature flags for optional backends (`MTG_MCP_ENABLE_EDHREC`, `MTG_MCP_ENABLE_17LANDS`, `MTG_MCP_ENABLE_MTGJSON`)
- Partial failure handling in all workflow tools
- Rate limiting with exponential backoff for all HTTP clients
- MTGJSON-first card resolution with Scryfall fallback
- Progress reporting for long-running workflow tools
- Tool tagging for categorization and filtering
- stdio and streamable HTTP transport support
- Error detail masking on all provider servers (`mask_error_details`)
- Response size limiting (500KB max) to protect LLM context windows
- structlog JSON logging to stderr
- Configuration via `MTG_MCP_`-prefixed environment variables

[1.0.0]: https://github.com/j4th/mtg-mcp-server/releases/tag/v1.0.0
