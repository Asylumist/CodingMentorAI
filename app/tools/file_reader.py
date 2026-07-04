from pathlib import Path
from app.gemini import llm

def read_python_file(file_path: str):

    path = Path(file_path)

    if not path.exists():
        return None

    if path.suffix != ".py":
        return None

    return path.read_text(encoding="utf-8")