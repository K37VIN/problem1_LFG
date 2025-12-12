import docker 
import os


client=docker.from_env()

def generate_dockerfile(path):
    dockerfile_content = """
       FROM python:3.10
       WORKDIR /app
       COPY . .
       RUN pip install -r requirements.txt
       CMD ["python","app.py"]
    """
    
    file_path = os.path.join(path,"Dockerfile")
    with open (file_path,"w") as f:
       f.write(dockerfile_content)
    return file_path
    

def build_image(context_path,tag):
   client.images.build(path=context_path,tag=tag)
   

def run_container(image_tag):
   container=client.containers.run(image_tag,detach=True,ports={'5000/tcp': None})
   return container.id
