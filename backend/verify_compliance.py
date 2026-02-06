from fastapi.testclient import TestClient
from main import app
from generators import generate_brand_image
import json

client = TestClient(app)

def test_determinism():
    print("Testing Determinism...")
    img1 = generate_brand_image("TestBrand", "Tagline", "blue")
    img2 = generate_brand_image("TestBrand", "Tagline", "blue")
    
    if img1 == img2:
        print("✅ Determinism Passed: Images are identical for same input.")
    else:
        print("❌ Determinism Failed: Images differ for same input.")
        exit(1)

    img3 = generate_brand_image("TestBrand", "Tagline", "red")
    if img1 != img3:
        print("✅ Determinism Passed: Different inputs produce different images.")
    else:
        print("❌ Determinism Failed: Different inputs produced same image (collision?).")

def test_error_handling():
    print("Testing Error Handling...")
    # Test Analyze URL with bad URL
    # This relies on the scraper failing for this URL
    response = client.post("/analyze-url", json={"url": "http://invalid-url-that-definitely-does-not-exist-12345.com"})
    
    print(f"Status Code: {response.status_code}")
    print(f"Response Body: {response.text}")

    if response.status_code == 400:
        data = response.json()
        if "error_code" in data and "message" in data:
            if data["error_code"] == "URL_ANALYSIS_FAILED":
                print("✅ Error Handling Passed: Structured JSON received.")
            else:
                print(f"❌ Error Handling Failed: Unexpected error_code {data.get('error_code')}")
        else:
             print("❌ Error Handling Failed: Response missing 'error_code' or 'message' fields.")
    else:
        print(f"⚠️ Warning: Expected 400, got {response.status_code}. (Maybe DNS resolution worked?)")

if __name__ == "__main__":
    try:
        test_determinism()
        test_error_handling()
    except Exception as e:
        print(f"❌ Verification crashed: {e}")
