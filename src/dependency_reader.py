from pathlib import Path
import argparse

def read_dependencies():

    parser = argparse.ArgumentParser()
    parser.add_argument("project_dir", help="Path to the project directory containing the requirements.txt file.")
    args = parser.parse_args()

    #Find the project directory
    project_dir = Path(args.project_dir)

    if not project_dir.exists():
        parser.error(f"The file {project_dir} does not exist.")

    if not project_dir.is_dir():
        parser.error(f"The file {project_dir} is not a directory.")

    #requirements file path
    requirements_file_path = project_dir / 'requirements.txt'

    project_requirements = {}
    try:
        with open(requirements_file_path, 'r', encoding='utf-8') as file:
            requirements = file.readlines()

        for req in requirements:
             req = req.strip()
             if not req.startswith('#') and req:
                req = req.split("==", 1)
                project_requirements[req[0]] = req[1] if len(req) > 1 else None


    except FileNotFoundError:
        parser.error("The Project directory does not contain a requirements.txt file.")
    else:
        if project_requirements=={}: 
            print("No Requirements")
        else:
            print("Requirements:", project_requirements)

read_dependencies()
