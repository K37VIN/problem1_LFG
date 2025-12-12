from flask import Flask,request,jsonify
from utils.git_clone import clone_repo
from utils.detect_env import detect_python_project
from utils.docker_ops import generate_dockerfile,build_image,run_container
import os
import uuid

app=Flask()

@app.route("/replicate",methods="POST"])
def replicate():
   data = request.json
   repo_url=data["repo_url"]
   
   project_id=str(uuid.uuid4())
   clone_path=f"/tmp/{project_id}"
   clone_repo(repo_url,clone_path)
   
   if not detect_python_project(clone_path):
       return jsonify({"error":"Only simple python projects are supported"})
       s
       
   dockerfile_path=generate_dockerfile(clone_path)
   
   image_tag=f"{project_id}:latest"
   build_image(clone_path,image_tag)
   
   container_id=run_container(image_tag)
   
   return jsonify({
     "status":"success",
     "image": image_tag,
     "container_id":container_id
     })
     
     
if __name__=="__main__":
    app.run(debug=True)
