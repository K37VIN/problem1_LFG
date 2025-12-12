import os

def detect_python_project(path):
   return os.path.exists(os.path.join(path,"requirements.txt"))
   
   
