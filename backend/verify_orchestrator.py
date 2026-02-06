from orchestrator import generate_campaign
from unittest.mock import patch

def test_orchestrator():
    print("Testing Master Orchestration AI...")
    
    # Mock URL 
    url = "https://mock-brand.com" 
    
    # Mock Scraper Return Data
    mock_brand_name = "MockBrand"
    mock_raw_text = "Welcome to MockBrand. We provide innovative tech solutions for business professionals. Our top products are CloudScale, DataFlow, and SecureNet. Contact us for premium service."
    
    with patch('orchestrator.analyze_url') as mock_scraper:
        mock_scraper.return_value = (mock_brand_name, mock_raw_text)
        
        try:
            campaign = generate_campaign(url)
            
            print("\n✅ Campaign Generated Successfully")
            print(f"Brand: {campaign.brand_data.brand_name}")
            print(f"Days Generated: {len(campaign.calendar)}")
            
            # Verify structure of Day 1
            day1 = campaign.calendar[0]
            print("\n--- Day 1 Asset Check ---")
            print(f"Angle: {day1.angle}")
            print(f"Prompt Seed: {day1.image_prompt.seed}")
            print(f"Video FPS: {day1.video_config.fps}")
            # print caption safely
            caption = day1.copy.caption
            print(f"Caption: {caption[:50]}..." if len(caption) > 50 else f"Caption: {caption}")
            
            if len(campaign.calendar) != 7:
                print("❌ Error: Calendar should be 7 days.")
                exit(1)
                
        except Exception as e:
            print(f"❌ Orchestration Failed: {e}")
            import traceback
            traceback.print_exc()
            exit(1)

if __name__ == "__main__":
    test_orchestrator()
