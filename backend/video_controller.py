from models import VideoConfigResponse

def generate_video_config(duration_seconds: int = 3, platform: str = "Instagram Reel") -> VideoConfigResponse:
    """
    Generates configuration for video generation.
    Rules:
    - Apply subtle cinematic motion.
    - Preserve realism (avoid distortion).
    - Output strictly valid JSON.
    """
    
    # Enforce standard cinematic style for consistency and quality
    style = "cinematic_slow_motion"
    
    # Standard FPS for cinematic look
    fps = 24
    
    # Validation / Clamping logic
    # Ensure duration is reasonable for social media clips (e.g. 2-5 seconds usually)
    safe_duration = max(2, min(duration_seconds, 10))
    
    return VideoConfigResponse(
        video_style=style,
        duration=safe_duration,
        fps=fps
    )
