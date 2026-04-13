from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from transformers import pipeline
import logging

app = FastAPI()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

classifier = None


# Proper startup event
@app.on_event("startup")
def load_model():
    global classifier
    try:
        logger.info("Loading emotion model...")
        classifier = pipeline(
            "text-classification",
            model="bhadresh-savani/distilbert-base-uncased-emotion",
            top_k=None
        )
        logger.info("Model loaded successfully")
    except Exception as e:
        logger.error(f"Model failed to load: {e}")
        classifier = None


class TextInput(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000)


@app.get("/")
def health():
    return {"status": "mood-analyzer is alive 🧠"}


@app.post("/analyze")
def analyze(input: TextInput):
    if classifier is None:
        raise HTTPException(status_code=503, detail="Model not available")

    try:
        results = classifier(input.text)

        if not results or not isinstance(results, list) or not results[0]:
            raise ValueError("Invalid model output")

        scores = results[0]
        top = max(scores, key=lambda x: x.get('score', 0))

        return {
            "mood": top.get("label"),
            "confidence": round(top.get("score", 0), 3),
            "all_scores": scores
        }

    except Exception as e:
        logger.error(f"Inference error: {e}")
        raise HTTPException(status_code=500, detail="Inference failed")