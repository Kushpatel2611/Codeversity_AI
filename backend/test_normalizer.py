from intelligence import normalize_brand_data

def test_normalization():
    print("Testing Brand DNA Normalizer...")
    
    # Test Case 1: Deduplication and Case Normalization
    input_data = {
        "primary_color": "#000",
        "secondary_color": "#fff",
        "tone": ["friendly", "FRIENDLY", "professional"],
        "keywords": ["SEO", "seo", "Marketing", "marketing ", "duplicate"],
        "products": [" product 1 ", "product 2"]
    }
    
    expected_tone = ["Friendly", "Friendly", "Professional"] 
    # Note: My implementation title-cases all of them. It doesn't strictly say deduplicate tone, but "Normalize tone words for consistency".
    # User rule: "Ensure keywords are non-duplicative".
    
    output = normalize_brand_data(input_data)
    
    # Check Tone
    print(f"Tone Input: {input_data['tone']}")
    print(f"Tone Output: {output['tone']}")
    if output["tone"] == expected_tone:
        print("✅ Tone Normalization Passed (Title Case)")
    else:
        print("❌ Tone Normalization Failed")

    # Check Keywords
    # Expecting "SEO", "Marketing", "duplicate" (case-insensitive dedupe, keeping first)
    print(f"Keywords Input: {input_data['keywords']}")
    print(f"Keywords Output: {output['keywords']}")
    
    if len(output["keywords"]) == 3:
        pass
    else:
        print(f"❌ Keyword Deduplication Failed. Expected 3, got {len(output['keywords'])}")

    if "seo" in [k.lower() for k in output["keywords"]] and "marketing" in [k.lower() for k in output["keywords"]]:
        print("✅ Keyword Content Verified")
    else:
        print("❌ Keyword Content Verification Failed")

if __name__ == "__main__":
    test_normalization()
