from pathlib import Path

def read_dependencies():
    #Find the current file path of the script
    current_file = Path(__file__).resolve()

    #project root directory
    project_root = current_file.parent.parent

    #requirements file path
    requirements_file_path = project_root / 'data' / 'requirements.txt'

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
        print("The requirements file was not found.")
    else:
        if project_requirements=={}: 
            print("No Requirements")
        else:
            print("Requirements:", project_requirements)

read_dependencies()