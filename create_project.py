from pathlib import Path

#current working directry
root = Path(".")

#Folders to create

folders=[
    "app/api",
    "app/core",
    "app/arg",
    "app/services",
    "data",
    "templates",
    "static",
    "uploads",
    "tests",
]

#Files to create

files=[
    "app/main.py",
    "requirements.txt",
    "ingest_sample_kb.py",
    "run.py",
    ".env",
]


#create folders
for folder in folders:
    (root/folder).mkdir(parents=True, exist_ok=True)

#create files
for file in files:
    (root/file).touch(exist_ok=True)


print("Project Folders created successfully!!")