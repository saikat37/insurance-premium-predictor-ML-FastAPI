import pickle
import pandas as pd

# import the ml model
with open('models/model.pkl', 'rb') as f:
    model = pickle.load(f)

model_version = "1.0.0"

# Get class labels from model (important for matching probabilities to class names)
class_labels = model.classes_.tolist()

def predit_premium(user_input:dict):
    df=pd.DataFrame([user_input])

    #predict the class 
    prediction = model.predict(df)[0]

    #predict the probabilities
    probabilities = model.predict_proba(df)[0]
    
    # Create mapping: {class_name: probability}
    class_probs = dict(zip(class_labels, map(lambda p: round(p, 4), probabilities)))

    return {
        "prediction": prediction,
        "confidence": round(max(probabilities), 4),
        "probabilities": class_probs,
    }
