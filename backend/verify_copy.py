from copywriter import generate_copy
from models import BrandData
import emoji

def test_copywriter():
    print("Testing Social Media Copywriter...")
    
    mock_brand = BrandData(
        brand_name="EcoWare",
        primary_color="Green",
        secondary_color="White",
        tone=["Sustainable", "Friendly"],
        audience="Eco-conscious",
        products=["Bamboo Cup"],
        keywords=["eco", "sustainable"]
    )
    
    product = "Bamboo Travel Cup"
    
    res = generate_copy(mock_brand, product)
    
    print(f"Caption: {res.caption}")
    print(f"Hashtags: {res.hashtags}")
    print(f"CTA: {res.cta}")
    
    # 1. Emoji Count Check (Max 2)
    emoji_count = emoji.emoji_count(res.caption)
    if emoji_count > 2:
        print(f"❌ Failed: Too many emojis ({emoji_count})")
        exit(1)
    print(f"✅ Emoji Count OK ({emoji_count})")
    
    # 2. Hashtag Check (List)
    if not isinstance(res.hashtags, list) or len(res.hashtags) == 0:
        print("❌ Failed: Hashtags invalid")
        exit(1)
    print("✅ Hashtags OK")
    
    # 3. CTA Check
    if not res.cta:
        print("❌ Failed: CTA missing")
        exit(1)
    print("✅ CTA OK")

if __name__ == "__main__":
    test_copywriter()
