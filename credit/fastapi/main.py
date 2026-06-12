# main.py
import torch
import numpy as np
import joblib  # Cleaner and safer for scikit-learn scalers than standard pickle
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException

# Import your centralized components
from api.models import MLP
from api.schemas import PredictionRequest, PredictionResponse
from api.config import MODEL_PATH, SCALER_PATH, DEFAULT_THRESHOLD

# Global containers for thread-safe production loading
model = None
scaler = None
INPUT_DIM = 27

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Production-grade startup and shutdown handling.
    Loads heavy artifacts once into memory before the API starts accepting traffic.
    """
    global model, scaler
    try:
        # 1. Load your trained PyTorch weights safely
        checkpoint = torch.load(MODEL_PATH, map_location='cpu')
        model = MLP(INPUT_DIM)
        
        # Check if saved as standard weights or full checkpoint dictionary
        if isinstance(checkpoint, dict) and 'model_state' in checkpoint:
            model.load_state_dict(checkpoint['model_state'])
        else:
            model.load_state_dict(checkpoint)
            
        model.eval()  # Dropouts/Batchnorms locked down for inference

        # 2. Load scaler
        scaler = joblib.load(SCALER_PATH)
        
        print(f"--> [SUCCESS] Artifacts loaded. Model dimensions verified: {INPUT_DIM}")
        yield
    except Exception as e:
        print(f"--> [CRITICAL ERROR] Failed to load server artifacts: {e}")
        raise e
    finally:
        # Clean up step on shutdown (if required)
        pass

# Initialize FastAPI with the lifespan orchestrator
app = FastAPI(title='Credit Card Default Prediction API', lifespan=lifespan)

@app.get('/')
def root():
    return {'message': 'Credit Card Default Prediction API is running'}

@app.get('/health')
def health():
    if model is None or scaler is None:
        raise HTTPException(status_code=503, detail="Model elements are uninitialized")
    return {'status': 'healthy', 'input_dim': INPUT_DIM}

@app.post('/predict', response_model=PredictionResponse)
def predict(data: PredictionRequest):
    if model is None or scaler is None:
        raise HTTPException(status_code=503, detail="Inference engine is currently unavailable")
        
    try:
        # Convert incoming pydantic payload neatly to an ordered numpy array
        features = np.array([[
            data.LIMIT_BAL, data.SEX, data.EDUCATION, data.MARRIAGE, data.AGE,
            data.PAY_0, data.PAY_2, data.PAY_3, data.PAY_4, data.PAY_5, data.PAY_6,
            data.BILL_AMT1, data.BILL_AMT2, data.BILL_AMT3,
            data.BILL_AMT4, data.BILL_AMT5, data.BILL_AMT6,
            data.PAY_AMT1, data.PAY_AMT2, data.PAY_AMT3,
            data.PAY_AMT4, data.PAY_AMT5, data.PAY_AMT6,
            data.AVG_BILL_AMT, data.AVG_PAY_AMT,
            data.PAY_RATIO, data.NUM_DELAYS
        ]], dtype=np.float32)

        # Apply transformation scaling matrices
        features_scaled = scaler.transform(features)
        tensor = torch.tensor(features_scaled, dtype=torch.float32)

        # Inference block
        with torch.no_grad():
            logit = model(tensor)
            prob  = torch.sigmoid(logit).item()

        # Classification decision boundary evaluation
        prediction = int(prob >= DEFAULT_THRESHOLD)

        return {
            'prediction': prediction,
            'probability': round(prob, 4),
            'threshold': DEFAULT_THRESHOLD
        }

    except Exception as e:
        # In actual production environments, you'd log the raw traceback to api.log
        raise HTTPException(status_code=500, detail=f"Inference error: {str(e)}")