# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] — 2025-07-18

### Added
- First public release tracking the arXiv preprint.
- OpenRouter backend (`backend: openrouter`) with automatic fallback token
  accounting when upstream providers omit `usage`.
- `list_backends()` helper and richer README (backend matrix, layout tree,
  OpenRouter how-to, citation block).
- Paper-style system prompts (`dala.prompts`) covering the generalist,
  math, knowledge, code, and verifier roles used in the paper's ablations.
- `scripts/reproduce.py` — one-shot evaluator that runs a small held-out
  slice and prints an accuracy / token-cost / cost-efficiency summary.
- CI workflow (`.github/workflows/ci.yml`) running pytest on Python
  3.9 / 3.10 / 3.11 plus the smoke experiment.
- `CONTRIBUTING.md` and this changelog.

### Changed
- README rewritten with a fuller layout tree, backend matrix, configuration
  schema and metrics section.
- `BidderAgent` now pulls its system prompt from `dala.prompts.SYSTEM_PROMPTS`
  when no explicit prompt is passed, matching the paper's prompt pack.

### Fixed
- `parse_numeric_answer` no longer fails when the answer is followed by a
  trailing period (e.g. `"the answer is 42."`).
- `MockBackend` now stores its seed on construction so repeated
  `generate()` calls are deterministic across instances.
- Typo in the OpenRouter example config (`openai/gpt-4o-minii` →
  `openai/gpt-4o-mini`).
- Two README typos around "implementation".

## [0.0.1] — 2025-02-10

- Initial project scaffold.
