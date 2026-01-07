# Insurance Premium Predictor

Predict insurance premium class and probabilities from user features using a FastAPI model-backed service.

**Repository**: A small FastAPI app that exposes a `/predict` endpoint to estimate insurance premium risk based on user inputs (age, BMI, lifestyle, city tier, income, occupation).

**Docker image**: The project is available as a published Docker image: https://hub.docker.com/repository/docker/inferflux/insurance-premium-api/

**Quick Links**
- **API root**: `/`
- **Health**: `/health`
- **Predict**: `/predict` (POST)

**Project Structure (high level)**
- `app.py`: FastAPI application and routes.
- `models/predict.py`: Model loading and prediction helper.
- `schema/user_input.py`: Pydantic model for request validation and computed features.
- `schema/prediction_response.py`: Pydantic response model.
- `requirements.txt`, `Dockerfile` and helper configs under `configs/`.

**Requirements**
- Python 3.9+ (see `pyproject.toml` / `requirements.txt`)
- Install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**Run Locally**
- Start the API with Uvicorn:

```bash
pip install uvicorn
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

Access the automatic docs at `http://localhost:8000/docs`.

**Run with the published Docker image**
- Pull the published image:

```bash
docker pull inferflux/insurance-premium-api:latest
```

- Example run (maps container port 80 to host port 8000). Adjust port mapping if the image exposes a different port:

```bash
docker run -p 8000:80 inferflux/insurance-premium-api:latest
```

See the image page for details: https://hub.docker.com/repository/docker/inferflux/insurance-premium-api/

**API: Predict**
POST `/predict` accepts a JSON body matching `schema/user_input.py`. Example request:

```json
{
	"age": 35,
	"weight": 75.2,
	"height": 1.75,
	"income_lpa": 12.5,
	"smoker": false,
	"city": "Kolkata",
	"occupation": "private_job"
}
```

Example curl:

```bash
curl -X POST "http://localhost:8000/predict" \
	-H "Content-Type: application/json" \
	-d '{"age":35,"weight":75.2,"height":1.75,"income_lpa":12.5,"smoker":false,"city":"Kolkata","occupation":"private_job"}'
```

Response (example) follows `schema/prediction_response.py`:

```json
{
	"prediction": "low",
	"confidence": 0.86,
	"probabilities": {"low": 0.86, "medium": 0.10, "high": 0.04}
}
```

**Health check**
GET `/health` returns basic status and whether the model loaded.

**Frontend**
- A Streamlit-based frontend is included to interact with the API.
- Users can input their details (age, weight, height, income, etc.) through a simple form.
- The frontend sends the data to the `/predict` endpoint and displays the prediction, confidence score, and class probabilities.
- To run the frontend:

```bash
pip install streamlit requests
streamlit run frontend.py
```

- Access the frontend at `http://localhost:8501` (default Streamlit port).