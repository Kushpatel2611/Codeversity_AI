from compliance_validator import validate_compliance, ComplianceRequest

def test_compliance_validator():
    print("Testing Social Media Compliance Validator...")
    
    # 1. Valid Request
    valid_req = ComplianceRequest(
        asset_url="http://example.com/image.png",
        caption="A short caption",
        platforms=["Instagram"]
    )
    res = validate_compliance(valid_req)
    if res.ready_to_post:
        print("✅ Valid Request Approved")
    else:
        print(f"❌ Valid Request Rejected: {res.issues}")
        exit(1)
        
    # 2. Invalid URL
    bad_url_req = ComplianceRequest(
        asset_url="broken-link",
        caption="Test",
        platforms=["Instagram"]
    )
    res = validate_compliance(bad_url_req)
    if not res.ready_to_post and "URL" in res.issues[0]:
        print("✅ Invalid URL Detected")
    else:
        print(f"❌ URL Check Failed: {res.issues}")
        exit(1)
        
    # 3. Caption Too Long (Twitter)
    long_caption = "a" * 300
    long_req = ComplianceRequest(
        asset_url="http://example.com",
        caption=long_caption,
        platforms=["Twitter"]
    )
    res = validate_compliance(long_req)
    if not res.ready_to_post and "too long" in res.issues[0]:
        print("✅ Caption Constraint Detected")
    else:
        print(f"❌ Caption Check Failed: {res.issues}")
        exit(1)
        
    # 4. Unknown Platform
    bad_plat_req = ComplianceRequest(
        asset_url="http://example.com",
        caption="Test",
        platforms=["UnknownPlat"]
    )
    res = validate_compliance(bad_plat_req)
    if not res.ready_to_post and "not supported" in res.issues[0]:
        print("✅ Unknown Platform Detected")
    else:
        print(f"❌ Platform Check Failed: {res.issues}")
        exit(1)

if __name__ == "__main__":
    test_compliance_validator()
