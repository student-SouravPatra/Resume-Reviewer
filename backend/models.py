"""
Pydantic data models for the Resume Reviewer API.

These models define the request and response schemas for all API endpoints.
"""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, validator


class ResumeAnalysisRequest(BaseModel):
    """Request model for resume analysis."""
    resume_text: str = Field(..., min_length=10, max_length=10000, description="Resume text content")
    job_description: Optional[str] = Field(None, max_length=5000, description="Optional job description for matching")
    user_name: Optional[str] = Field(None, max_length=100, description="User's name for the report")

    @validator('resume_text')
    def resume_not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError('Resume text cannot be empty')
        return v.strip()


class SectionScore(BaseModel):
    """Score for an individual resume section."""
    section: str = Field(..., description="Section name")
    score: int = Field(..., ge=0, le=10, description="Score out of 10")
    weight: float = Field(..., ge=0, le=1, description="Weight in overall score")
    present: bool = Field(..., description="Whether the section was found")
    feedback: str = Field(..., description="Section-specific feedback")


class KeywordMatch(BaseModel):
    """Keyword matching result."""
    keyword: str = Field(..., description="The keyword")
    found: bool = Field(..., description="Whether the keyword was found in resume")
    context: Optional[str] = Field(None, description="Context where keyword was found")


class AIFeedback(BaseModel):
    """AI-powered feedback item."""
    category: str = Field(..., description="Feedback category (content, formatting, keywords)")
    message: str = Field(..., description="The feedback message")
    priority: str = Field(..., description="Priority level: high, medium, low")


class ResumeAnalysisResponse(BaseModel):
    """Response model for resume analysis."""
    overall_score: int = Field(..., ge=0, le=10, description="Overall score out of 10")
    section_scores: List[SectionScore] = Field(..., description="Individual section scores")
    match_percentage: Optional[int] = Field(None, ge=0, le=100, description="Job description match percentage")
    missing_sections: List[str] = Field(..., description="Sections not found in resume")
    ai_feedback: List[AIFeedback] = Field(..., description="AI-powered feedback items")
    keywords_found: List[KeywordMatch] = Field(..., description="Keywords found in resume")
    keywords_missing: List[KeywordMatch] = Field(..., description="Keywords missing from resume")
    word_count: int = Field(..., description="Total word count in resume")
    suggestions_count: int = Field(..., description="Number of suggestions")
    timestamp: str = Field(..., description="Analysis timestamp")


class HealthResponse(BaseModel):
    """Health check response."""
    status: str = Field(..., description="Service status")
    version: str = Field(..., description="API version")


class ExportRequest(BaseModel):
    """Request model for exporting review data."""
    review_data: dict = Field(..., description="Review data to export")
    export_format: str = Field("csv", description="Export format: csv or json")


class ExportResponse(BaseModel):
    """Response model for export."""
    download_url: str = Field(..., description="URL to download the exported file")
    format: str = Field(..., description="Export format used")
    filename: str = Field(..., description="Generated filename")