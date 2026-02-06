from models import BrandData, CopyResponse
import random

def generate_copy(brand_data: BrandData, product_name: str) -> CopyResponse:
    """
    Generates social media copy (caption, hashtags, CTA) for a brand product.
    Rules:
    - Max 2 emojis.
    - No clickbait/exaggerated claims.
    - Friendly but professional tone.
    - Soft CTA.
    """
    
    # 1. Caption Generation
    tone = "friendly"
    if brand_data.tone:
        tone = brand_data.tone[0].lower()
        
    intro_templates = [
        f"Introducing {product_name}.",
        f"Meet {product_name}.",
        f"Discover {product_name}.",
        f"Detailed look at {product_name}."
    ]
    
    body_templates = [
        f"Designed for the {tone} lifestyle. simple and effective.",
        f"A perfect addition to your daily routine. Crafted with care.",
        f"Quality you can trust. Experience the difference today.",
        f"Bringing {tone} vibes to your day. Reliable and stylish."
    ]
    
    outro_templates = [
        "Let us know what you think.",
        "Simple as that.",
        "Quality first.",
        "Ready when you are."
    ]
    
    # Deterministic Selection (using brand name + product as seed proxy)
    # We'll just use random.choice here but seeded by main logic calling this if needed.
    # For now, let's use a simple deterministic hash for variety based on input
    seed_val = sum(ord(c) for c in (brand_data.brand_name + product_name))
    rng = random.Random(seed_val)
    
    caption_text = f"{rng.choice(intro_templates)} {rng.choice(body_templates)} {rng.choice(outro_templates)}"
    
    # Emoji Injection (Max 2)
    emojis = ["✨", "🌿", "💡", "👋", "✅"]
    selected_emojis = rng.sample(emojis, 2)
    caption = f"{caption_text} {selected_emojis[0]} {selected_emojis[1]}"
    
    # 2. Hashtags
    # Brand hashtags
    tags = [f"#{brand_data.brand_name.replace(' ', '')}"]
    
    # Keyword hashtags
    if brand_data.keywords:
        tags.extend([f"#{k.replace(' ', '')}" for k in brand_data.keywords[:3]])
        
    # Generic product tag
    tags.append(f"#{product_name.replace(' ', '')}")
    
    # 3. Soft CTA
    cta_options = [
        "Link in bio to learn more.",
        "Check it out on our site.",
        "Visit our profile for details.",
        "See more at the link in bio."
    ]
    cta = rng.choice(cta_options)
    
    return CopyResponse(
        caption=caption,
        hashtags=tags,
        cta=cta
    )
