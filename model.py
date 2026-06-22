#from pydantic import BaseModel, Field

#class IntentResult(BaseModel):
#    intent: str = Field(description="account_inquiry | card_dispute | loan_query | complaint | general_faq")
#    confidence: float = Field(ge=0, le=1)
#    routing: str

#class ChatRequest(BaseModel):
#    message:str = Field(...,min_lengt=1, max_lengt=2000, description="customer message")
#    session_id: str = Field(default="default",description="session identifier")
    
    
#class ChatResponse(BaseModel):
#    response: str
#    session_id: str
#    cached: bool = False


from typing import List, Optional

from pydantic import BaseModel, Field


# ==========================================================
# TOOL OUTPUT MODELS
# ==========================================================

class NeedsAssessmentResult(BaseModel):
    recommended_life_cover: int
    recommended_health_cover: int
    life_cover_gap: int
    health_cover_gap: int
    priority: str


class PolicyComparisonResult(BaseModel):
    recommended_policy: str
    reason: str


class PremiumEstimateResult(BaseModel):
    annual_premium: float
    monthly_premium: float


# ==========================================================
# FINAL LLM RESPONSE MODEL
# ==========================================================

class InsuranceRecommendation(BaseModel):
    recommended_policies: List[str] = Field(
        description="List of recommended insurance policies"
    )

    annual_premium: float = Field(
        description="Estimated annual premium"
    )

    coverage_gap: str = Field(
        description="Identified insurance coverage gap"
    )

    rationale: str = Field(
        description="Reasoning behind recommendation"
    )


# ==========================================================
# API REQUEST / RESPONSE MODELS
# ==========================================================

class ChatRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Customer query"
    )

    session_id: str = Field(
        default="default",
        description="Session identifier"
    )


class ChatResponse(BaseModel):
    response: str
    session_id: str
    cached: bool = False