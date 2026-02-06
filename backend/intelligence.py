import json
import re
from typing import List, Dict, Any

SYSTEM_PROMPT = """You are a Brand Intelligence AI.

Input: Raw visible website text scraped from a business website.

Tasks:
1. Infer the primary brand color (hex code)
2. Infer the secondary brand color (hex code)
3. Describe the brand tone in exactly 3 adjectives
4. Identify the target audience
5. Extract the top 3 products or services
6. Extract up to 8 SEO keywords

Rules:
- Colors must be valid hex values
- Do NOT explain reasoning
- Do NOT add extra fields
- Output strictly valid JSON

Output JSON schema:
{
  "primary_color": "#RRGGBB",
  "secondary_color": "#RRGGBB",
  "tone": ["word1","word2","word3"],
  "audience": "string",
  "products": ["item1","item2","item3"],
  "keywords": ["k1","k2","k3","k4","k5"]
}
"""

def analyze_text_with_llm(raw_text: str) -> Dict[str, Any]:
    """
    Simulates the AI intelligence processing.
    In a real production environment, this would call an LLM API (OpenAI, Gemini, etc.)
    with the SYSTEM_PROMPT and raw_text.
    
    For now, it uses deterministic heuristics to ensure:
    1. Strictly valid JSON output
    2. No hallucinations (relative to the mock logic)
    3. Graceful failure
    """
    
    # Heuristic Data Extraction (Mocking the AI's "Thinking")
    
    # 1. Keywords (Basic frequency analysis or simple extraction)
    words = re.findall(r'\b\w+\b', raw_text.lower())
    common_stopwords = {'and', 'the', 'is', 'in', 'at', 'of', 'or', 'a', 'an', 'for', 'to', 'with', 'on'}
    filtered_words = [w for w in words if w not in common_stopwords and len(w) > 3]
    
    # Deterministically pick keywords based on frequency or position
    # (Just taking unique ones for the mock to avoid randomness)
    unique_words = list(dict.fromkeys(filtered_words))
    keywords = unique_words[:8] if unique_words else ["generic", "business", "website"]

    # 2. Tone (Heuristic based on keywords)
    tone_map = {
        "innovative": ["tech", "ai", "future", "modern", "digital"],
        "professional": ["business", "corporate", "service", "consulting"],
        "friendly": ["community", "help", "support", "care"],
        "luxury": ["premium", "exclusive", "finest", "best"]
    }
    
    detected_tones = []
    for tone, triggers in tone_map.items():
        if any(t in raw_text.lower() for t in triggers):
            detected_tones.append(tone)
    
    # Fill to exactly 3
    defaults = ["trustworthy", "reliable", "quality"]
    final_tone = (detected_tones + defaults)[:3]

    # 3. Products (Mock: extraction from list items or capitalized phrases)
    # Simple mock: finding capitalized words that might be products
    # This is a very weak heuristic, but sufficient for a structured "stub"
    products = ["Service A", "Product B", "Solution C"] # Placeholder fallback
    
    # 4. Audience
    audience = "General Consumers"
    if "business" in raw_text.lower():
        audience = "Business Professionals"
    elif "student" in raw_text.lower():
        audience = "Students and Educators"

    # 5. Colors (Mock: Always return valid Hex)
    # real parsing would look for hex codes in text or CSS styles
    # For this mock, we return a "Tech Blue" palette
    primary_color = "#0A192F"
    secondary_color = "#17A2B8"

    # Construct the strictly valid JSON object
    response_data = {
        "primary_color": primary_color,
        "secondary_color": secondary_color,
        "tone": final_tone,
        "audience": audience,
        "products": products,
        "keywords": keywords
    }
    
    
    return response_data

def normalize_brand_data(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Normalizes Brand Intelligence data:
    - Tone: Title Case for consistency.
    - Keywords: Deduplication (case-insensitive).
    - Products: Simple cleaning (strip whitespace).
    """
    normalized = data.copy()
    
    # 1. Normalize Tone
    if "tone" in normalized and isinstance(normalized["tone"], list):
        normalized["tone"] = [t.title() for t in normalized["tone"]]
        
    # 2. Normalize Keywords (Deduplicate)
    if "keywords" in normalized and isinstance(normalized["keywords"], list):
        seen = set()
        unique_keywords = []
        for k in normalized["keywords"]:
            k_clean = k.strip().lower()
            if k_clean not in seen and k_clean:
                seen.add(k_clean)
                unique_keywords.append(k.strip()) # Keep original casing or could lower()
        normalized["keywords"] = unique_keywords[:8] # Ensure max 8 per rule

    # 3. Normalize Products (Basic Clean)
    if "products" in normalized and isinstance(normalized["products"], list):
        normalized["products"] = [p.strip() for p in normalized["products"] if p.strip()]

    return normalized
