from pydantic import BaseModel
from typing import List, Optional

class UrlRequest(BaseModel):
    url: str # Keeping str to avoid Pydantic HttpUrl dependency issues, but can upgrade later

class BrandData(BaseModel):
    brand_name: str # Retained for system utility, though not in strict AI output
    primary_color: str
    secondary_color: str
    tone: List[str]
    audience: str
    products: List[str]
    keywords: List[str]

class ErrorResponse(BaseModel):
    error_code: str
    message: str
    details: Optional[dict] = None

class CalendarDay(BaseModel):
    day: int
    angle: str

class ContentCalendar(BaseModel):
    calendar: List[CalendarDay]

class PromptRequest(BaseModel):
    brand_data: BrandData
    angle: str

class PromptResponse(BaseModel):
    positive_prompt: str
    negative_prompt: str
    seed: int
    resolution: str

from typing import Dict, Any
class WorkflowMutationRequest(BaseModel):
    workflow_json: Dict[str, Any]
    prompt_data: PromptResponse

class ImageValidationRequest(BaseModel):
    metadata: Dict[str, Any]

class ImageValidationResponse(BaseModel):
    approved: bool
    reason: Optional[str] = None

class CopyRequest(BaseModel):
    brand_data: BrandData
    product_name: str

class CopyResponse(BaseModel):
    caption: str
    hashtags: List[str]
    cta: str

class VideoConfigRequest(BaseModel):
    image_url: Optional[str] = None
    duration_seconds: int = 3
    platform: str = "Instagram Reel"

class VideoConfigResponse(BaseModel):
    video_style: str
    duration: int
    fps: int

class ComplianceRequest(BaseModel):
    asset_url: str
    caption: str
    platforms: List[str]

class ComplianceResponse(BaseModel):
    ready_to_post: bool
    issues: List[str]

class RecoveryRequest(BaseModel):
    error_message: str
    pipeline_stage: str
    retry_count: int = 0

class RecoveryResponse(BaseModel):
    action: str = "abort"
    instruction: str

class CampaignRequest(BaseModel):
    url: str

class CampaignDay(BaseModel):
    day: int
    angle: str
    image_prompt: PromptResponse
    video_config: VideoConfigResponse
    copy: CopyResponse

class CampaignResponse(BaseModel):
    brand_data: BrandData
    calendar: List[CampaignDay]
