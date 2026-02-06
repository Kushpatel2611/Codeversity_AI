from models import CampaignRequest, CampaignResponse, CampaignDay, BrandData
from scraper import analyze_url
from intelligence import analyze_text_with_llm, normalize_brand_data
from strategist import generate_content_calendar
from prompt_engineer import generate_ad_prompt
from video_controller import generate_video_config
from copywriter import generate_copy

def generate_campaign(url: str) -> CampaignResponse:
    """
    Orchestrates the entire AI Marketing Factory pipeline.
    1. Scrape URL
    2. Analyze & Normalize Brand DNA
    3. Generate 7-Day Strategy
    4. Generate Assets for each day (Prompt, Video Config, Copy)
    """
    
    # 1. Brand Intelligence
    print(f"Orchestrator: Analyzing {url}...")
    brand_name_scraped, raw_text = analyze_url(url)
    raw_data = analyze_text_with_llm(raw_text)
    normalized_data_dict = normalize_brand_data(raw_data)
    brand_data = BrandData(brand_name=brand_name_scraped, **normalized_data_dict)
    
    # 2. Strategy
    print("Orchestrator: Generating Strategy...")
    calendar = generate_content_calendar(brand_data)
    
    # 3. Asset Generation
    campaign_days = []
    
    for day_item in calendar.calendar:
        print(f"Orchestrator: Generating assets for Day {day_item.day} ({day_item.angle})...")
        
        # A. Image Prompt
        prompt_res = generate_ad_prompt(brand_data, day_item.angle)
        
        # B. Video Config
        # We can vary duration slightly based on angle if we wanted, but sticking to safe defaults
        video_res = generate_video_config(duration_seconds=3, platform="Instagram Reel")
        
        # C. Copy
        # We need a product name. BrandData has a list of products.
        # Strategist might not have assigned a specific product to the day, so we pick one deterministically
        # or use the angle if it implies a product.
        # For this implementation, we rotate through products based on day index.
        product_idx = (day_item.day - 1) % len(brand_data.products)
        product_focus = brand_data.products[product_idx]
        
        copy_res = generate_copy(brand_data, product_focus)
        
        campaign_day = CampaignDay(
            day=day_item.day,
            angle=day_item.angle,
            image_prompt=prompt_res,
            video_config=video_res,
            copy=copy_res
        )
        campaign_days.append(campaign_day)
        
    return CampaignResponse(
        brand_data=brand_data,
        calendar=campaign_days
    )
