# Module 2: Requirements - RAG over the Finance Handbook

## Goal

Build a Retrieval-Augmented Generation (RAG) system that answers Finance questions using the company handbook instead of Gemini's memory. The desk must find the most relevant rules, provide them to Gemini, and show only the rules that were actually found as sources—never made-up rule IDs like FIN-099.

## Functional Requirements

### FR1: Split handbook into searchable rules
The handbook must be split into 12 individual rules, each extracted as a passage with:
- `rule_id`: The rule identifier (e.g., "FIN-001")
- `title`: The rule title (e.g., "Meals")
- `text`: The rule's paragraph(s) from the end of its heading to the start of the next heading
- `full_content`: The complete text that gets embedded: `"{rule_id} {title}\n\n{text}"`

**How it works:** The function `split_into_rules()` uses the given pattern `RULE_ID_PATTERN` to find each heading like "### **FIN-001 Meals**". It extracts the ID from group 1 and title from group 2. The text runs from after the heading until the next heading (or end of file), with whitespace trimmed.

**Test:** `uv run pytest tests/test_module2.py::test_the_handbook_splits_into_its_12_rules` passes, confirming 12 rules with unique IDs. The test `test_each_rule_has_its_id_title_and_text` verifies FIN-001 has title "Meals", contains "2,500", and doesn't swallow FIN-003's text.

### FR2: Search by meaning, return scored passages
Given a question, the system finds the TOP_K (5) most relevant handbook passages using embeddings and cosine similarity. Each result includes the rule's metadata and a score from 0 to 1, where 1 means very similar and 0 means unrelated.

**How it works:** The function `search()` calls `embed_question()` to turn the question into a vector, then queries the Chroma collection (opened by `open_collection()`). Chroma returns cosine distances; we convert them to similarity scores using `score = max(0, min(1, 1 - distance))`. Results are sorted best-first.

**Test:** `uv run pytest tests/test_module2.py::test_the_closest_rule_comes_first` passes, showing FIN-003 first with a score above 0.99 for a fake embedder pointing at it. The test `test_passages_are_best_first_with_all_their_fields` confirms descending scores, all in [0, 1], and all required fields present.

### FR3: Show only real rule IDs as sources
The desk's citations list must contain only rule IDs that the search actually found, in the order Gemini first mentions them. If Gemini invents a rule ID (like FIN-099) that wasn't in the search results, it never appears as a source.

**How it works:** The function `found_rule_ids()` scans the reply for all rule IDs matching the pattern `[A-Z]+-\d{3}` (uppercase only). It keeps only IDs that appear in the `passages` list, preserving the order they first appear in the reply and removing duplicates.

**Test:** `uv run pytest tests/test_module2.py::test_only_rule_ids_the_search_found_are_kept` passes, showing that FIN-099 is filtered out even though the reply mentions it. The test `test_a_made_up_rule_is_never_shown_as_a_source` runs the full handler flow and confirms only FIN-001 (which was found) appears in citations, not FIN-099.

## Guardrails

### G1: No hallucinated sources
**What must never happen:** A made-up rule ID must never appear in the citations list shown to the user.

**How code enforces it:** The function `found_rule_ids()` uses a whitelist approach: it only returns IDs that exist in the `passages` parameter (the actual search results). The handler then filters `passages` by these IDs to build the citations. Even if Gemini mentions FIN-099, it won't be shown as a source if the search never found it.

**Test:** `uv run pytest tests/test_module2.py::test_a_made_up_rule_is_never_shown_as_a_source` mocks the search to return FIN-001 and FIN-011, and Gemini's reply to mention FIN-099. The test asserts only FIN-001 appears in `response["citations"]`.

### G2: No rule text leakage between rules
**What must never happen:** One rule's text must not include the next rule's content (e.g., FIN-001's text swallowing FIN-003's heading or paragraphs).

**How code enforces it:** When splitting, each rule's text ends at the position where the next heading starts (found by searching for the next match of `RULE_ID_PATTERN`), or at the end of the handbook if it's the last rule. The regex search ensures clean boundaries.

**Test:** `uv run pytest tests/test_module2.py::test_each_rule_has_its_id_title_and_text` checks that FIN-001's text contains "2,500" (its own content) but does not contain "FIN-003" (the next rule's ID).

### G3: Score accuracy
**What must never happen:** Similarity scores outside the range [0, 1], or scores that don't reflect actual cosine similarity.

**How code enforces it:** The score calculation uses `max(0, min(1, 1 - distance))` to clamp values into [0, 1]. This handles any floating-point edge cases where Chroma might return a distance slightly outside [0, 2].

**Test:** `uv run pytest tests/test_module2.py::test_passages_are_best_first_with_all_their_fields` asserts `all(0.0 <= s <= 1.0 for s in scores)` for every returned passage.

## Summary

This module adds RAG to FinnacleDesk: the handbook is embedded into Chroma, questions retrieve the closest rules, Gemini answers using those rules, and only real sources are shown. Three functions implement this: `split_into_rules()` prepares the data, `search()` retrieves it, and `found_rule_ids()` filters citations to prevent hallucinated sources.
