# api/schemas.py
from pydantic import BaseModel, Field

class PredictionRequest(BaseModel):
    # Demographics
    LIMIT_BAL: float = Field(..., description="Amount of given credit in NT dollars", example=50000.0)
    SEX: int = Field(..., description="1 = male, 2 = female", example=1)
    EDUCATION: int = Field(..., description="1 = grad school, 2 = university, 3 = high school, 4 = others", example=2)
    MARRIAGE: int = Field(..., description="1 = married, 2 = single, 3 = others", example=2)
    AGE: int = Field(..., description="Age in years", example=30)

    # Repayment Status (-2 to 8)
    PAY_0: int = Field(..., description="Repayment status in September, 2005", example=0, ge=-2, le=8)
    PAY_2: int = Field(..., description="Repayment status in August, 2005", example=0, ge=-2, le=8)
    PAY_3: int = Field(..., description="Repayment status in July, 2005", example=0, ge=-2, le=8)
    PAY_4: int = Field(..., description="Repayment status in June, 2005", example=0, ge=-2, le=8)
    PAY_5: int = Field(..., description="Repayment status in May, 2005", example=0, ge=-2, le=8)
    PAY_6: int = Field(..., description="Repayment status in April, 2005", example=0, ge=-2, le=8)

    # Bill Statements
    BILL_AMT1: float = Field(..., description="Amount of bill statement in September, 2005", example=1200.0)
    BILL_AMT2: float = Field(..., description="Amount of bill statement in August, 2005", example=0.0)
    BILL_AMT3: float = Field(..., description="Amount of bill statement in July, 2005", example=0.0)
    BILL_AMT4: float = Field(..., description="Amount of bill statement in June, 2005", example=0.0)
    BILL_AMT5: float = Field(..., description="Amount of bill statement in May, 2005", example=0.0)
    BILL_AMT6: float = Field(..., description="Amount of bill statement in April, 2005", example=0.0)

    # Previous Payments
    PAY_AMT1: float = Field(..., description="Amount paid in September, 2005", example=200.0)
    PAY_AMT2: float = Field(..., description="Amount paid in August, 2005", example=0.0)
    PAY_AMT3: float = Field(..., description="Amount paid in July, 2005", example=0.0)
    PAY_AMT4: float = Field(..., description="Amount paid in June, 2005", example=0.0)
    PAY_AMT5: float = Field(..., description="Amount paid in May, 2005", example=0.0)
    PAY_AMT6: float = Field(..., description="Amount paid in April, 2005", example=0.0)

    # Engineered Features (Calculated in frontend)
    AVG_BILL_AMT: float = Field(..., description="Average bill amount over 6 months", example=200.0)
    AVG_PAY_AMT: float = Field(..., description="Average payment amount over 6 months", example=33.33)
    PAY_RATIO: float = Field(..., description="Ratio of average payment to average bill", example=0.16)
    NUM_DELAYS: int = Field(..., description="Total count of months with payment delays", example=0)


class PredictionResponse(BaseModel):
    prediction: int = Field(..., description="Binary classification outcome: 1 for default, 0 for non-default")
    probability: float = Field(..., description="Raw risk probability calculated by model sigmoid layer")
    threshold: float = Field(..., description="Decision threshold boundary used for classification")

    class Config:
        json_schema_extra = {
            "example": {
                "prediction": 0,
                "probability": 0.1425,
                "threshold": 0.5
            }
        }