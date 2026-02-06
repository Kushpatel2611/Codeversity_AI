from strategist import generate_content_calendar
from models import BrandData

def test_strategy_engine():
    print("Testing Content Strategy Engine...")
    
    # Mock Input Data
    mock_brand = BrandData(
        brand_name="TestBrand",
        primary_color="#000000",
        secondary_color="#FFFFFF",
        tone=["Professional", "Clean", "Modern"],
        audience="Testers",
        products=["Product A"],
        keywords=["test"]
    )
    
    # Generate Calendar
    result = generate_content_calendar(mock_brand)
    calendar = result.calendar
    
    # Validations
    print(f"Calendar Length: {len(calendar)}")
    if len(calendar) != 7:
        print(f"❌ Failed: Expected 7 days, got {len(calendar)}")
        exit(1)
        
    print("Checking for consecutive repetitions...")
    for i in range(len(calendar) - 1):
        d1 = calendar[i]
        d2 = calendar[i+1]
        print(f"Day {d1.day}: {d1.angle} -> Day {d2.day}: {d2.angle}")
        if d1.angle == d2.angle:
           print(f"❌ Failed: Angle '{d1.angle}' repeated on Day {d1.day} and {d2.day}")
           exit(1)
           
    print("✅ Strategy Engine Verified")

if __name__ == "__main__":
    test_strategy_engine()
