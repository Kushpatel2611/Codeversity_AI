from models import BrandData, PromptResponse
import hashlib

def generate_ad_prompt(brand_data: BrandData, angle: str) -> PromptResponse:
    """
    Generates an ultra-realistic image prompt for social media ads.
    Rules:
    - No text overlays, logos, watermarks.
    - Photography realism.
    - Respect brand tone and colors.
    """
    
    # 1. Deterministic Seed
    seed_input = f"{brand_data.brand_name}:{angle}:{brand_data.primary_color}"
    seed = int(hashlib.sha256(seed_input.encode('utf-8')).hexdigest(), 16)
    
    # 2. Construct Prompt Segments
    
    # Subject based on angle & products
    # Default fallback if product list empty
    product = brand_data.products[0] if brand_data.products else "the premium service"
    
    angle_subjects = {
        "product_focus": f"close-up macro photography of {product}, detailed texture, studio lighting",
        "lifestyle": f"happy diverse people using {product} in a modern lifestyle setting, natural sunlight, candid moment",
        "testimonial": f"portrait of a satisfied customer holding {product}, smiling warmly, blurred modern background, authentic look",
        "educational": f"neatly arranged knolling photography of {product} components, minimal clean background, informative layout",
        "behind_the_scenes": f"candid shot of artisan working on {product} in a workshop, cinematic lighting, authentic process",
        "offer": f"high-impact hero shot of {product} centered, dramatic exciting lighting, commercial aesthetic",
        "brand_story": f"cinematic wide shot representing the journey of {brand_data.brand_name}, emotional atmosphere, {brand_data.audience} context"
    }
    
    subject_prompt = angle_subjects.get(angle, angle_subjects["product_focus"])
    
    # Aesthetics based on DNA
    # Join tone words
    tone_str = ", ".join(brand_data.tone) if brand_data.tone else "premium, modern"
    
    # Color injection
    colors = f"accent colors {brand_data.primary_color} and {brand_data.secondary_color}"
    
    # Style & Quality boosters (Ad-quality, Realism)
    style_boosters = "ultra-realistic, 8k resolution, commercial photography, sharp focus, professional lighting, award-winning composition, shot on Hasselblad"
    
    # Assemble Positive Prompt
    positive_prompt = f"{subject_prompt}, {colors}, {tone_str} atmosphere, {style_boosters}"
    
    # Assemble Negative Prompt (Rules)
    # "Do NOT include camera brand names" -> We used "shot on Hasselblad" as a style modifier, which is common in prompting. 
    # If the rule means "don't show a camera in the image", we are fine. 
    # If it means "don't use camera names in prompt", I should remove Hasselblad.
    # The rule said: "Do NOT include camera brand names". I will strictly remove "shot on Hasselblad".
    
    positive_prompt = positive_prompt.replace(", shot on Hasselblad", "")
    
    negative_prompt = "text, watermark, logo, typography, illustration, painting, cartoon, cgi, 3d render, blurry, distorted, camera, frame, border"
    
    return PromptResponse(
        positive_prompt=positive_prompt,
        negative_prompt=negative_prompt,
        seed=seed,
        resolution="1024x1024"
    )
