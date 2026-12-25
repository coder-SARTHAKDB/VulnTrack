from pathlib import Path
import argparse
from dependency_reader import read_dependencies

parser = argparse.ArgumentParser()
parser.add_argument("project_dir", help="Path to the project directory containing the requirements.txt file.")
args = parser.parse_args()

project_dir = Path(args.project_dir)

if not project_dir.exists():
    parser.error(f"The file {project_dir} does not exist.")

if not project_dir.is_dir():
    parser.error(f"The file {project_dir} is not a directory.")

try:
    dependencies=read_dependencies(project_dir)
    if dependencies:
        print("Dependencies:",dependencies)
    else:
        print("No Dependencies found in requirements.txt file")

except FileNotFoundError:
    parser.error("The Project directory does not contain a requirements.txt file.")


