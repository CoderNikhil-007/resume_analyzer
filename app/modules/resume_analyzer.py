from app.modules.azure_client import AzureClient
from app.modules.file_handler import FileHandler

class ResumeAnalyzer:

    def __init__(self):
        
        self.client = AzureClient()
        self.file_handler = FileHandler()

    def analyze_resume(self, resume_txt, target_role):

        prompt = f"""
            You are a career advisor which analyzes the resume and 
            provide the presonalized career suggestions and missing 
            skills for the role of {target_role}.
            Resume : {resume_txt}
        """
        result = self.client.get_completion(prompt)
        return self.file_handler.save_results("resume_analysis", result)
    
    def generate_cover_letter(self, resume_txt, job_title):

        prompt = f"""
            Write a professional cover letter for the given resume applying for a {job_title} position.
            resume : {resume_txt}
        """
        result = self.client.get_completion(prompt)
        return self.file_handler.save_results("cover_letter", result)