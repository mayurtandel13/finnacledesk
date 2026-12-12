# Requirements Verification Questions - Module 1

## Question 1: Error handling scope
When a Gemini API call fails (network issue, overload, or other error), which exceptions should trigger a retry?

**Options:**
- A. Only specific exceptions like `503` or rate limit errors
- B. All exceptions during the generate_content call (recommended)
- C. Only timeout exceptions
- D. Other (please describe)

**Recommendation:** B - Catch all exceptions during the API call and retry. This is simpler and more robust since any failure (network, rate limit, server error) should be retried. After 3 failures, we raise GeminiAPIError regardless of the original exception type.

**Reasoning:** The goal is reliability. Any error that stops us getting an answer should trigger a retry attempt. Distinguishing between error types adds complexity without clear benefit for this use case.

[Answer]:A

---

## Question 2: Empty or missing response text
If Gemini returns a response object but the `text` attribute is empty or missing, what should we return?

**Options:**
- A. Return an empty string "" for the reply field (recommended)
- B. Raise GeminiAPIError
- C. Retry the call
- D. Other (please describe)

**Recommendation:** A - Return an empty string. The docstring says `reply: the answer's text ("" if there is none)`, so an empty reply is valid and should be passed through to the caller.

**Reasoning:** The handler can deal with empty replies. Making it an error case would complicate the code and might reject valid responses where Gemini has no content to return.

[Answer]: A

---

## Question 3: Duration measurement
Should the duration include retry waits, or only the actual API call times?

**Options:**
- A. Include everything: all attempts and all waits between them (recommended)
- B. Only the final successful call's time
- C. Sum of all call times, excluding waits
- D. Other (please describe)

**Recommendation:** A - Measure from start to finish, including all retries and waits. This gives the caller (and LangSmith) the true end-to-end latency the user experienced.

**Reasoning:** The docstring says "the seconds the call took, including any retries." This is the most useful metric for understanding actual response time.

[Answer]:A

---

## Question 4: Retry wait times
The rules say "wait_exponential(multiplier=1, min=1, max=4)". Should we use exactly these parameters?

**Options:**
- A. Yes, use exactly these parameters (recommended)
- B. Adjust to different values for better retry behavior
- C. Use fixed waits instead
- D. Other (please describe)

**Recommendation:** A - Use the exact parameters given in the rules. This gives us waits of approximately 1s, 2s, 4s between attempts.

**Reasoning:** The module prompt specifies these values as an example. Following them exactly keeps the implementation simple and predictable.

[Answer]:A

---

## Assumptions

1. **API key validation:** We assume the API key in `.env` is valid. If it's missing or invalid, the genai.Client will raise an exception, which will be caught and retried, then converted to GeminiAPIError after 3 attempts.

2. **Response structure:** We assume Gemini's response object has a `usage_metadata` attribute with `prompt_token_count`, `candidates_token_count`, and `total_token_count` as integers.

3. **LangSmith integration:** We assume the `@traceable` decorator will automatically read the `usage_metadata` dict from our return value. We don't need to call LangSmith directly.

4. **Thread safety:** We assume each call to `call_gemini()` is independent. We don't need to handle concurrent calls or shared state.

5. **Logging:** We'll log retry attempts at INFO level to help with debugging, using the existing logger already configured in the file.
