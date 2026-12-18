"""
Resume analysis logic for the Resume Reviewer API.

Provides rule-based resume analysis including:
- Section detection and scoring
- Keyword matching against job descriptions
- AI-powered feedback generation
- Overall score calculation
"""

import re
from datetime import datetime
from typing import List, Dict, Any, Optional, Tuple

from models import SectionScore, KeywordMatch, AIFeedback


# Section definitions with keywords for detection
SECTIONS = {
    "contact": {
        "keywords": ["email", "phone", "linkedin", "github", "address", "contact", "@", "tel"],
        "weight": 0.15,
        "feedback": "Include your email, phone number, and LinkedIn profile at the top of your resume.",
    },
    "summary": {
        "keywords": ["summary", "objective", "profile", "about", "professional summary", "career objective"],
        "weight": 0.15,
        "feedback": "Add a 2-3 sentence professional summary highlighting your key skills and career goals.",
    },
    "experience": {
        "keywords": ["experience", "work", "employment", "job", "position", "role", "company", "internship"],
        "weight": 0.30,
        "feedback": "Detail your work experience with company names, roles, dates, and quantifiable achievements.",
    },
    "education": {
        "keywords": ["education", "degree", "university", "college", "school", "bachelor", "master", "phd", "graduation"],
        "weight": 0.20,
        "feedback": "List your educational background with degree, institution, and graduation date.",
    },
    "skills": {
        "keywords": ["skills", "technologies", "tools", "languages", "frameworks", "certifications", "proficiency"],
        "weight": 0.15,
        "feedback": "Create a dedicated skills section listing your technical and soft skills.",
    },
    "certifications": {
        "keywords": ["certification", "certificate", "certified", "badge", "award"],
        "weight": 0.03,
        "feedback": "Include any relevant certifications or professional awards.",
    },
    "projects": {
        "keywords": ["project", "portfolio", "github", "demo", "built", "developed", "created"],
        "weight": 0.02,
        "feedback": "Add notable projects to showcase your practical skills and initiative.",
    },
}

# Common resume action verbs for quality checking
ACTION_VERBS = [
    "achieved", "improved", "developed", "managed", "created", "implemented",
    "led", "increased", "reduced", "optimized", "designed", "launched",
    "delivered", "collaborated", "analyzed", "executed", "mentored",
    "supervised", "trained", "resolved", "streamlined",
]

# Common weak phrases to avoid
WEAK_PHRASES = [
    "responsible for", "duties included", "worked on", "helped with",
    "assisted with", "tasked with", "was in charge of",
]


def detect_sections(resume_text: str) -> List[SectionScore]:
    """
    Detect which resume sections are present and score them.

    Args:
        resume_text: The resume text to analyze.

    Returns:
        List of SectionScore objects.
    """
    text_lower = resume_text.lower()
    section_scores = []

    for section_name, section_info in SECTIONS.items():
        present = any(
            keyword in text_lower for keyword in section_info["keywords"]
        )

        # Score based on presence and keyword density
        if present:
            keyword_count = sum(
                1 for keyword in section_info["keywords"]
                if keyword in text_lower
            )
            # Score: present (base 6) + keyword density bonus (up to 4)
            score = min(10, 6 + min(4, keyword_count))
        else:
            score = 0

        section_scores.append(
            SectionScore(
                section=section_name.title(),
                score=score,
                weight=section_info["weight"],
                present=present,
                feedback=section_info["feedback"],
            )
        )

    return section_scores


def calculate_overall_score(section_scores: List[SectionScore]) -> int:
    """
    Calculate weighted overall score from section scores.

    Args:
        section_scores: List of SectionScore objects.

    Returns:
        Overall score out of 10.
    """
    total_weighted = sum(
        s.score * s.weight for s in section_scores
    )
    total_weight = sum(s.weight for s in section_scores)
    if total_weight == 0:
        return 0
    return round(total_weighted / total_weight)


def extract_keywords(text: str) -> List[str]:
    """
    Extract meaningful keywords from text (simple implementation).

    Args:
        text: Text to extract keywords from.

    Returns:
        List of lowercase keywords.
    """
    # Remove punctuation and split into words
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())

    # Common stop words to filter out
    stop_words = {
        "the", "and", "or", "but", "in", "on", "at", "to", "for",
        "of", "with", "by", "from", "as", "is", "was", "are", "been",
        "have", "has", "had", "do", "does", "did", "will", "would",
        "could", "should", "may", "might", "can", "this", "that",
        "these", "those", "i", "you", "he", "she", "it", "we", "they",
        "my", "your", "his", "her", "its", "our", "their",
    }

    keywords = [w for w in words if w not in stop_words]
    # Return unique keywords sorted by frequency
    from collections import Counter
    freq = Counter(keywords)
    return [word for word, _ in freq.most_common(50)]


