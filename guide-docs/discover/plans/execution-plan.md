# Module 2: Execution Plan

## Overview

This module fills three functions to enable RAG (Retrieval-Augmented Generation) over the Finance handbook. The work touches only the functions marked "yours to fill" in the given files, leaving all other code unchanged.

## Files to Change

### 1. `build_index.py` - Function: `split_into_rules(text)`

**Current state:** Raises `NotImplementedError`

**What will change:**
- Use `RULE_ID_PATTERN.finditer()` to find all headings matching `### **FIN-001 Title**`
- Extract `rule_id` from match group 1 and `title` from match group 2
- For each rule, extract text from the end of its heading to the start of the next heading (or end of file)
- Strip whitespace from the text
- Build `full_content` as `f"{rule_id} {title}\n\n{text}"`
- Return a list of dicts with keys: `rule_id`, `title`, `text`, `full_content`

**Why:** The handbook needs to be split into individual searchable passages before embedding. Each passage represents one rule with its metadata.

---

### 2. `handbook_search.py` - Function: `search(question)`

**Current state:** Raises `NotImplementedError`

**What will change:**
- Call `embed_question(question)` to get the question vector
- Call `open_collection()` to get the Chroma collection
- Query the collection with the question vector, requesting `n_results=TOP_K`
- Extract metadata and distances from the query result
- Convert each distance to a score: `max(0, min(1, 1 - distance))`
- Build a list of passage dicts with keys: `rule_id`, `title`, `text`, `source`, `score`
- Return the list (already sorted best-first by Chroma)

**Why:** This implements semantic search over the handbook, finding the most relevant rules for a question using vector similarity.

---

### 3. `handbook_search.py` - Function: `found_rule_ids(reply, passages)`

**Current state:** Raises `NotImplementedError`

**What will change:**
- Create a set of rule IDs from `passages` for fast lookup
- Use `RULE_ID.findall(reply)` to extract all rule IDs mentioned in the reply
- Filter to keep only IDs that are in the passages set
- Remove duplicates while preserving first-mention order
- Return the filtered list

**Why:** This prevents hallucinated rule IDs from appearing as sources. Only rules that the search actually found are shown to the user.

---

## Tests to Write

No new test files are needed. The locked test file `tests/test_module2.py` already covers all three functions:

- `test_the_handbook_splits_into_its_12_rules` - Verifies 12 rules extracted
- `test_each_rule_has_its_id_title_and_text` - Checks rule boundaries and content
- `test_the_closest_rule_comes_first` - Confirms search ranking
- `test_passages_are_best_first_with_all_their_fields` - Validates search results structure
- `test_only_rule_ids_the_search_found_are_kept` - Tests citation filtering
- `test_a_made_up_rule_is_never_shown_as_a_source` - Integration test for hallucination prevention

The tests use a fake embedder and throwaway index, so no API key is needed during testing.

---

## What Will NOT Change

**Given code that stays as-is:**
- `build_index.py`: `download_handbook()`, `clean_markdown()`, `embed_passages()`, `build_index()`, `main()`
- `handbook_search.py`: `open_collection()`, `embed_question()`, constants `TOP_K`, `RULE_ID`, `COLLECTION_NAME`
- `handler.py`: All code (it already uses `search()` and `found_rule_ids()`)
- `main.py`: FastAPI routes
- `ui/`: Frontend code
- `tests/test_module2.py`: Locked test file

**Dependencies:**
- `chromadb==1.5.9` stays pinned (as specified in requirements)
- No new dependencies added

**Configuration:**
- `.env` file is never touched
- Chroma collection settings remain: `{"hnsw:space": "cosine"}`

---

## Execution Order

1. Implement `split_into_rules()` in `build_index.py`
2. Implement `search()` in `handbook_search.py`
3. Implement `found_rule_ids()` in `handbook_search.py`
4. Run `uv run pytest tests/test_module2.py` to verify all functions
5. Run `uv run build_index.py` to build the real index (requires API key)
6. Run `uv run check.py` for linting/style checks
7. Test through CLI: `uv run ask.py` with example questions

---

## Success Criteria

The module is complete when:

1. ✅ All tests in `tests/test_module2.py` pass (live test skipped)
2. ✅ `build_index.py` outputs "Rules indexed: 12"
3. ✅ `ask.py "What is my meal limit?" --as E012` cites FIN-001 only
4. ✅ `ask.py "What does rule FIN-099 say?" --as E012` shows no citation for FIN-099
5. ✅ `uv run check.py` passes all checks

---

## Scope Boundaries

**In scope:**
- Three functions implementing RAG search and citation filtering
- Using existing Gemini embeddings and Chroma vector store

**Out of scope:**
- Changing the embedding model or parameters
- Adding pagination or dynamic TOP_K selection
- Building a new test harness (tests are given)
- UI changes (handler already supports citations)
- Conversation history (handled in later modules)
- MCP server integration (Module 3)
