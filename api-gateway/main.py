from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import httpx
import asyncio
import logging

app = FastAPI()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextInput(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000)

MOOD_URL = "http://localhost:8001/analyze"
INSIGHT_URL = "http://localhost:8002/insights"
PLAYLIST_URL = "http://localhost:8003/playlist"


@app.get("/")
def health():
    return {"status": "api-gateway is alive 🚀"}


@app.post("/analyze")
async def analyze(input: TextInput):
    async with httpx.AsyncClient(timeout=5.0) as client:
        try:
            # STEP 1 — mood (must succeed)
            mood_res = await client.post(MOOD_URL, json={"text": input.text})
            mood_data = mood_res.json()

            mood = mood_data.get("mood")
            confidence = mood_data.get("confidence")

            if not mood:
                raise HTTPException(status_code=500, detail="Mood detection failed")

            # STEP 2 — parallel calls
            insight_task = client.post(
                INSIGHT_URL,
                json={"mood": mood, "text": input.text, "confidence": confidence}
            )

            playlist_task = client.post(
                PLAYLIST_URL,
                json={"mood": mood, "confidence": confidence}
            )

            insight_res, playlist_res = await asyncio.gather(
                insight_task,
                playlist_task,
                return_exceptions=True
            )

            # STEP 3 — safe extraction
            insights = None
            playlist = None

            if isinstance(insight_res, Exception):
                logger.error(f"Insight service failed: {insight_res}")
            else:
                insights = insight_res.json()

            if isinstance(playlist_res, Exception):
                logger.error(f"Playlist service failed: {playlist_res}")
            else:
                playlist = playlist_res.json()

            # STEP 4 — response
            return {
                "mood": mood,
                "confidence": confidence,
                "insights": insights,
                "playlist": playlist
            }

        except Exception as e:
            logger.error(f"Gateway error: {e}")
            raise HTTPException(status_code=500, detail="Gateway failure")