import os
from pathlib import Path
import logging

logging .basicConfig(level=logging.INFO)

project_name="mlproject"

list_of_files=[
    f"srs/{project_name}/__init__.py",
    f"srs/{project_name}/components/__init__.py",
    f"srs/{project_name}/components/data_ingestion.py",
    f"srs/{project_name}/components/data_transformation.py",
    f"srs/{project_name}/components/.py",
    f"srs/{project_name}/components/data_trainer.py",
    f"srs/{project_name}/components/data_monitering.py",
    f"srs/{project_name}/pipeline/training_pipeline.py",
    f"srs/{project_name}/pipeline/prediction_pipeline.py",
    f"srs/{project_name}/exception.py",
    f"srs/{project_name}/logger.py",
    f"srs/{project_name}/utils.py",
    "app.py",
    "Dockerfile",
    "requirements.txt",
    "setup.py"
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir,filename = os.path.split(filepath)
    
    if filedir !="":
        os.makedirs(filedir,exist_ok=True)
        logging.info(f"Creating directory:{filedir} for the file {filename}")
        
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath,'w') as f:
            pass
            logging.info(f"Creating emty file: {filepath}")
            
    else:
        logging.info(f"{filename} is already exists")            