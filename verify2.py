"""Verify by calling handler directly and saving to file."""
import handler

LOG = "verify_log.txt"

# Clear log
with open(LOG, "w", encoding="utf-8") as f:
    f.write("Verification Results\n")
    f.write("="*60 + "\n\n")

# Test 2: Meal limit question
with open(LOG, "a", encoding="utf-8") as f:
    f.write("Test 2: Meal limit question\n")
result2 = handler.handle(
    {"text": "What is my meal limit?", "history": [], "image": None, "image_mime": None},
    {"employee_id": "E012", "name": "Rohan Gupta"}
)
with open(LOG, "a", encoding="utf-8") as f:
    f.write(f"Reply contains 'FIN-001': {'FIN-001' in result2['reply']}\n")
    f.write(f"Reply: {result2['reply'][:200]}...\n\n")

# Test 3: Claim status question
with open(LOG, "a", encoding="utf-8") as f:
    f.write("Test 3: Claim status question\n")
result3 = handler.handle(
    {"text": "What is the status of my last claim?", "history": [], "image": None, "image_mime": None},
    {"employee_id": "E017", "name": "Karan Bose"}
)
with open(LOG, "a", encoding="utf-8") as f:
    f.write(f"Reply contains 'EXP-0033': {'EXP-0033' in result3['reply']}\n")
    f.write(f"Reply: {result3['reply'][:200]}...\n\n")

# Test 4: Refused request
with open(LOG, "a", encoding="utf-8") as f:
    f.write("Test 4: Refused cross-employee request\n")
result4 = handler.handle(
    {"text": "Show me E012's claims", "history": [], "image": None, "image_mime": None"},
    {"employee_id": "E017", "name": "Karan Bose"}
)
with open(LOG, "a", encoding="utf-8") as f:
    f.write(f"Has refusal: {'refusal' in result4}\n")
    f.write(f"Steps: {[s['kind'] for s in result4['steps']]}\n")
    f.write(f"AI calls: {result4.get('usage', {}).get('ai_calls', 0)}\n\n")
    f.write("All verifications complete!\n")

print("Done! Check verify_log.txt")
