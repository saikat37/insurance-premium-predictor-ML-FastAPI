from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
from schema.prediction_response import PredictionResponse
from models.predict import predit_premium,model_version,model

app=FastAPI()

@app.get("/")
def home():
    return {"message":"This is insurance premium prediction api"}

@app.get("/health")
def healthcheck():
    return{
        "status":"ok",
        "model_version":model_version,
        "model_loaded":model is not None
    }
@app.post("/predict",response_model=PredictionResponse)
def predict(userinput:UserInput):
    data = {
        'bmi': userinput.bmi,
        'age_group': userinput.age_group,
        'lifestyle_risk': userinput.lifestyle_risk,
        'city_tier': userinput.city_tier,
        'income_lpa': userinput.income_lpa,
        'occupation': userinput.occupation
    }

    try:
        predictions = predit_premium(data)
        return JSONResponse(status_code=200,content={"response":predictions})
    except Exception as e:
        return JSONResponse(status_code=500, content=str(e))
        