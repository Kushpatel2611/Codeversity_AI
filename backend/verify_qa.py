from quality_assurance import validate_image_metadata
from models import ImageValidationResponse

def test_quality_assurance():
    print("Testing Visual Quality Assurance AI...")
    
    # 1. Valid Input
    valid_meta = {
        "positive_prompt": "Ultra-realistic photography of a sleek car",
        "negative_prompt": "bad quality, blurry, text",
        "resolution": "1024x1024"
    }
    res = validate_image_metadata(valid_meta)
    if res.approved:
        print("✅ Valid Metadata Approved")
    else:
        print(f"❌ Valid Metadata Rejected: {res.reason}")
        exit(1)

    # 2. Invalid Realism
    cartoon_meta = {
        "positive_prompt": "A cute cartoon drawing",
        "negative_prompt": "bad quality",
        "resolution": "1024x1024"
    }
    res = validate_image_metadata(cartoon_meta)
    if not res.approved and "realism" in res.reason.lower():
        print("✅ Non-Realistic Rejected")
    else:
        print(f"❌ Realism Check Failed: {res.approved} - {res.reason}")
        exit(1)

    # 3. Invalid Resolution
    lowres_meta = {
        "positive_prompt": "realistic photo",
        "negative_prompt": "bad quality",
        "resolution": "512x512"
    }
    res = validate_image_metadata(lowres_meta)
    if not res.approved and "resolution" in res.reason.lower():
        print("✅ Low Resolution Rejected")
    else:
        print(f"❌ Resolution Check Failed: {res.approved} - {res.reason}")
        exit(1)

    # 4. Missing Negative Prompt
    noneg_meta = {
        "positive_prompt": "realistic photo",
        "resolution": "1024x1024"
    }
    res = validate_image_metadata(noneg_meta)
    if not res.approved and "negative prompt" in res.reason.lower():
        print("✅ Missing Negative Prompt Rejected")
    else:
        print(f"❌ Negative Check Failed: {res.approved} - {res.reason}")
        exit(1)

if __name__ == "__main__":
    test_quality_assurance()
