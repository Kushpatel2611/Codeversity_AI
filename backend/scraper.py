import requests
from bs4 import BeautifulSoup
from models import BrandData

def analyze_url(url: str):
    """
    Scrapes the given URL to extract raw text and brand name.
    Returns: (brand_name, raw_text)
    """
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Extract Title for Brand Name
    title = soup.title.string if soup.title else "Unknown Brand"
    brand_name = title.split('|')[0].strip() if '|' in title else title.strip()
    
    # Extract Raw Visible Text for AI Analysis
    # Remove script and style elements
    for script in soup(["script", "style"]):
        script.decompose()
        
    text = soup.get_text(separator=' ', strip=True)
    
    return brand_name, text
