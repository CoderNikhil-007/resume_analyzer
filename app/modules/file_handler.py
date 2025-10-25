import os
from datetime import datetime

class FileHandler:

    def __init__(self, base_dir = "data/results"):
        
        self.base_dir = base_dir
        os.makedirs(self.base_dir, exist_ok=True)
    
    def save_results(self, filename, content):

        filepath = os.path.join(self.base_dir, f"{filename}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
        with open(filepath, "w", encoding= "utf-8") as f:
            f.write(content)
        return filepath

    def read_resume(self, path):

        with open(path, "r", encoding = "utf-8") as f:
            return f.read()