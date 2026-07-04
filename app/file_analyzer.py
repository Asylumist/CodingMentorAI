from app.tools.file_reader import read_python_file
from app.tools.reviewer import review


print("📂 Python File Analyzer")

path = input("Enter Python file path: ")

code = read_python_file(path)

if code is None:
    print("Invalid Python file.")

else:
    result = review(code)

    print(result)