# AI-Powered Resume Analyzer

## Overview

AI-Powered Resume Analyzer is an intelligent web application designed to evaluate resumes against job descriptions and provide actionable feedback to improve ATS compatibility and candidate-job alignment.

The application leverages Hugging Face AI models to perform resume analysis, skill extraction, keyword matching, and structured candidate evaluation. Built using Django and Django REST Framework (DRF), the project implements a complete end-to-end pipeline from PDF ingestion to AI-powered insights and dynamic UI rendering.

A major focus of this project was improving inference efficiency and output consistency. Through input truncation strategies and optimized inference parameters, the system achieved approximately **30% faster response times** while maintaining analysis quality. Prompt engineering techniques were applied to generate structured, deterministic, and recruiter-friendly outputs.

---

## Key Features

### Resume Processing

* Upload resumes in PDF format
* Automated PDF-to-text extraction
* Resume content preprocessing and cleaning
* Support for multiple resume layouts

### AI-Powered Analysis

* Resume evaluation using Hugging Face language models
* ATS compatibility assessment
* Skill extraction and keyword identification
* Job description matching
* Candidate strengths and improvement recommendations

### Structured AI Outputs

* Prompt-engineered workflows for deterministic responses
* Consistent JSON-based output formatting
* Reduced output variability
* Enhanced response reliability for frontend rendering

### Performance Optimization

* Input truncation techniques to reduce unnecessary token processing
* Optimized inference parameters for faster model execution
* Approximately 30% improvement in response efficiency
* Reduced latency while maintaining output accuracy

### REST API Integration

* Django REST Framework-based APIs
* Modular and scalable backend architecture
* API testing and validation using Postman
* Clean separation of business logic and AI processing

---

## Architecture

```text
PDF Upload
     │
     ▼
PDF Text Extraction
     │
     ▼
Text Preprocessing
     │
     ▼
Prompt Engineering Layer
     │
     ▼
Hugging Face AI Model
     │
     ▼
Structured JSON Output
     │
     ▼
Django REST API
     │
     ▼
Frontend Rendering
```

---

## Tech Stack

### Backend

* Python
* Django
* Django REST Framework (DRF)

### Artificial Intelligence

* Hugging Face Transformers
* Prompt Engineering
* NLP-based Resume Analysis

### API Testing

* Postman

### Document Processing

* PDF Text Extraction Libraries

### Database

* SQLite (Development)
* Easily extensible to PostgreSQL/MySQL

---

## Technical Highlights

### End-to-End AI Pipeline

Implemented a complete workflow that transforms unstructured resume documents into meaningful insights:

* PDF ingestion
* Text extraction
* AI analysis
* Structured output generation
* API delivery
* Dynamic UI rendering

### Prompt Engineering

Designed structured prompts to:

* Improve response consistency
* Minimize hallucinations
* Generate predictable outputs
* Enforce recruiter-friendly formatting
* Produce deterministic AI responses

### Performance Optimization

Implemented optimization techniques including:

* Intelligent input truncation
* Controlled token usage
* Tuned inference parameters
* Reduced processing overhead

Result:

* ~30% faster response times
* Improved user experience
* Lower computational cost

---

## Project Structure

```text
resume-analyzer/
│
├── resume_analyzer/
│   ├── settings.py
│   ├── urls.py
│
├── analyzer/
│   ├── views.py
│   ├── serializers.py
│   ├── services/
│   ├── prompts/
│   ├── ai_engine/
│
├── templates/
├── static/
├── media/
├── requirements.txt
├── manage.py
└── README.md
```

---

## API Workflow

### Upload Resume

```http
POST /api/analyze-resume/
```

### Request

```json
{
  "resume": "candidate_resume.pdf",
  "job_description": "DevOps Engineer with AWS and Python experience"
}
```

### Response

```json
{
  "ats_score": 85,
  "matched_skills": [
    "Python",
    "AWS",
    "Docker"
  ],
  "missing_skills": [
    "Terraform"
  ],
  "recommendations": [
    "Add Terraform experience",
    "Include project metrics"
  ]
}
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/resume-analyzer.git
```

### Navigate to Project

```bash
cd resume-analyzer
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Development Server

```bash
python manage.py runserver
```

---

## Future Enhancements

* Multi-model AI evaluation
* Resume ranking system
* Skill recommendation engine
* Job role prediction
* Cloud deployment on AWS
* User authentication and profile management
* Analytics dashboard

---

## Achievements

✔ Built a complete AI-powered resume analysis platform using Django and DRF

✔ Integrated Hugging Face models for intelligent resume evaluation

✔ Improved response efficiency by approximately 30% through inference optimization

✔ Applied prompt engineering techniques to generate structured and deterministic outputs

✔ Developed an end-to-end pipeline from PDF extraction to frontend rendering

✔ Designed scalable REST APIs and validated workflows using Postman

---

## Author
Rakshitha 

Developed as a portfolio project demonstrating expertise in:

* Python Development
* Django & Django REST Framework
* REST API Design
* Artificial Intelligence Integration
* Prompt Engineering
* Performance Optimization
* NLP-Based Applications
* End-to-End System Design
