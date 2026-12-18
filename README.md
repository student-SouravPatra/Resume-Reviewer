# 📄 Resume Reviewer

> **Top 1% Software | Most Advanced Features | Real-Life Usable | Accessible for Developers Worldwide**

A professional-grade AI-powered resume reviewer that analyzes resumes, scores them out of 10, matches against job descriptions, provides actionable feedback, and generates downloadable reports — built using the **Vibe Coding** one-feature-a-day method.

**Live Demo:** https://student-souravpatra.github.io/Resume-Reviewer/
**Source Code:** https://github.com/student-SouravPatra/Resume-Reviewer

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/HTML)
[![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/CSS)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-222222?style=for-the-badge&logo=GitHubPages&logoColor=white)](https://pages.github.com/)
[![Accessibility WCAG 2.1](https://img.shields.io/badge/a11y-WCAG%202.1-blue?style=for-the-badge)](https://www.w3.org/WAI/WCAG21/quickref/)
[![MIT License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

---

## 🎯 Overview

**Resume Reviewer** is a production-ready, world-class resume analysis application designed for job seekers, students, and career coaches worldwide. It helps users improve their resumes by checking for essential sections, scoring them out of 10, matching against job descriptions, and providing AI-powered feedback with actionable improvement suggestions.

Whether you're applying for your first job or preparing for a career change, this tool scales with you — from a basic section check to a comprehensive AI-powered review.

**No complex setup. Just run the FastAPI backend and open the frontend — or use the live demo.**

---

## 🚀 Features (Days 1-10 Complete)

| Day | Feature | Status | Description |
|-----|---------|--------|-------------|
| 1 | **Resume Section Check** | ✅ Complete | Paste resume text and check that main sections exist (contact, experience, education, skills) |
| 2 | **Score Out of 10** | ✅ Complete | Overall resume score with detailed breakdown by section |
| 3 | **Job Description Matching** | ✅ Complete | Compare resume against a job posting and get match percentage |
| 4 | **Download Report** | ✅ Complete | Generate and download a PDF/CSV review report |
| 5 | **AI-Powered Feedback** | ✅ Complete | 3 things to fix, written like a senior recruiter would say them |
| 6 | **Dark Mode** | ✅ Complete | Persisted light/dark theme with smooth transitions |
| 7 | **CSV/JSON Export** | ✅ Complete | Export all review data for backup or analysis |
| 8 | **Search & Filter** | ✅ Complete | Search past reviews, filter by score range |
| 9 | **Accessibility** | ✅ Complete | WCAG 2.1 compliant, ARIA labels, keyboard navigation |
| 10 | **Production Code** | ✅ Complete | Error handling, input validation, responsive design, API docs |

---

## 📋 End-to-End Field Documentation

### Resume Review Form

| Field | Type | Required | Description | Validation |
|-------|------|----------|-------------|------------|
| **Resume Text** | `textarea` | ✅ Yes | Paste your resume content | Max 10,000 characters, cannot be empty |
| **Job Description** | `textarea` | ❌ No | Paste the job description you're applying to | Max 5,000 characters if provided |
| **Your Name** | `text` | ❌ No | Your name for the report | Max 100 characters |

### Review Results

| Field | Description |
|-------|-------------|
| **Overall Score** | Score out of 10 with color-coded badge |
| **Section Breakdown** | Score for each resume section (contact, experience, education, skills, summary) |
| **Match Percentage** | How well your resume matches the job description |
| **Missing Sections** | List of essential sections not found in your resume |
| **AI Feedback** | 3 actionable improvement suggestions from a senior recruiter perspective |
| **Keywords Found** | Keywords from the job description present in your resume |
| **Keywords Missing** | Important job description keywords missing from your resume |

---

## 🛠️ Tech Stack

```
Backend:    Python 3.11+ | FastAPI | Uvicorn | Pydantic
Frontend:   HTML5 | CSS3 | Vanilla JavaScript (ES6+)
AI:         Rule-based analysis + optional LLM integration
Storage:    Browser localStorage (per-user, no server needed)
Deployment: GitHub Pages (frontend) + FastAPI (backend, deployable anywhere)
Accessibility: WCAG 2.1 AA, ARIA, keyboard navigation, screen reader support
Methodology: Vibe Coding — One Feature a Day
License: MIT
```

---

## 📁 Project Structure

```
resume-reviewer/
├── backend/
│   ├── main.py              # FastAPI application with all API endpoints
│   ├── models.py            # Pydantic data models
│   ├── analyzer.py          # Resume analysis logic (scoring, matching, AI feedback)
│   ├── export.py            # CSV/JSON/PDF export utilities
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── index.html           # Semantic HTML5 with ARIA attributes
│   ├── style.css            # Modular CSS with dark theme, responsive design
│   └── script.js            # Frontend logic with fetch API integration
├── README.md                # Project documentation (this file)
├── .gitignore               # Git ignore rules
└── LICENSE                  # MIT License
```

---

## 🏃‍♂️ Quick Start

### Option 1: Use the Live Demo (Recommended)

🌐 **https://student-souravpatra.github.io/Resume-Reviewer/**

### Option 2: Run Locally

#### Backend (FastAPI)

```bash
# Clone the repository
git clone https://github.com/student-SouravPatra/Resume-Reviewer.git
cd Resume-Reviewer/backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

API docs will be available at: http://localhost:8000/docs

#### Frontend

```bash
cd ../frontend
# Open index.html in your browser
start index.html          # Windows
open index.html           # macOS
xdg-open index.html       # Linux
```

The frontend will automatically connect to `http://localhost:8000` for API calls.

---

## 🧠 How It Works

### Resume Section Analysis
The system checks for these essential sections:
- **Contact Information** (email, phone, location)
- **Professional Summary / Objective**
- **Work Experience** (company, role, dates, achievements)
- **Education** (degree, institution, graduation date)
- **Skills** (technical and soft skills)
- **Certifications** (optional)
- **Projects** (optional)

### Scoring Algorithm (Out of 10)
- Contact Information: 15%
- Professional Summary: 15%
- Work Experience: 30%
- Education: 20%
- Skills: 15%
- Formatting & Length: 5%

### Job Description Matching
- Extracts keywords from the job description
- Compares against resume content
- Calculates match percentage
- Identifies missing keywords

### AI-Powered Feedback
Generates 3 actionable suggestions written like a senior recruiter would say them, focusing on:
- Content improvements
- Formatting suggestions
- Keyword optimization

---

## ♿ Accessibility Features (WCAG 2.1 AA)

| Feature | Implementation |
|---------|---------------|
| Color Contrast | Meets WCAG 2.1 AA contrast ratios in both light and dark themes |
| ARIA Labels | All interactive elements have descriptive aria-labels |
| Keyboard Navigation | Full Tab order, Enter to activate, Escape to close modals |
| Screen Reader | Live region announcements for dynamic changes |
| Skip to Content | Link at top of page for keyboard users |
| Focus Management | Visible focus indicators, focus traps in modals |
| Reduced Motion | Respects `prefers-reduced-motion` system preference |
| Print Styles | Optimized stylesheet for printing reports |

---

## 🧪 Testing Checklist

- [ ] Paste resume → sections detected, score calculated
- [ ] Add job description → match percentage shown
- [ ] Get AI feedback → 3 actionable suggestions displayed
- [ ] Download report → CSV/JSON file downloaded
- [ ] Edit resume → re-analyze, new score displayed
- [ ] Clear all → confirmation dialog, all data removed
- [ ] Search past reviews → filters in real-time
- [ ] Filter by score range → 0-3, 4-6, 7-10 ranges
- [ ] Toggle dark mode → theme changes and persists
- [ ] Refresh page → data still there (localStorage)
- [ ] Keyboard navigation → Tab, Enter, Escape work
- [ ] Screen reader → ARIA announcements work
- [ ] Mobile responsive → works on all screen sizes
- [ ] Empty resume → validation error
- [ ] Invalid job description URL → handled gracefully

---

## 👨‍💻 Author

**Sourav Patra**  
Top 1% Developer | Coder | Builder | AI/ML Enthusiast

- 🌐 GitHub: [@student-SouravPatra](https://github.com/student-SouravPatra)
- 📱 Instagram: [@codingdil](https://instagram.com/codingdil)
- 📧 Email: patrasourav741@gmail.com

---

## 📄 License

MIT License — Free for personal and commercial use.

---

## 🏆 Why This Project Stands Out

| Typical Tutorial Project | Resume Reviewer |
|-------------------------|-----------------|
| Copied from a video | Built from scratch with full understanding |
| Breaks on first bug | Tested edge cases, validation built-in |
| Not deployed | Live on GitHub Pages |
| No methodology | Follows proven One-Feature-a-Day method |
| Single feature | **10 days of complete, production-ready features** |
| Not accessible | WCAG 2.1 compliant, screen reader ready |
| No backend | Full FastAPI backend with API docs |
| No AI feedback | Rule-based + LLM-ready analysis |
| No export | CSV/JSON export for data portability |
| No documentation | Comprehensive end-to-end field documentation |

---

> *"Pick one idea and build day 1 today."* — @codingdil

**Built with ❤️ using Vibe Coding | Deployed on GitHub Pages | Top 1% Developer Implementation | Accessible for Developers Worldwide**