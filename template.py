from pathlib import Path

list_of_files = [
    ".github/workflows/cicd.yml",
    "data/raw/",
    "data/processed/",
    "data/external/",
    "notebooks/exploration.ipynb",
    "src/__init__.py",
    "src/data/__init__.py",
    "src/data/load_data.py",
    "src/data/preprocess.py",
    "src/features/feature_engineering.py",
    "src/models/__init__.py",
    "src/models/train.py",
    "src/models/predict.py",
    "src/models/evaluate.py",
    "src/pipelines/__init__.py",
    "src/pipelines/training_pipeline.py",
    "src/utils/__init__.py",
    "src/utils/helpers.py",
    "src/utils/logger.py",
    "app/__init__.py",
    "app/app.py",
    "app/templates/index.html",
    "app/templates/result.html",
    "app/static/images/",
    "app/static/css/style.css",
    "app/static/js/script.js",
    "app/model/",
    "dvc.yaml",
    "params.yaml",
    "tests/test_model.py",
    "requirements.txt",
    "Dockerfile",
    "docker-compose.yaml",
    "setup.py",
    "README.md",
]
list_of_dot_files = [
    ".env",
    ".gitignore",
]
def main():
    
    for file in list_of_files:
        file_path = Path(file)
        
        if not file_path.exists():    
            
            if file_path.suffix:
                file_path.parent.mkdir(parents=True, exist_ok=True)
                file_path.touch()
                print(f"Creating file: {file_path}")
            else:
                print(f"Creating directory: {file_path}")
                file_path.mkdir(parents=True, exist_ok=True)
                print(f"Directory created: {file_path}")
        else:
            print(f"File already exists: {file_path}")
    for dot_file in list_of_dot_files:
        dot_file_path = Path(dot_file)
        
        if not dot_file_path.exists():
            dot_file_path.touch()
            print(f"Creating file: {dot_file_path}")
        else:
            print(f"File already exists: {dot_file_path}")
        
        
    
if __name__ == "__main__":
    main()