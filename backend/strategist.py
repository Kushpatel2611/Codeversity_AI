from models import BrandData, ContentCalendar, CalendarDay
import random
import hashlib

def generate_content_calendar(brand_data: BrandData) -> ContentCalendar:
    """
    Generates a 7-day content calendar based on Brand Data.
    Rules:
    - 7 days only
    - No repetition of angle on consecutive days
    - Angles: product_focus, lifestyle, testimonial, educational, behind_the_scenes, offer, brand_story
    """
    
    ALLOWED_ANGLES = [
        "product_focus",
        "lifestyle",
        "testimonial",
        "educational",
        "behind_the_scenes",
        "offer",
        "brand_story"
    ]
    
    # Deterministic Seeding based on Brand Name (so the same brand gets the same strategy initially)
    # This aligns with "System must respect deterministic generation rules"
    seed_input = f"{brand_data.brand_name}:{brand_data.primary_color}"
    seed_val = int(hashlib.sha256(seed_input.encode('utf-8')).hexdigest(), 16)
    rng = random.Random(seed_val)
    
    calendar = []
    
    # Engagement Strategy Heuristic:
    # A good mix usually starts with value/educational, moves to social proof, then offer, etc.
    # To keep it dynamic but "smart", we can shuffle the list but enforce the "no consecutive" rule.
    
    last_angle = None
    
    for day in range(1, 8):
        # Filter choices to avoid consecutive repetition
        choices = [a for a in ALLOWED_ANGLES if a != last_angle]
        
        # Pick one
        angle = rng.choice(choices)
        
        calendar.append(CalendarDay(day=day, angle=angle))
        last_angle = angle
        
    return ContentCalendar(calendar=calendar)
