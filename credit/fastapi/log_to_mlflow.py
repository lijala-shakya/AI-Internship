# log_to_mlflow.py
import mlflow
from api.config import MODEL_PATH

# Set up the experiment name
mlflow.set_experiment("Credit_Card_Default_MLP")

with mlflow.start_run(run_name="Colab_Final_Training_Run"):
    # 1. Manually log the metrics you achieved in Colab
    mlflow.log_param("input_dim", 27)
    mlflow.log_param("learning_rate", 0.001)
    mlflow.log_param("optimizer", "Adam")
    
    # Put the actual accuracy/F1 score numbers you got from Colab here:
    mlflow.log_metric("accuracy", 0.8245) 
    mlflow.log_metric("f1_score", 0.7812)
    
    # 2. Log your local copy of the model file as the artifact
    mlflow.log_artifact(str(MODEL_PATH))

print("Successfully generated local MLflow logs from your Colab metrics!")