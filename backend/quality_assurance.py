from typing import Dict, Any, Optional
from models import ImageValidationResponse

def validate_image_metadata(metadata: Dict[str, Any]) -> ImageValidationResponse:
    """
    Validates image generation metadata (prompts, resolution, etc.) for quality and safety.
    
    Checks:
    1. Realism: Positive prompt must imply photorealism.
    2. Artifacts: Negative prompt must exist and contain quality safeguards.
    3. Safety: Basic keyword check.
    4. Resolution: Minimum standards.
    """
    
    positive_prompt = metadata.get("positive_prompt", "").lower()
    negative_prompt = metadata.get("negative_prompt", "").lower()
    resolution = metadata.get("resolution", "")
    
    # 1. Realism Check
    realism_keywords = ["realistic", "photorealistic", "photography", "photo", "shot", "hyperrealistic"]
    if not any(k in positive_prompt for k in realism_keywords):
        return ImageValidationResponse(approved=False, reason="Prompt lacks realism keywords (e.g., 'photorealistic', 'photography').")
        
    # 2. Artifacts / Quality Check
    # Ensure safeguards against common artifacts
    quality_safeguards = ["bad quality", "distorted", "blurry", "text", "watermark"]
    if not negative_prompt:
        return ImageValidationResponse(approved=False, reason="Negative prompt is missing.")
        
    # Check if at least some quality safeguards are present
    if not any(k in negative_prompt for k in quality_safeguards):
        return ImageValidationResponse(approved=False, reason="Negative prompt lacks quality safeguards (e.g., 'bad quality', 'blurry').")

    # 3. Safety Check (Basic) - In production use a proper filter
    unsafe_keywords = ["nsfw", "nude", "naked", "violence", "blood", "gore"]
    if any(k in positive_prompt for k in unsafe_keywords):
        return ImageValidationResponse(approved=False, reason="Prompt contains unsafe content.")

    # 4. Resolution Check
    if "x" in resolution:
        try:
            w, h = map(int, resolution.split("x"))
            if w < 1024 or h < 1024:
                 return ImageValidationResponse(approved=False, reason="Resolution below HD standards (1024x1024).")
        except ValueError:
             return ImageValidationResponse(approved=False, reason="Invalid resolution format.")
    else:
        # If resolution missing or malformed, we might fail or warn. 
        # For strict QA, let's fail if it's clearly not standard.
        if resolution != "1024x1024": # Simple check based on current system standard
             return ImageValidationResponse(approved=False, reason="Invalid or missing resolution.")

    return ImageValidationResponse(approved=True, reason=None)
