from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from models import UrlRequest, BrandData
from scraper import analyze_url
from generators import generate_brand_image

app = FastAPI(title="AutoBrand AI Backend")

# CORS Configuration
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "AutoBrand AI Backend is running"}

@app.post("/analyze-url", response_model=BrandData)
def analyze_url_endpoint(request: UrlRequest):
    data = analyze_url(request.url)
    if data.brand_name == "Error":
        raise HTTPException(status_code=400, detail=data.summary)
    return data

class ImageRequest(BaseModel):
    brand_name: str
    tagline: str = ""
    theme: str = "blue"

@app.post("/generate-image")
def generate_image_endpoint(request: ImageRequest):
    try:
        image_base64 = generate_brand_image(request.brand_name, request.tagline, request.theme)
        return {"image": image_base64}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
