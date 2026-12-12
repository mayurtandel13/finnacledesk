# Execution Plan - Module 1

## Files to Change

### 1. `gemini_client.py` (modify)
Fill in the body of `call_gemini(message_text, system_instruction)` function. The function signature, imports, `MODEL_NAME`, `GeminiAPIError` class, and `@traceable` decorator are already in place and must not be changed.

**Changes:**
- Implement the API call to Gemini using `genai.Client` and `generate_content`
- Add retry logic: catch all exceptions, make 3 attempts total with 1s and 2s waits
- Extract token counts from `usage_metadata` (prompt_token_count, candidates_token_count, total_token_count)
- Extract reply text (or empty string if none)
- Measure total duration from start to finish
- Return dict with `reply`, `usage_metadata`, and `duration` keys
- Add logging for retry attempts (INFO level)
- Raise `GeminiAPIError` after 3 failed attempts

## Tests to Run

### Unit tests (fake Gemini)
```bash
uv run pytest tests/test_module1.py
```
Expected: All 6 tests pass (the 7th marked `live` is skipped). These tests use a fake Gemini client so no API key is needed.

### CLI test (real Gemini)
```bash
uv run ask.py "What is FinnacleDesk?" --as E012
```
Expected: JSON response with a reply, steps showing "Asked Gemini", and usage showing real token counts (input_tokens, output_tokens, total_tokens all > 0).

### Full system check
```bash
uv run check.py
```
Expected: All 7 checks pass, including Environment Settings, Chat Page, Endpoints, Gemini API, LangSmith Tracing, and Handler Function.

## What We Will NOT Do

- **NOT** modify `handler.py`, `main.py`, `ask.py`, `check.py`, or any files in `ui/` - these are given and already work
- **NOT** change `tests/test_module1.py` - this is locked; any extra tests go in a new file
- **NOT** modify the `@traceable` decorator or add manual LangSmith calls
- **NOT** change `pyproject.toml` or library versions
- **NOT** add conversation history support (that's Module 3)
- **NOT** add image handling (future module)
- **NOT** implement streaming, caching, or custom rate limiting
- **NOT** add configuration for retry behavior - use fixed 1s, 2s waits as specified

## Work Estimate

This is **one small unit of work**: implementing one function body (~30-40 lines of code) with straightforward retry logic, then running three test commands to verify it works.
