import zipfile
import tempfile
import os

from app.gemini import llm
def read_project(zip_path):

    project_text = ""

    with tempfile.TemporaryDirectory() as temp_dir:

        with zipfile.ZipFile(zip_path, "r") as zip_ref:
            zip_ref.extractall(temp_dir)

        for root, dirs, files in os.walk(temp_dir):

            for file in files:

                if file.endswith(".py"):

                    file_path = os.path.join(root, file)

                    try:
                        with open(file_path, "r", encoding="utf-8") as f:

                            code = f.read()

                            project_text += f"\n\n===== {file} =====\n\n"

                            project_text += code

                    except Exception:
                        pass

    return project_text