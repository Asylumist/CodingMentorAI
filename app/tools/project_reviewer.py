import os


def read_project(folder):

    project = ""

    for root, dirs, files in os.walk(folder):

        for file in files:

            if file.endswith(".py"):

                path = os.path.join(root, file)

                try:
                    with open(path, "r", encoding="utf-8") as f:

                        project += f"\n\n######## {file} ########\n\n"
                        project += f.read()

                except Exception:
                    pass

    return project