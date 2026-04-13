from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import random
import logging

app = FastAPI()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ------------------------
# PLAYLIST DATABASE
# ------------------------

playlists = {
    "joy": [
        {
            "playlist_id": "37i9dQZF1EIgG2NEOhqsD7",
            "genre": "feel good pop",
            "vibe": "uplifting and energetic",
            "description": "keeps your energy high and moving",
            "embed_url": "https://open.spotify.com/embed/playlist/37i9dQZF1EIgG2NEOhqsD7"
        }
    ],

    "sadness": [
        {
            "playlist_id": "25ZzkJkOuYir9kHr2CqwPQ",
            "genre": "melancholic indie",
            "vibe": "slow and reflective",
            "description": "lets you sit with the feeling before shifting it",
            "embed_url": "https://open.spotify.com/embed/playlist/25ZzkJkOuYir9kHr2CqwPQ"
        }
    ],

    "anger": [
        {
            "playlist_id": "1rxPW5NOclEZX9V1mxwd0i",
            "genre": "rap and rock",
            "vibe": "intense and powerful",
            "description": "helps release built-up energy safely",
            "embed_url": "https://open.spotify.com/embed/playlist/1rxPW5NOclEZX9V1mxwd0i"
        }
    ],

    "fear": [
        {
            "playlist_id": "37i9dQZF1EIfgYPpPEriFK",
            "genre": "ambient",
            "vibe": "calm and grounding",
            "description": "brings your system back to safety",
            "embed_url": "https://open.spotify.com/embed/playlist/37i9dQZF1EIfgYPpPEriFK"
        }
    ],

    "surprise": [
        {
            "playlist_id": "43bhlIJDvIA8e834qiljnU",
            "genre": "eclectic",
            "vibe": "unexpected and dynamic",
            "description": "mirrors the unpredictability of the moment",
            "embed_url": "https://open.spotify.com/embed/playlist/43bhlIJDvIA8e834qiljnU"
        }
    ],

    "love": [
        {
            "playlist_id": "0E4oCknVXU53DMhdl7DkZA",
            "genre": "romantic pop",
            "vibe": "warm and intimate",
            "description": "amplifies emotional connection",
            "embed_url": "https://open.spotify.com/embed/playlist/0E4oCknVXU53DMhdl7DkZA"
        }
    ]
}

# ------------------------
# INPUT MODEL
# ------------------------

class MoodInput(BaseModel):
    mood: str = Field(..., min_length=1)
    confidence: float | None = None


# ------------------------
# HEALTH CHECK
# ------------------------

@app.get("/")
def health():
    return {"status": "playlist-service is alive 🎵"}


# ------------------------
# MAIN ENDPOINT
# ------------------------

@app.post("/playlist")
def get_playlist(input: MoodInput):
    try:
        mood = input.mood.lower()

        if mood not in playlists:
            raise HTTPException(
                status_code=404,
                detail=f"No playlist found for mood: {mood}"
            )

        selected = random.choice(playlists[mood])

        # intensity tweak
        intensity_note = None
        if input.confidence is not None:
            if input.confidence > 0.8:
                intensity_note = "lean into this fully"
            elif input.confidence > 0.5:
                intensity_note = "let this play in the background"
            else:
                intensity_note = "keep this light"

        return {
            "mood": mood,
            "playlist": selected,
            "intensity_note": intensity_note,
            "next_step": "press play and just sit with it for a moment"
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Playlist service error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")