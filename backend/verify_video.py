from video_controller import generate_video_config

def test_video_controller():
    print("Testing Video Generation Controller...")
    
    # 1. Default Request
    res = generate_video_config()
    print(f"Style: {res.video_style}, Duration: {res.duration}, FPS: {res.fps}")
    
    if res.video_style != "cinematic_slow_motion":
        print("❌ Failed: Incorrect style")
        exit(1)
        
    if res.fps != 24:
        print("❌ Failed: Incorrect FPS")
        exit(1)
        
    print("✅ Default Config OK")
    
    # 2. Duration Check
    res_long = generate_video_config(duration_seconds=15) # Should clamp
    if res_long.duration > 10:
        print(f"❌ Failed: Duration too long ({res_long.duration})")
        exit(1)
    
    print("✅ Duration Clamping OK")

if __name__ == "__main__":
    test_video_controller()
