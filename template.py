from pathlib import Path


def generate_files_and_folders():
    # notebook folder and directoru
    notebook_dir = Path("notebook")
    notebook_dir.mkdir(exist_ok=True)
    notebook_file = notebook_dir / "iris_project.ipynb"
    if not notebook_file.exists():
        notebook_file.touch()
    # utils file
    utils_file = Path("utils.py")
    if not utils_file.exists():
        utils_file.touch()


generate_files_and_folders()
