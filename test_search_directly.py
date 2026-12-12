"""Test the search function directly without Gemini API calls."""
import sys
sys.path.insert(0, r"c:\Users\Mayur Tandel\FinnacleDesk")

from dotenv import load_dotenv
load_dotenv()

import handbook_search

# Test 1: Search for meal limit
print("=" * 60)
print("Test 1: What is my meal limit?")
print("=" * 60)
try:
    passages = handbook_search.search("What is my meal limit?")
    print(f"Found {len(passages)} passages:")
    for i, p in enumerate(passages, 1):
        print(f"\n{i}. {p['rule_id']} - {p['title']}")
        print(f"   Score: {p['score']:.3f}")
        print(f"   Text preview: {p['text'][:100]}...")
    
    # Check if FIN-001 is in top results
    top_ids = [p['rule_id'] for p in passages[:3]]
    if "FIN-001" in top_ids:
        print("\n✓ FIN-001 found in top 3 results!")
    else:
        print(f"\n✗ FIN-001 NOT in top 3. Found: {top_ids}")
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()

# Test 2: found_rule_ids filtering
print("\n" + "=" * 60)
print("Test 2: found_rule_ids() filtering")
print("=" * 60)
fake_passages = [
    {"rule_id": "FIN-001", "title": "Meals"},
    {"rule_id": "FIN-003", "title": "Deadline"}
]
reply_with_fake = "Per FIN-099 and FIN-001, meals are covered. See also FIN-001 again."
result = handbook_search.found_rule_ids(reply_with_fake, fake_passages)
print(f"Reply: {reply_with_fake}")
print(f"Found in search: FIN-001, FIN-003")
print(f"Filtered IDs: {result}")
if result == ["FIN-001"]:
    print("✓ Correctly filtered out FIN-099 and deduplicated FIN-001!")
else:
    print(f"✗ Expected ['FIN-001'], got {result}")

print("\n" + "=" * 60)
print("Search tests complete!")
print("=" * 60)