def match_keywords(resume_text: str, job_description: str) -> Tuple[List[KeywordMatch], List[KeywordMatch], int]:
    """
    Match resume content against job description keywords.

    Args:
        resume_text: The resume text.
        job_description: The job description text.

    Returns:
        Tuple of (keywords_found, keywords_missing, match_percentage).
    """
    if not job_description:
        return [], [], 0

    resume_lower = resume_text.lower()
    jd_keywords = extract_keywords(job_description)

    keywords_found = []
    keywords_missing = []

    for kw in jd_keywords[:20]:  # Limit to top 20 keywords
        found = kw in resume_lower
        context = None
        if found:
            # Find context around the keyword
            idx = resume_lower.find(kw)
            start = max(0, idx - 30)
            end = min(len(resume_text), idx + len(kw) + 30)
            context = resume_text[start:end]

        match = KeywordMatch(keyword=kw, found=found, context=context)
        if found:
            keywords_found.append(match)
        else:
            keywords_missing.append(match)

    match_percentage = round(
        (len(keywords_found) / max(len(keywords_found) + len(keywords_missing), 1)) * 100
    )

    return keywords_found, keywords_missing, match_percentage


def generate_ai_feedback(
    section_scores: List[SectionScore],
    missing_sections: List[str],
    match_percentage: Optional[int],
    weak_phrases_found: List[str],
    action_verb_count: int,
) -> List[AIFeedback]:
    """
    Generate AI-powered feedback items.

    Args:
        section_scores: Section scores from analysis.
        missing_sections: List of missing section names.
        match_percentage: Job match percentage (if any).
        weak_phrases_found: List of weak phrases found.
        action_verb_count: Count of action verbs used.

    Returns:
        List of AIFeedback objects.
    """
    feedback = []

    # Priority 1: Missing critical sections
    critical_missing = [s for s in missing_sections if s.lower() in ("experience", "skills", "contact")]
    if critical_missing:
        feedback.append(AIFeedback(
            category="content",
            message=f"Add missing critical sections: {', '.join(critical_missing)}. Recruiters scan for these first.",
            priority="high",
        ))

    # Priority 2: Low score sections
    low_sections = [s for s in section_scores if s.score < 5 and s.present]
    if low_sections:
        section_names = ", ".join(s.section for s in low_sections[:2])
        feedback.append(AIFeedback(
            category="content",
            message=f"Strengthen your {section_names} section with more specific details and measurable achievements.",
            priority="high",
        ))

    # Priority 3: Weak phrases
    if weak_phrases_found:
        feedback.append(AIFeedback(
            category="content",
            message=f"Replace weak phrases like '{', '.join(weak_phrases_found[:3])}' with strong action verbs.",
            priority="medium",
        ))

    # Priority 4: Action verbs
    if action_verb_count < 3:
        feedback.append(AIFeedback(
            category="formatting",
            message="Use more action verbs (achieved, developed, led, increased) to describe your accomplishments.",
            priority="medium",
        ))

    # Priority 5: Job match
    if match_percentage is not None and match_percentage < 50:
        feedback.append(AIFeedback(
            category="keywords",
            message=f"Your resume only matches {match_percentage}% of the job description. Add relevant keywords from the posting.",
            priority="high",
        ))
    elif match_percentage is not None and match_percentage < 70:
        feedback.append(AIFeedback(
            category="keywords",
            message=f"Good match at {match_percentage}%. Add a few more job-specific keywords to strengthen your application.",
            priority="low",
        ))

    # Default fallback if no specific feedback
    if not feedback:
        feedback.append(AIFeedback(
            category="content",
            message="Your resume looks solid! Consider adding quantifiable metrics (numbers, percentages) to strengthen your achievements.",
            priority="low",
        ))

    # Limit to 3 feedback items as per the project spec
    return feedback[:3]


def detect_weak_phrases(text: str) -> List[str]:
    """Detect weak phrases in resume text."""
    text_lower = text.lower()
    found = []
    for phrase in WEAK_PHRASES:
        if phrase in text_lower:
            found.append(phrase)
    return found


def count_action_verbs(text: str) -> int:
    """Count action verbs in resume text."""
    text_lower = text.lower()
    return sum(1 for verb in ACTION_VERBS if verb in text_lower)


def analyze_resume(
    resume_text: str,
    job_description: Optional[str] = None,
    user_name: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Main analysis function. Orchestrates all analysis steps.

    Args:
        resume_text: The resume text to analyze.
        job_description: Optional job description for matching.
        user_name: Optional user's name.

    Returns:
        Dictionary with complete analysis results.
    """
    # Detect sections and score them
    section_scores = detect_sections(resume_text)

    # Calculate overall score
    overall_score = calculate_overall_score(section_scores)

    # Identify missing sections
    missing_sections = [s.section for s in section_scores if not s.present]

    # Word count
    word_count = len(resume_text.split())

    # Keyword matching
    keywords_found, keywords_missing, match_percentage = match_keywords(
        resume_text, job_description or ""
    )

    # Detect weak phrases and action verbs
    weak_phrases = detect_weak_phrases(resume_text)
    action_verb_count = count_action_verbs(resume_text)

    # Generate AI feedback
    ai_feedback = generate_ai_feedback(
        section_scores, missing_sections, match_percentage,
        weak_phrases, action_verb_count,
    )

    return {
        "overall_score": overall_score,
        "section_scores": [s.dict() for s in section_scores],
        "match_percentage": match_percentage,
        "missing_sections": missing_sections,
        "ai_feedback": [f.dict() for f in ai_feedback],
        "keywords_found": [k.dict() for k in keywords_found],
        "keywords_missing": [k.dict() for k in keywords_missing],
        "word_count": word_count,
        "suggestions_count": len(ai_feedback),
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }