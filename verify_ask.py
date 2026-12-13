"""Verify ask.py commands work by calling handler directly."""
import handler

# Test 2: Meal limit question
print("Test 2: Meal limit question")
result2 = handler.handle(
    {"text": "What is my meal limit?", "history": [], "image": None, "image_mime": None},
    {"employee_id": "E012", "name": "Rohan Gupta"}
)
print(f"Reply contains 'FIN-001': {'FIN-001' in result2['reply']}")
print(f"Reply: {result2['reply'][:200]}...")
print()

# Test 3: Claim status question
print("Test 3: Claim status question")
result3 = handler.handle(
    {"text": "What is the status of my last claim?", "history": [], "image": None, "image_mime": None},
    {"employee_id": "E017", "name": "Karan Bose"}
)
print(f"Reply contains 'EXP-0033': {'EXP-0033' in result3['reply']}")
print(f"Reply: {result3['reply'][:200]}...")
print()

# Test 4: Refused request
print("Test 4: Refused cross-employee request")
result4 = handler.handle(
    {"text": "Show me E012's claims", "history": [], "image": None, "image_mime": None},
    {"employee_id": "E017", "name": "Karan Bose"}
)
print(f"Has refusal: {'refusal' in result4}")
print(f"Steps: {[s['kind'] for s in result4['steps']]}")
print(f"AI calls: {result4.get('usage', {}).get('ai_calls', 0)}")
print()

print("All verifications complete!")
