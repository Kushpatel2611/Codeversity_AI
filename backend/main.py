from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from models import UrlRequest, BrandData, ErrorResponse
from scraper import analyze_url
from generators import generate_brand_image

app = FastAPI(title="AutoBrand AI Backend", responses={400: {"model": ErrorResponse}, 500: {"model": ErrorResponse}})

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

from intelligence import analyze_text_with_llm, normalize_brand_data

@app.post("/analyze-url", response_model=BrandData)
def analyze_url_endpoint(request: UrlRequest):
    try:
        # 1. Scrape Raw Data
        brand_name, raw_text = analyze_url(request.url)
        
        # 2. Run Intelligence Engine
        ai_data = analyze_text_with_llm(raw_text)
        
        # 3. Normalize Data (Brand DNA Normalization)
        normalized_data = normalize_brand_data(ai_data)
        
        # 4. Construct strictly typed response
        return BrandData(
            brand_name=brand_name,
            **normalized_data
        )
    except Exception as e:
        return JSONResponse(
            status_code=400,
            content=ErrorResponse(
                error_code="URL_ANALYSIS_FAILED",
                message="Failed to analyze the provided URL.",
                details={"error": str(e)}
            ).dict()
        )

from strategist import generate_content_calendar, ContentCalendar

@app.post("/generate-strategy", response_model=ContentCalendar)
def generate_strategy_endpoint(request: BrandData):
    try:
        calendar = generate_content_calendar(request)
        return calendar
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content=ErrorResponse(
                error_code="STRATEGY_GENERATION_FAILED",
                message="Failed to generate content strategy.",
                details={"error": str(e)}
            ).dict()
        )

from prompt_engineer import generate_ad_prompt
from models import PromptResponse, PromptRequest

@app.post("/generate-ad-prompt", response_model=PromptResponse)
def generate_ad_prompt_endpoint(request: PromptRequest):
    try:
        response = generate_ad_prompt(request.brand_data, request.angle)
        return response
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content=ErrorResponse(
                error_code="PROMPT_GENERATION_FAILED",
                message="Failed to generate ad prompt.",
                details={"error": str(e)}
            ).dict()
        )

from workflow_mutator import mutate_workflow
from models import WorkflowMutationRequest

@app.post("/mutate-workflow")
def mutate_workflow_endpoint(request: WorkflowMutationRequest):
    try:
        mutated_json = mutate_workflow(request.workflow_json, request.prompt_data)
        return mutated_json
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content=ErrorResponse(
                error_code="WORKFLOW_MUTATION_FAILED",
                message="Failed to mutate workflow.",
                details={"error": str(e)}
            ).dict()
        )

from quality_assurance import validate_image_metadata
from models import ImageValidationResponse, ImageValidationRequest

@app.post("/validate-image")
def validate_image_endpoint(request: ImageValidationRequest):
    try:
        response = validate_image_metadata(request.metadata)
        return response
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content=ErrorResponse(
                error_code="QA_VALIDATION_FAILED",
                message="Failed to validate image metadata.",
                details={"error": str(e)}
            ).dict()
        )

from copywriter import generate_copy
from models import CopyResponse, CopyRequest

@app.post("/generate-copy", response_model=CopyResponse)
def generate_copy_endpoint(request: CopyRequest):
    try:
        response = generate_copy(request.brand_data, request.product_name)
        return response
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content=ErrorResponse(
                error_code="COPY_GENERATION_FAILED",
                message="Failed to generate social media copy.",
                details={"error": str(e)}
            ).dict()
        )

from video_controller import generate_video_config
from models import VideoConfigResponse, VideoConfigRequest

@app.post("/generate-video-config", response_model=VideoConfigResponse)
def generate_video_config_endpoint(request: VideoConfigRequest):
    try:
        response = generate_video_config(request.duration_seconds, request.platform)
        return response
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content=ErrorResponse(
                error_code="VIDEO_CONFIG_FAILED",
                message="Failed to generate video configuration.",
                details={"error": str(e)}
            ).dict()
        )

from compliance_validator import validate_compliance
from models import ComplianceResponse, ComplianceRequest

@app.post("/validate-compliance", response_model=ComplianceResponse)
def validate_compliance_endpoint(request: ComplianceRequest):
    try:
        response = validate_compliance(request)
        return response
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content=ErrorResponse(
                error_code="COMPLIANCE_VALIDATION_FAILED",
                message="Failed to validate compliance.",
                details={"error": str(e)}
            ).dict()
        )

from recovery import recover_system
from models import RecoveryResponse, RecoveryRequest

@app.post("/recover", response_model=RecoveryResponse)
def recover_endpoint(request: RecoveryRequest):
    try:
        response = recover_system(request)
        return response
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content=ErrorResponse(
                error_code="RECOVERY_FAILED",
                message="Recovery agent crashed.",
                details={"error": str(e)}
            ).dict()
        )

from orchestrator import generate_campaign
from models import CampaignResponse, CampaignRequest

@app.post("/generate-campaign", response_model=CampaignResponse)
def generate_campaign_endpoint(request: CampaignRequest):
    try:
        response = generate_campaign(request.url)
        return response
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content=ErrorResponse(
                error_code="CAMPAIGN_GENERATION_FAILED",
                message="Failed to generate campaign.",
                details={"error": str(e)}
            ).dict()
        )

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
        return JSONResponse(
            status_code=500,
            content=ErrorResponse(
                error_code="IMAGE_GENERATION_FAILED",
                message="Internal server error during image generation.",
                details={"error": str(e)}
            ).dict()
        )
    try:
        image_base64 = generate_brand_image(request.brand_name, request.tagline, request.theme)
        return {"image": image_base64}
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content=ErrorResponse(
                error_code="IMAGE_GENERATION_FAILED",
                message="Internal server error during image generation.",
                details={"error": str(e)}
            ).dict()
        )
