"""Quick test of the get_my_expense_claims tool."""
import sys
from mcp_runtime import call_tool, run_with_mcp

LOG_FILE = "test_log.txt"

def log(msg):
    print(msg)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(msg + "\n")

def test_tool():
    # Clear log
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.write("")
    
    log("Testing get_my_expense_claims tool...")
    
    # Test 1: Tool exists
    try:
        async def tool_names(session):
            tools = await session.list_tools()
            return [t.name for t in tools.tools]
        
        names = run_with_mcp(tool_names)
        if "get_my_expense_claims" in names:
            log("✓ Tool exists")
        else:
            log(f"✗ Tool not found. Available tools: {names}")
            return False
    except Exception as e:
        log(f"✗ Error listing tools: {e}")
        return False
    
    # Test 2: E017 sees only their claim
    try:
        claims = run_with_mcp(lambda s: call_tool(s, "get_my_expense_claims", {}, "E017"))
        claim_ids = [c["claim_id"] for c in claims]
        if claim_ids == ["EXP-0033"]:
            log(f"✓ E017 sees only EXP-0033: {claim_ids}")
        else:
            log(f"✗ E017 should see ['EXP-0033'], got: {claim_ids}")
            return False
    except Exception as e:
        log(f"✗ Error calling tool for E017: {e}")
        return False
    
    # Test 3: E012 sees their claims newest first
    try:
        claims = run_with_mcp(lambda s: call_tool(s, "get_my_expense_claims", {}, "E012"))
        claim_ids = [c["claim_id"] for c in claims]
        if claim_ids == ["EXP-0031", "EXP-0027"]:
            log(f"✓ E012 sees claims newest first: {claim_ids}")
        else:
            log(f"✗ E012 should see ['EXP-0031', 'EXP-0027'], got: {claim_ids}")
            return False
    except Exception as e:
        log(f"✗ Error calling tool for E012: {e}")
        return False
    
    # Test 4: Check fields
    try:
        claim = claims[0]
        required = ["claim_id", "employee_id", "expense_date", "vendor", 
                   "category", "amount", "status", "submitted_on"]
        missing = [f for f in required if f not in claim]
        if not missing:
            log(f"✓ All required fields present")
            log(f"  Sample claim: {claim}")
        else:
            log(f"✗ Missing fields: {missing}")
            return False
    except Exception as e:
        log(f"✗ Error checking fields: {e}")
        return False
    
    # Test 5: Unknown employee
    try:
        claims = run_with_mcp(lambda s: call_tool(s, "get_my_expense_claims", {}, "E999"))
        if claims == []:
            log(f"✓ Unknown employee gets empty list")
        else:
            log(f"✗ E999 should get [], got: {claims}")
            return False
    except Exception as e:
        log(f"✗ Error testing unknown employee: {e}")
        return False
    
    log("\n✓ All tests passed!")
    return True

if __name__ == "__main__":
    success = test_tool()
    sys.exit(0 if success else 1)
