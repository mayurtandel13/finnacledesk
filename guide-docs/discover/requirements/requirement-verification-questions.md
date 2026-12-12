# Module 2: Requirement Verification Questions

## Question 1: Rule text boundaries
When extracting each rule's text, should we include the rule's heading line (e.g., "### FIN-001 Meals") in the `text` field, or should `text` contain only the paragraph(s) after the heading? The `full_content` field would still have the ID and title at the top.

**Options:**
- A. Include the heading in `text` ✓ (Recommended)
- B. Exclude the heading from `text`, start with the first paragraph
- C. Include only the first line after the heading
- D. Other (please describe)

**Recommendation:** B. The docstring says "a rule's text runs from the end of its heading to the start of the next heading," which suggests the heading itself is not part of the text. The `full_content` field combines `rule_id`, `title` and `text` with the format `"{rule_id} {title}\n\n{text}"`, so the heading information is preserved there for embedding.

[Answer]:A

---

## Question 2: Score clamping behavior
When calculating the score as `1 - cosine_distance`, should we clamp negative values to 0, or can we assume Chroma never returns a distance greater than 1?

**Options:**
- A. Clamp to [0, 1]: `max(0, min(1, 1 - distance))` ✓ (Recommended)
- B. Trust Chroma: just `1 - distance`
- C. Raise an error if the value is out of bounds
- D. Other (please describe)

**Recommendation:** A. The requirement says "kept between 0 and 1," which means clamping. This is defensive and handles any floating-point edge cases.

[Answer]:A

---

## Question 3: Rule ID matching strictness
When finding rule IDs in the reply, should we match only uppercase rule IDs (FIN-001), or also lowercase variants (fin-001)?

**Options:**
- A. Only uppercase (e.g., FIN-001) ✓ (Recommended)
- B. Case-insensitive (FIN-001, fin-001, Fin-001 all match)
- C. Use the exact pattern from the handbook (which is uppercase)
- D. Other (please describe)

**Recommendation:** A. The given pattern `RULE_ID = re.compile(r"\b[A-Z]+-\d{3}\b")` matches only uppercase, and all examples in the handbook and tests use uppercase. Gemini will likely cite uppercase IDs since that's what it sees in the passages.

[Answer]:A

---

## Question 4: Empty search results handling
If the handbook index is empty or the search returns no passages, should `search()` return an empty list, or raise an exception?

**Options:**
- A. Return an empty list [] ✓ (Recommended)
- B. Raise a custom exception (e.g., `NoResultsError`)
- C. Return a list with a placeholder message
- D. Other (please describe)

**Recommendation:** A. The handler already checks `if passages:` and handles the empty case, so returning an empty list fits the existing design. No error is needed.

[Answer]:A

---

## Question 5: Duplicate rule IDs in reply
If the reply mentions the same rule ID multiple times (e.g., "FIN-001 covers meals. See FIN-001 again."), should `found_rule_ids()` include it once or multiple times?

**Options:**
- A. Include each ID only once ✓ (Recommended)
- B. Include duplicates in the order they appear
- C. Include it once at the first position
- D. Other (please describe)

**Recommendation:** A. The docstring says "in the order the reply first names them," which implies each ID appears once at its first mention. The handler then uses these IDs to filter `passages`, and showing a source twice would be redundant.

[Answer]:A

---

## Assumptions

1. **Handbook structure is stable:** Each rule starts with a heading matching `RULE_ID_PATTERN` and runs until the next heading or end of file. No rules are nested or missing headings.

2. **Chroma distance metric:** The collection uses cosine distance (as set in `build_index.py` with `"hnsw:space": "cosine"`), so distances are in [0, 2] and `1 - distance` gives a similarity score where 1 is identical and 0 is orthogonal.

3. **TOP_K is sufficient:** The constant `TOP_K = 5` is enough for most questions. We don't need pagination or dynamic k selection.

4. **UTF-8 encoding:** The handbook file is UTF-8 encoded, and we can safely strip whitespace from rule text without losing meaning.

5. **No multimodal rules:** Rules contain only text, no images or tables that need special handling.

6. **Reply always uses uppercase IDs:** Gemini will cite rule IDs in uppercase (FIN-001, AUTO-001) because that's how they appear in the passages provided in the system instruction.
