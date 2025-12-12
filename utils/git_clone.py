import git 

def clone_repo(repo_url,dest):
  return git.Repo.clone_from(repo_url,dest)
