"""
FastAPI application for the Resume Reviewer API.

Provides REST endpoints for resume analysis, export, and health checks.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from models import (
    ResumeAnalysisRequest,
    ResumeAnalysisResponse,
    HealthResponse,
    ExportRequest,
    ExportResponse,
)
from analyzer import analyze_resume

# Create FastAPI app
app = FastAPI(
    title="Resume Reviewer API",
    description="AI-powered resume analysis with scoring, job matching, and feedback",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to your domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", response_model=HealthResponse)
async def root():
    """Health check endpoint."""
    return HealthResponse(status="healthy", version="1.0.0")


@app.get("/health", response_model=HealthResponse)
async def health():
    """Health check endpoint."""
    return HealthResponse(status="healthy", version="1.0.0")


@app.post("/analyze", response_model=ResumeAnalysisResponse)
async def analyze_resume_endpoint(request: ResumeAnalysisRequest):
    """
    Analyze a resume and return comprehensive feedback.

    Analyzes the resume text for:
    - Section presence and scoring
    - Overall score out of 10
    - Job description matching (if provided)
    - Missing sections
    - AI-powered improvement suggestions
    - Keyword analysis
    """
    try:
        result = analyze_resume(
            resume_text=request.resume_text,
            job_description=request.job_description,
            user_name=request.user_name,
        )
        return ResumeAnalysisResponse(**result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@app.post("/export", response_model=ExportResponse)
async def export_review(request: ExportRequest):
    """
    Export review data as CSV or JSON.

    Args:
        request: Export request with review data and format.

    Returns:
        Export response with download information.
    """
    import json
    import csv
    import io
    from datetime import datetime

    try:
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")

        if request.export_format == "json":
            filename = f"resume_review_{timestamp}.json"
            content = json.dumps(request.review_data, indent=2)
            media_type = "application/json"
        elif request.export_format == "csv":
            filename = f"resume_review_{timestamp}.csv"
            output = io.StringIO()
            writer = csv.writer(output)

            # Write header
            writer.writerow(["Field", "Value"])

            # Flatten review data for CSV
            def flatten(d, prefix=""):
                items = []
                for k, v in d.items():
                    new_key = f"{prefix}.{k}" if prefix else k
                    if isinstance(v, dict):
                        items.extend(flatten(v, new_key).items())
                    elif isinstance(v, list):
                        items.append((new_key, "; ".join(str(item) for item in v)))
                    else:
                        items.append((new_key, str(v)))
                return dict(items)

            flat_data = flatten(request.review_data)
            for key, value in flat_data.items():
                writer.writerow([key, value])

            content = output.getvalue()
            media_type = "text/csv"
        else:
            raise HTTPException(status_code=400, detail="Unsupported export format. Use 'csv' or 'json'.")

        return ExportResponse(
            download_url=f"data:{media_type};base64,{content.encode().hex()}",
            format=request.export_format,
            filename=filename,
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Export failed: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)