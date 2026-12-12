# Code Generation Plan - Module 1

## Implementation Steps

### Step 1: Set up the retry decorator
- [x] Import `retry` from tenacity at the top (already imported)
- [x] Create an inner function `_attempt_call()` that will be decorated with `@retry`
- [x] Configure the retry decorator with:
  - `stop=stop_after_attempt(3)` - maximum 3 attempts total
  - `wait=wait_exponential(multiplier=1, min=1, max=2)` - wait 1s before 2nd attempt, 2s before 3rd
  - `reraise=True` - let the final exception propagate so we can catch it

### Step 2: Implement the API call logic inside `_attempt_call()`
- [x] Create the Gemini client: `client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`
- [x] Build the config: `config = types.GenerateContentConfig(system_instruction=system_instruction)`
- [x] Call the API: `response = client.models.generate_content(model=MODEL_NAME, contents=message_text, config=config)`
- [x] Return the response object

### Step 3: Add logging for retry attempts
- [x] Use tenacity's `before_sleep` callback to log retry attempts
- [x] Log at INFO level with the attempt number and error message (without exposing the API key)
- [x] Example: `logger.info(f"Retry attempt {attempt} after error: {exception_type}")`

### Step 4: Measure duration and handle the call
- [x] Record start time: `start_time = time.time()`
- [x] Wrap the call in try/except to catch all exceptions after retries exhausted
- [x] Call `_attempt_call()` - this will retry automatically
- [x] On success, extract the response and proceed to step 5
- [x] On failure (exception after 3 attempts), calculate duration and raise `GeminiAPIError` with a short message

### Step 5: Extract and return the results
- [x] Extract reply text: `reply = getattr(response, 'text', '')` (use getattr to handle missing text safely)
- [x] Extract token counts from `response.usage_metadata`:
  - `input_tokens = response.usage_metadata.prompt_token_count`
  - `output_tokens = response.usage_metadata.candidates_token_count`
  - `total_tokens = response.usage_metadata.total_token_count`
- [x] Calculate duration: `duration = time.time() - start_time`
- [x] Build and return the result dict:
  ```python
  {
      "reply": reply,
      "usage_metadata": {
          "input_tokens": input_tokens,
          "output_tokens": output_tokens,
          "total_tokens": total_tokens
      },
      "duration": duration
  }
  ```

### Step 6: Verify implementation
- [x] Check that the `@traceable` decorator line is unchanged
- [x] Check that no API key is printed or logged
- [x] Check that the function signature matches the docstring
- [x] Run `uv run pytest tests/test_module1.py` and verify all tests pass

## Key Design Decisions

**Why use an inner function with @retry:** Tenacity's `@retry` decorator needs to wrap the actual call that might fail. We create `_attempt_call()` as the retriable operation, then call it from the main function which handles timing and error conversion.

**Why wait_exponential with max=2:** This gives us waits of 1s (2^0 * 1) and 2s (2^1 * 1, capped at 2), matching your specification of "1 second and then 2 seconds."

**Why getattr for text extraction:** If Gemini returns a response without text, `response.text` might not exist or be None. Using `getattr(response, 'text', '')` safely returns an empty string, matching FR3.

**Why catch all exceptions:** Any error (network, auth, rate limit, server error) should trigger a retry. We don't need to distinguish between error types - we just want to try again.
