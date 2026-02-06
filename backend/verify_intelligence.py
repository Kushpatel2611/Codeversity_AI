from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_intelligence_schema():
    print("Testing Brand Intelligence Schema...")
    # Use a dummy URL (scraper will fail with typical error, but we want to catch if the mock intelligence works OR if the error handling works)
    # Actually, we need the scraper to SUCCEED to test the intelligence layer response structure.
    # Since we can't easily mock `requests` without dependencies like `pytest-mock` or refactoring, 
    # we will use a known live URL (example.com) OR simply test the `intelligence.py` function directly first,
    # then test the endpoint error handling.
    
    # 1. Unit Test Intelligence Module
    from intelligence import analyze_text_with_llm
    dummy_text = "Eco-friendly sustainable coffee shop with premium beans. We target students and professionals. Blue and Green vibe."
    result = analyze_text_with_llm(dummy_text)
    
    expected_keys = ["primary_color", "secondary_color", "tone", "audience", "products", "keywords"]
    for k in expected_keys:
        if k not in result:
            print(f"❌ Intelligence Module Failed: Missing key '{k}'")
            exit(1)
    
    if not isinstance(result["tone"], list) or len(result["tone"]) != 3:
         print(f"❌ Intelligence Module Failed: Tone must be list of 3 strings. Got {result['tone']}")
         exit(1)
         
    print("✅ Intelligence Module Unit Test Passed")

    # 2. Test Endpoint (Error Case)
    print("Testing Endpoint Error Handling...")
    response = client.post("/analyze-url", json={"url": "http://invalid-url"})
    if response.status_code == 400:
        data = response.json()
        if data["error_code"] == "URL_ANALYSIS_FAILED":
            print("✅ Endpoint Error Handling Passed")
        else:
            print(f"❌ Endpoint Error Handling Failed: {data}")
    else:
        print(f"❌ Endpoint Expected 400, got {response.status_code}")

if __name__ == "__main__":
    try:
        test_intelligence_schema()
    except Exception as e:
        print(f"❌ Verification crashed: {e}")
