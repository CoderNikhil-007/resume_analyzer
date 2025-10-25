from fastapi import FastAPI, UploadFile, Form
from app.modules.resume_analyzer import ResumeAnalyzer
from app.modules.file_handler import FileHandler

app = FastAPI(title="Smart Resume & Career Advisor")

@app.get("/")
async def home():
    return {
        'message' : 'Welcome to Smart Resume'
    }

@app.post("/analyze_resume/")
async def analyze_resume(file : UploadFile, target_role : str = Form(...)):

    try:
        resume_file = (await file.read()).decode("utf-8")
        analyzer = ResumeAnalyzer()
        file_path = analyzer.analyze_resume(resume_file, target_role)
        return {"status" : "success", "message" : f"Analysis Saved at {file_path}"}
    except Exception as e:
        return {"status" : "error", "message" : str(e)}
    
@app.post("/generate_cover_letter/")
async def analyze_resume(file : UploadFile, job_title : str = Form(...)):

    try:
        resume_file = (await file.read()).decode("utf-8")
        analyzer = ResumeAnalyzer()
        file_path = analyzer.generate_cover_letter(resume_file, job_title)
        return {"status" : "success", "message" : f"Cover Letter Saved at {file_path}"}
    except Exception as e:
        return {"status" : "error", "message" : str(e)}