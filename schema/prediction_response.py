from pydantic import BaseModel,Field
from typing import Annotated,Dict

class PredictionResponse(BaseModel):
    prediction: Annotated[str, Field(...,description="Predicted class of the insurance premium")] #prediction
    confidence: Annotated[float, Field(...,description="Confidence score of the prediction (0 to 1)")]
    probabilities: Annotated[Dict[str, float], Field(...,description="Probabilities for each class")]
