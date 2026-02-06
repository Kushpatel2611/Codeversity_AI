import requests
from bs4 import BeautifulSoup
from models import BrandData

def analyze_url(url: str) -> BrandData:
    """
    Scrapes the given URL to extract brand identity information.
    """
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract Title
        title = soup.title.string if soup.title else "Unknown Brand"
        brand_name = title.split('|')[0].strip() if '|' in title else title.strip()
        
        # Extract Description
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        description = meta_desc['content'] if meta_desc else ""
        
        # Extract Headings to find key offerings/summary
        h1_tags = [h1.get_text(strip=True) for h1 in soup.find_all('h1')]
        h2_tags = [h2.get_text(strip=True) for h2 in soup.find_all('h2')]
        
        # specialized logic to summarize (simple heuristic for MVP)
        summary = description if description else (h1_tags[0] if h1_tags else "No summary available")
        
        # Naive extraction of "key offerings" from H2s (often used for features)
        # In a real scenario, this would be passed to an LLM
        key_offerings = h2_tags[:5] # Take first 5 H2s as potential offerings
        
        return BrandData(
            brand_name=brand_name,
            summary=summary,
            key_offerings=key_offerings
        )
        
    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return BrandData(
            brand_name="Error",
            summary=f"Failed to analyze URL: {str(e)}",
            key_offerings=[]
        )
