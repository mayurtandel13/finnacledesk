# Requirements - Module 1: The Gemini Call

## Goal
Implement `call_gemini(message_text, system_instruction)` to reliably ask Google's Gemini model a question and return its answer with accurate token counts and timing. This function is the core AI integration for FinnacleDesk's employee service desk.

## Functional Requirements

### FR1: Make API call to Gemini
Call Google's Gemini API using `genai.Client(api_key=os.getenv("GEMINI_API_KEY"))` and `client.models.generate_content()` with:
- `model=MODEL_NAME` (gemini-3.5-flash-lite)
- `contents=message_text` (the user's question)
- `config=types.GenerateContentConfig(system_instruction=system_instruction)` (the desk's persona)

**Test:** `test_it_sends_the_question_and_the_instruction` verifies the model, contents, and config are passed correctly.

### FR2: Return accurate token counts
Extract token counts from the response's `usage_metadata` attribute:
- `input_tokens` from `prompt_token_count`
- `output_tokens` from `candidates_token_count`  
- `total_tokens` from `total_token_count`

Return these in a dict under the key `usage_metadata`. Never estimate or calculate tokens - always read Gemini's actual counts, because LangSmith's cost tracking depends on these exact numbers.

**Test:** `test_it_returns_the_real_token_counts` checks we return the usage_metadata dict with the three token fields matching the response.

### FR3: Return the answer text
Extract the text from the response and return it under the key `reply`. If the response has no text or the text attribute is empty, return an empty string `""`.

**Test:** `test_it_returns_the_answer` verifies we return the reply field with Gemini's text.

### FR4: Measure total duration
Record the total time from when `call_gemini()` starts until it returns, including all retry attempts and waits. Return this as a float under the key `duration` in seconds.

**Test:** `test_it_reports_how_long_the_call_took` checks that duration is a number >= 0.

### FR5: Retry on failure
If the API call raises any exception, catch it and retry. Make at most **3 attempts in all**, waiting **1 second** before the second attempt and **2 seconds** before the third attempt.

After 3 failures, raise `GeminiAPIError` with a short message describing that the call failed.

**Test:** `test_a_failure_is_retried` verifies a single failure is retried and succeeds on the second attempt. `test_it_gives_up_after_three_attempts` verifies we stop after exactly 3 attempts and raise GeminiAPIError.

## Guardrails

### G1: API key security
The API key must only be read from the environment variable `GEMINI_API_KEY` via `os.getenv()`. The key must never be:
- Printed to console or logs
- Written to any file
- Included in error messages
- Returned in any response

**Enforcement:** Use `os.getenv("GEMINI_API_KEY")` only. Never log or print the key variable. At finish, run the key-check command on staged files to verify no keys leaked into code.

### G2: Preserve tracing integration
The existing `@traceable` decorator above `call_gemini()` must remain unchanged. This decorator automatically sends each call to LangSmith for observability, reading token counts and cost from the `usage_metadata` dict we return.

**Enforcement:** Don't modify or remove the `@traceable` line. Don't add manual LangSmith calls.

### G3: Use exact library versions
The versions in `pyproject.toml` are locked for the classroom environment. Never change them.

**Enforcement:** Don't modify `pyproject.toml`. If a version seems wrong, check PyPI to confirm it exists before questioning it.

## Non-Functional Requirements

### NFR1: Simple, readable code
The implementation should be straightforward for a student learning AI integration. Use clear variable names, add brief comments explaining the retry logic, and avoid unnecessary abstractions.

### NFR2: Logging for debugging
Log retry attempts at INFO level to help debug API issues, without exposing the API key. Example: "Retry attempt 2 after error: 503 Service Unavailable"

## Success Criteria
1. All tests in `tests/test_module1.py` pass (except the skipped live test)
2. `uv run ask.py "What is FinnacleDesk?" --as E012` returns a reply with real token counts > 0
3. `uv run check.py` passes all 7 checks
4. No API keys appear in any committed files

## Out of Scope
- Conversation history (Module 3)
- Image handling (future module)
- Streaming responses
- Custom retry strategies beyond fixed 1s, 2s waits
- Caching or rate limiting
