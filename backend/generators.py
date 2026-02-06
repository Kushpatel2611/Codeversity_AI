from PIL import Image, ImageDraw, ImageFont
import io
import base64
import random

def generate_brand_image(brand_name: str, tagline: str = "", theme: str = "blue") -> str:
    """
    Generates a social media image (OpenGraph size 1200x630) for a brand.
    Returns the image as a base64 encoded string.
    """
    width, height = 1200, 630
    
    # Define theme colors (gradient-ish logic)
    themes = {
        "blue": ((10, 25, 47), (23, 162, 184)),   # Dark Blue to Cyan
        "purple": ((45, 0, 75), (189, 27, 219)),  # Dark Purple to Magenta
        "green": ((0, 40, 10), (40, 167, 69)),    # Dark Green to Lime
        "orange": ((60, 20, 0), (253, 126, 20)),  # Dark Orange to Orange
    }
    
    # Deterministic Seeding via Local Random Instance
    import hashlib
    seed_input = f"{brand_name}:{tagline}:{theme}"
    seed_val = int(hashlib.sha256(seed_input.encode('utf-8')).hexdigest(), 16)
    rng = random.Random(seed_val)
    
    # Pick a random theme if not specified or invalid, else map generic color to theme
    start_color, end_color = themes.get(theme, themes["blue"])

    # Create base image
    img = Image.new('RGB', (width, height), start_color)
    draw = ImageDraw.Draw(img)

    # Draw a gradient
    # Since Pillow doesn't have native gradient fill, we'll draw lines
    for y in range(height):
        r = int(start_color[0] + (end_color[0] - start_color[0]) * y / height)
        g = int(start_color[1] + (end_color[1] - start_color[1]) * y / height)
        b = int(start_color[2] + (end_color[2] - start_color[2]) * y / height)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    # Draw Abstract Shapes (Circles) for "Modern" look
    for _ in range(3):
        x = rng.randint(0, width)
        y = rng.randint(0, height)
        r = rng.randint(100, 400)
        shape_color = (255, 255, 255, 30) # Translucent white
        draw.ellipse((x-r, y-r, x+r, y+r), fill=shape_color)

    # Load Fonts (Use default if custom not found)
    # Trying to use a default sans-serif font available on most systems
    try:
        # Windows: output of `dir C:\Windows\Fonts\Arial.ttf`
        title_font = ImageFont.truetype("arial.ttf", 100)
        subtitle_font = ImageFont.truetype("arial.ttf", 50)
    except IOError:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()

    # Draw Text (Centered)
    # Brand Name
    text_bbox = draw.textbbox((0, 0), brand_name, font=title_font)
    text_w = text_bbox[2] - text_bbox[0]
    text_h = text_bbox[3] - text_bbox[1]
    draw.text(((width - text_w) / 2, (height - text_h) / 2 - 40), brand_name, font=title_font, fill=(255, 255, 255))

    # Tagline
    if tagline:
        tagline_bbox = draw.textbbox((0, 0), tagline, font=subtitle_font)
        tag_w = tagline_bbox[2] - tagline_bbox[0]
        tag_h = tagline_bbox[3] - tagline_bbox[1]
        draw.text(((width - tag_w) / 2, (height + text_h) / 2 + 20), tagline, font=subtitle_font, fill=(220, 220, 220))

    # Convert to Base64
    buffered = io.BytesIO()
    img.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    
    return img_str
