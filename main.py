"""
FastAPI Resume Template Gallery
Multiple resume layouts with live editing capability
"""

from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import json
import os
from typing import Dict, Any
from datetime import datetime

# Create FastAPI app
app = FastAPI(title="Resume Template Gallery", description="Multiple professional resume templates")

# Create directories
os.makedirs("templates", exist_ok=True)
os.makedirs("static", exist_ok=True)

# Setup Jinja2 templates
templates = Jinja2Templates(directory="templates")

# Sample resume data
def get_sample_data():
    return {
        "personal_info": {
            "name": "BUNESHWAR MILIND TENDULKAR",
            "title": "Software Engineer",
            "email": "buneshwarten@gmail.com",
            "phone": "91-7020975836",
            "location": "Pune, India",
            "linkedin": "linkedin.com/in/buneshwar",
            "github": "github.com/buneshwar",
            "website": "buneshwar.dev"
        },
        "summary": "Software Engineer with 5+ years of experience designing and building scalable SaaS platforms in fitness, telecommunications, and aviation. Expert in developing high-performance REST APIs using Python/Django, with strong exposure to microservices, distributed systems, and system design.",
        "experience": [
            {
                "title": "Software Engineer",
                "company": "Xplor",
                "location": "Pune, India",
                "duration": "05/2024 - Present",
                "highlights": [
                    "Designed and developed scalable, enterprise-grade fitness solutions used by millions of users worldwide",
                    "Led development of reporting systems, bulk upload tools, and IDP integration",
                    "Built key features: Email Gift Cards, Immediate Scheduling, Attendance Management",
                    "Optimized database queries, REST APIs, and integrated Redis and RabbitMQ for improved scalability"
                ]
            },
            {
                "title": "Software Engineer",
                "company": "Metamind Systems", 
                "location": "Pune, India",
                "duration": "07/2023 - 05/2024",
                "highlights": [
                    "Designed and delivered scalable Workforce Management System from scratch",
                    "Implemented face detection module with real-time biometric authentication",
                    "Built automated payroll module with salary calculations and compliance reporting"
                ]
            },
            {
                "title": "Python Developer",
                "company": "EC Infosolutions",
                "location": "Pune, India", 
                "duration": "09/2021 - 07/2023",
                "highlights": [
                    "Developed robust content management system using Django for 20 content creators",
                    "Built 10+ projects in healthcare, IoT, cryptocurrency, and cloud-based systems",
                    "Led AWS environment transition and code reviews for secure deployments"
                ]
            }
        ],
        "skills": {
            "Programming": ["Python", "Django", "FastAPI", "JavaScript", "TypeScript", "Go"],
            "Frontend": ["React", "NextJS", "Vue.js", "HTML5", "CSS3", "Bootstrap"],
            "Database": ["PostgreSQL", "MongoDB", "Redis", "MySQL"],
            "Cloud & DevOps": ["AWS", "Docker", "Kubernetes", "CI/CD", "Nginx"],
            "Tools": ["Git", "Docker", "Kubernetes", "Jenkins", "Terraform"]
        },
        "education": [
            {
                "degree": "Masters in Computer Science",
                "institution": "Savitribai Phule Pune University",
                "year": "2019-2022",
                "location": "Pune, India"
            }
        ],
        "projects": [
            {
                "name": "Enterprise Fitness Platform",
                "description": "Scalable SaaS platform for fitness industry with millions of users",
                "technologies": ["Python", "Django", "React", "AWS", "Redis"]
            },
            {
                "name": "Workforce Management System", 
                "description": "Complete workforce solution with face detection and payroll",
                "technologies": ["Python", "ReactJS", "Next.js", "MongoDB"]
            }
        ]
    }

# Load resume data from JSON file
def load_resume_data():
    try:
        with open("buneshwar_resume.json", "r") as f:
            return json.load(f)
    except:
        return get_sample_data()

# Routes
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Home page showing all available templates"""
    return templates.TemplateResponse("home.html", {"request": request})

@app.get("/template/{template_name}", response_class=HTMLResponse)
async def show_template(request: Request, template_name: str):
    """Show specific template with resume data"""
    resume_data = load_resume_data()
    
    template_files = {
        "modern": "modern_template.html",
        "minimal": "minimal_template.html", 
        "creative": "creative_template.html",
        "sidebar": "sidebar_template.html",
        "timeline": "timeline_template.html",
        "grid": "grid_template.html",
        "hr": "hr_template.html",
        "split": "split_template.html",
        "split-ats": "split_ats_template.html",
        "professional": "modern_professional_template.html",
        "backend": "backend_template.html",
        "terminal": "terminal_template.html",
        "ats": "ats_optimized_template.html",
        "enhanced": "enhanced_cv_template.html"
    }
    
    if template_name not in template_files:
        raise HTTPException(status_code=404, detail="Template not found")
    
    return templates.TemplateResponse(template_files[template_name], {
        "request": request,
        "data": resume_data,
        "template_name": template_name
    })

@app.get("/editor/{template_name}", response_class=HTMLResponse)
async def edit_template(request: Request, template_name: str):
    """Template editor page"""
    resume_data = load_resume_data()
    return templates.TemplateResponse("editor.html", {
        "request": request,
        "template_name": template_name,
        "data": resume_data
    })

@app.post("/api/update-data")
async def update_data(data: dict):
    """Update resume data"""
    try:
        with open("buneshwar_resume.json", "w") as f:
            json.dump(data, f, indent=2)
        return {"success": True, "message": "Data updated successfully"}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.get("/api/data")
async def get_data():
    """Get current resume data"""
    return load_resume_data()

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting Resume Template Gallery...")
    print("📝 Visit http://localhost:8000 to see all templates")
    print("✏️  Visit http://localhost:8000/editor/modern to edit templates")
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)