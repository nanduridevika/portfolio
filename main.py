from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

PROFILE = {
    "name": "NANDURI DEVIKA",
    "role": "Python Full Stack Developer",
    "description": (
        "I am a passionate developer who loves "
        "building modern and user-friendly web applications."
    ),
    "email": "nanduridevika@gmail.com",
    "github": "https://github.com/nanduridevika",
    "linkedin": "https://www.linkedin.com/in/devika-nanduri-82b1aa26a"
}

SKILLS = {
    "Frontend": ["HTML5", "CSS3", "JavaScript"],
    "Backend": ["Python", "FastAPI", "REST API"],
    "Database": ["MySQL", "SQLite"],
    "Tools": ["Git", "GitHub", "VS Code"]
}

PROJECTS = [
    {
        "title": "Student Management System",
        "description": "A web application to manage student details, registration, attendance and academic records.",
        "technologies": ["Python", "FastAPI", "HTML", "CSS", "MySQL"]
    },
    {
        "title": "Restaurant Management System",
        "description": "An application to manage restaurant tables, customer orders and billing operations.",
        "technologies": ["Python", "FastAPI", "MySQL", "HTML", "CSS"]
    },
    {
        "title": "Employee Management System",
        "description": "A system to manage employee information, department details and employee records.",
        "technologies": ["Python", "FastAPI", "SQLite", "HTML", "CSS"]
    },
    {
        "title": "Personal Portfolio Website",
        "description": "A responsive personal website showcasing my profile, technical skills and development projects.",
        "technologies": ["Python", "FastAPI", "HTML", "CSS"]
    }
]

@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "profile": PROFILE,
            "skills": SKILLS,
            "projects": PROJECTS
        }
    )

@app.post("/contact")
def contact(
    name: str = Form(...),
    email: str = Form(...),
    subject: str = Form(...),
    message: str = Form(...)
):

    print("New Contact Message")
    print("Name:", name)
    print("Email:", email)
    print("Subject:", subject)
    print("Message:", message)

    return RedirectResponse(
        url="/?success=true#contact",
        status_code=303
    )
