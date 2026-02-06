from pydantic import BaseModel
from typing import List, Optional

class UrlRequest(BaseModel):
    url: str

class BrandData(BaseModel):
    brand_name: str
    summary: str
    key_offerings: List[str]
