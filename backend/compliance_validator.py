from models import ComplianceRequest, ComplianceResponse

def validate_compliance(request: ComplianceRequest) -> ComplianceResponse:
    """
    Validates if an asset and caption are compliant with platform rules.
    Checks:
    - Asset URL validity (basic check).
    - Caption length constraints per platform.
    """
    
    issues = []
    
    # 1. Asset Validation
    if not request.asset_url or not request.asset_url.startswith("http"):
        issues.append("Invalid asset URL format.")
        
    # 2. Platform Limits
    PLATFORM_LIMITS = {
        "Instagram": 2200,
        "Twitter": 280,
        "X": 280,
        "LinkedIn": 3000,
        "Facebook": 63206
    }
    
    for platform in request.platforms:
        # Check support
        limit = PLATFORM_LIMITS.get(platform)
        if limit is None:
            issues.append(f"Platform '{platform}' is not supported or recognized.")
            continue
            
        # Check Length
        if len(request.caption) > limit:
            issues.append(f"Caption too long for {platform}. Limit: {limit}, Actual: {len(request.caption)}")
            
    # Result
    ready = len(issues) == 0
    
    return ComplianceResponse(
        ready_to_post=ready,
        issues=issues
    )
