from prompt_engineer import generate_ad_prompt
from models import BrandData

def test_prompt_engine():
    print("Testing Diffusion Prompt Engineer...")
    
    mock_brand = BrandData(
        brand_name="GlowCosmetics",
        primary_color="#FF0000",
        secondary_color="#FFFFFF",
        tone=["Luxurious", "Bold", "Sexy"],
        audience="Generic",
        products=["Lipstick"],
        keywords=["beauty"]
    )
    
    angle = "lifestyle"
    
    result = generate_ad_prompt(mock_brand, angle)
    
    # Validate Output
    print(f"Positive: {result.positive_prompt}")
    print(f"Negative: {result.negative_prompt}")
    print(f"Resolution: {result.resolution}")
    print(f"Seed: {result.seed}")
    
    # 1. Rules Check
    forbidden = ["text", "logo", "watermark"]
    for f in forbidden:
        if f not in result.negative_prompt:
            print(f"❌ Failed: Negative prompt missing '{f}'")
            exit(1)
            
    # 2. Camera Brand Check
    if "Hasselblad" in result.positive_prompt or "Canon" in result.positive_prompt:
        print("❌ Failed: Found camera brand in positive prompt")
        exit(1)
        
    print("✅ Prompt Engineer Verified")

if __name__ == "__main__":
    test_prompt_engine()
