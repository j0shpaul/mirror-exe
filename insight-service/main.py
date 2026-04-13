from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import random
import logging

app = FastAPI()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ------------------------
# CORE INSIGHT DATA
# ------------------------

insights = {
    "sadness": {
        "what_it_means": "Sadness is your mind processing loss, disappointment or unmet expectations. It signals that something you care about deeply has been affected.",
        "pros": [
            "Increases empathy and compassion",
            "Encourages self-reflection and growth",
            "Motivates meaningful change",
            "Allows emotional release"
        ],
        "cons": [
            "Can lead to isolation",
            "Drains energy and motivation",
            "May distort perception",
            "Can spiral if ignored"
        ],
        "how_to_cope": [
            "Talk to someone you trust",
            "Journal your thoughts",
            "Allow yourself to feel it fully",
            "Take a slow walk",
            "Start with matching music, then uplift gradually"
        ],
        "seek_help_if": "It lasts more than 2 weeks or affects daily life"
    },

    "joy": {
        "what_it_means": "Joy is your brain rewarding you for something meaningful, positive, or fulfilling.",
        "pros": [
            "Boosts health",
            "Strengthens relationships",
            "Improves creativity",
            "Builds positive memory"
        ],
        "cons": [
            "Can cause impulsive decisions",
            "May ignore risks",
            "Temporary nature"
        ],
        "how_to_cope": [
            "Share it with others",
            "Capture the moment",
            "Use the energy productively",
            "Practice gratitude"
        ],
        "seek_help_if": "It feels uncontrollable or leads to crashes"
    },

    "anger": {
        "what_it_means": "Anger signals that a boundary has been crossed or something feels unjust.",
        "pros": [
            "Highlights boundaries",
            "Drives action",
            "Creates change",
            "Gives energy"
        ],
        "cons": [
            "Damages relationships",
            "Impairs judgment",
            "Raises stress levels"
        ],
        "how_to_cope": [
            "Step away before reacting",
            "Do physical activity",
            "Write it out (don’t send it)",
            "Breathe slowly",
            "Find the root cause"
        ],
        "seek_help_if": "It feels uncontrollable or leads to harm"
    },

    "fear": {
        "what_it_means": "Fear is your brain trying to protect you from perceived danger.",
        "pros": [
            "Keeps you safe",
            "Improves reaction time",
            "Encourages preparation"
        ],
        "cons": [
            "Can be paralyzing",
            "Often irrational",
            "Limits growth"
        ],
        "how_to_cope": [
            "Name the fear clearly",
            "Break it into small steps",
            "Reality-check worst case",
            "Use breathing techniques"
        ],
        "seek_help_if": "It prevents normal functioning"
    },

    "surprise": {
        "what_it_means": "Surprise is your brain adjusting to something unexpected.",
        "pros": [
            "Increases adaptability",
            "Creates memorable moments"
        ],
        "cons": [
            "Can cause anxiety",
            "Leads to impulsive reactions"
        ],
        "how_to_cope": [
            "Pause before reacting",
            "Reframe the situation",
            "Talk it through"
        ],
        "seek_help_if": "Reactions are extreme or overwhelming"
    },

    "love": {
        "what_it_means": "Love is deep emotional connection and attachment.",
        "pros": [
            "Creates meaning",
            "Reduces stress",
            "Strengthens bonds"
        ],
        "cons": [
            "Creates vulnerability",
            "Can lead to dependency",
            "Pain if lost"
        ],
        "how_to_cope": [
            "Communicate openly",
            "Set boundaries",
            "Maintain self-identity"
        ],
        "seek_help_if": "It becomes obsessive or harmful"
    }
}

# ------------------------
# DYNAMIC ADDITIONS
# ------------------------

extra_lines = {
    "sadness": [
        "this feeling often moves quietly beneath everything else",
        "something inside you is asking to be understood"
    ],
    "joy": [
        "this is a moment worth noticing",
        "your mind is open and expansive right now"
    ],
    "anger": [
        "this might be pointing to something that matters deeply to you",
        "there is usually something underneath anger"
    ],
    "fear": [
        "your brain is trying to protect you, even if it's overreacting",
        "this feeling is often louder than the actual threat"
    ],
    "love": [
        "this is one of the most powerful human experiences",
        "connection like this shapes who we are"
    ]
}

# ------------------------
# INPUT MODEL
# ------------------------

class MoodInput(BaseModel):
    mood: str = Field(..., min_length=1)
    text: str = Field(..., min_length=1, max_length=1000)
    confidence: float | None = None


# ------------------------
# HEALTH CHECK
# ------------------------

@app.get("/")
def health():
    return {"status": "insight-service is alive 🧠"}


# ------------------------
# MAIN ENDPOINT
# ------------------------

@app.post("/insights")
def get_insights(input: MoodInput):
    try:
        mood = input.mood.lower()

        if mood not in insights:
            raise HTTPException(
                status_code=404,
                detail=f"No insights found for mood: {mood}"
            )

        base = insights[mood]

        # intensity logic
        intensity_note = None
        if input.confidence is not None:
            if input.confidence > 0.8:
                intensity_note = "this emotion feels strong"
            elif input.confidence > 0.5:
                intensity_note = "this emotion is present but balanced"
            else:
                intensity_note = "this emotion seems mild"

        response = {
            "mood": mood,
            "reflection": f"You said: \"{input.text[:120]}\"",
            "intensity": intensity_note,
            "extra": random.choice(extra_lines.get(mood, [""])),
            "insight": base,
            "next_step": "take a breath. read this slowly."
        }

        return response

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Insight service error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")