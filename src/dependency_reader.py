from pathlib import Path

def read_dependencies(project_dir):

    #requirements file path
    requirements_file_path = project_dir / 'requirements.txt'

    project_requirements = {}
    with open(requirements_file_path, 'r', encoding='utf-8') as file:
        requirements = file.readlines()

    for req in requirements:
         req = req.strip()
         if not req.startswith('#') and req:
            req = req.split("==", 1)
            project_requirements[req[0]] = req[1] if len(req) > 1 else None

    return project_requirements

