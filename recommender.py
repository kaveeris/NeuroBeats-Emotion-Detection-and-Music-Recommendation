# app/recommender.py
from typing import Dict, Any, List

# Reusable links (kept concise but high quality)
SPOT_HAPPY = "https://open.spotify.com/playlist/37i9dQZF1DXdPec7aLTmIc"
SPOT_CALM  = "https://open.spotify.com/playlist/5JgrCNuRqcIgXfiN3JTclm?si=f1ee12596b3448a5"
SPOT_FOCUS = "https://open.spotify.com/playlist/37i9dQZF1DX0YqJHUZrLcd?si=1bd1bf7441bd4c88"
SPOT_CHILL = "https://open.spotify.com/playlist/37i9dQZF1DXdvyc8RtGYdA"
SPOT_WARM  = "https://open.spotify.com/playlist/4vaz8Hqflr5epoKf2Si4YD?si=pn0hzzUUQw2DvW4FytEhvQ"
SPOT_FEEL  = "https://open.spotify.com/playlist/37i9dQZF1DX2sUQwD7tbmL"
SPOT_GROOV = "https://open.spotify.com/playlist/37i9dQZF1DWWEJ1AGAj9gS"

# Core map: emotion -> stress -> recommended music pack
# Each pack returns: genre, bpm_range, links (list), local (optional), why
MUSIC_MAP: Dict[str, Dict[str, Dict[str, Any]]] = {
    "joy": {
        "low": {
            "genre": "Upbeat Pop / Dance",
            "bpm_range": "110–130",
            "links": [SPOT_FEEL, SPOT_HAPPY],
            "local": "app/music/happy.mp3",
            "why": "Keep positive momentum with uplifting, high-energy tracks."
        },
        "medium": {
            "genre": "Indie Pop / Feel-Good",
            "bpm_range": "95–115",
            "links": [SPOT_FEEL],
            "local": "app/music/happy.mp3",
            "why": "Balanced energy to sustain joy without overstimulation."
        },
        "high": {
            "genre": "Chill Pop",
            "bpm_range": "80–100",
            "links": [SPOT_CALM],
            "local": "app/music/calm.mp3",
            "why": "Dial it down gently to reduce arousal while staying positive."
        },
    },

    "sadness": {
        "high": {
            "genre": "Lo-Fi / Soft Piano",
            "bpm_range": "60–80",
            "links": [SPOT_CALM, SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "Soothing textures validate and gently uplift low mood."
        },
        "medium": {
            "genre": "Acoustic Chill",
            "bpm_range": "70–90",
            "links": [SPOT_WARM],
            "local": "app/music/calm.mp3",
            "why": "Warm acoustic tones help regulation without spikes."
        },
        "low": {
            "genre": "Hopeful Indie",
            "bpm_range": "85–105",
            "links": [SPOT_HAPPY],
            "local": "app/music/happy.mp3",
            "why": "Introduce gentle uplift when sadness is lighter."
        },
    },

    "anger": {
        "high": {
            "genre": "Ambient / Downtempo",
            "bpm_range": "60–80",
            "links": [SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "De-escalate arousal with slow, non-percussive textures."
        },
        "medium": {
            "genre": "Chillhop",
            "bpm_range": "70–90",
            "links": [SPOT_CHILL],
            "local": "app/music/calm.mp3",
            "why": "Groove without aggression to channel energy safely."
        },
        "low": {
            "genre": "Indie / Groove",
            "bpm_range": "90–105",
            "links": [SPOT_FEEL],
            "local": "app/music/happy.mp3",
            "why": "Reintroduce rhythm after anger subsides."
        },
    },

    "fear": {
        "high": {
            "genre": "Meditative / Breathwork",
            "bpm_range": "Resting pace",
            "links": [SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "Minimal structures reduce anxiety cues and aid grounding."
        },
        "medium": {
            "genre": "Soft Classical",
            "bpm_range": "60–80",
            "links": [SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "Predictable phrasing supports safety signals."
        },
        "low": {
            "genre": "Lo-Fi Calm",
            "bpm_range": "70–85",
            "links": [SPOT_CALM],
            "local": "app/music/calm.mp3",
            "why": "Gentle beats while keeping arousal low."
        },
    },

    "love": {
        "low": {
            "genre": "Warm R&B / Soul",
            "bpm_range": "70–95",
            "links": [SPOT_WARM],
            "local": "app/music/happy.mp3",
            "why": "Warm timbres amplify connection and positive affect."
        },
        "medium": {
            "genre": "Dream Pop",
            "bpm_range": "70–95",
            "links": [SPOT_FEEL],
            "local": "app/music/happy.mp3",
            "why": "Floaty textures keep things relaxed and affectionate."
        },
        "high": {
            "genre": "Chill Electronic",
            "bpm_range": "85–105",
            "links": [SPOT_FEEL],
            "local": "app/music/happy.mp3",
            "why": "Channel high arousal into gentle movement."
        },
    },

    "surprise": {
        "medium": {
            "genre": "Feel-good Mix",
            "bpm_range": "95–115",
            "links": [SPOT_FEEL],
            "local": "app/music/happy.mp3",
            "why": "Keep curiosity playful with upbeat but not intense tracks."
        },
        "low": {
            "genre": "Chill Indie",
            "bpm_range": "85–100",
            "links": [SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "Gentle stabilization when surprise is mild."
        },
        "high": {
            "genre": "Chill Pop",
            "bpm_range": "90–110",
            "links": [SPOT_HAPPY],
            "local": "app/music/happy.mp3",
            "why": "Convert startle energy into positive anticipation."
        },
    },

    # NEW EMOTIONS (Option 1 – intelligently designed)
    "anxiety": {
        "high": {
            "genre": "Meditation / Drone",
            "bpm_range": "50–65",
            "links": [SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "Very steady textures reduce sympathetic activation."
        },
        "medium": {
            "genre": "Soft Classical",
            "bpm_range": "60–80",
            "links": [SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "Predictable phrasing and low dynamics support calm."
        },
        "low": {
            "genre": "Ambient / Breathwork",
            "bpm_range": "55–70",
            "links": [SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "Assist gentle grounding and slower breathing cadence."
        },
    },

    "depression": {
        "high": {
            "genre": "Lo-Fi Calm",
            "bpm_range": "60–80",
            "links": [SPOT_CALM],
            "local": "app/music/calm.mp3",
            "why": "Soft textures meet low energy without pressure to change."
        },
        "medium": {
            "genre": "Acoustic Chill",
            "bpm_range": "70–90",
            "links": [SPOT_WARM],
            "local": "app/music/calm.mp3",
            "why": "Warm acoustic tones encourage gentle engagement."
        },
        "low": {
            "genre": "Warm Indie",
            "bpm_range": "80–95",
            "links": [SPOT_HAPPY],
            "local": "app/music/happy.mp3",
            "why": "Light uplift when readiness for movement appears."
        },
    },

    "stress": {
        "high": {
            "genre": "Breath / Nature Ambient",
            "bpm_range": "55–70",
            "links": [SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "Down-shift arousal with non-rhythmic textures."
        },
        "medium": {
            "genre": "Chillhop Focus",
            "bpm_range": "70–90",
            "links": [SPOT_CHILL],
            "local": "app/music/calm.mp3",
            "why": "Stable groove supports task focus without spikes."
        },
        "low": {
            "genre": "Indie Uplift",
            "bpm_range": "90–105",
            "links": [SPOT_FEEL],
            "local": "app/music/happy.mp3",
            "why": "Bring back lightness once pressure releases."
        },
    },

    "calm": {
        "high": {
            "genre": "Dream Pop",
            "bpm_range": "75–95",
            "links": [SPOT_FEEL],
            "local": "app/music/calm.mp3",
            "why": "Keep calm while adding a hint of motion."
        },
        "medium": {
            "genre": "Chillhop",
            "bpm_range": "70–90",
            "links": [SPOT_CHILL],
            "local": "app/music/calm.mp3",
            "why": "Maintain relaxed alertness without urgency."
        },
        "low": {
            "genre": "Nature / Ambient",
            "bpm_range": "60–75",
            "links": [SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "Hold a serene baseline for reflection or rest."
        },
    },

    "tired": {
        "high": {
            "genre": "Feel-good Pop",
            "bpm_range": "95–115",
            "links": [SPOT_HAPPY],
            "local": "app/music/happy.mp3",
            "why": "Introduce energy without becoming harsh."
        },
        "medium": {
            "genre": "Lo-Fi Focus",
            "bpm_range": "70–90",
            "links": [SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "Work with fatigue through gentle, steady focus."
        },
        "low": {
            "genre": "Gentle Acoustic",
            "bpm_range": "70–90",
            "links": [SPOT_WARM],
            "local": "app/music/calm.mp3",
            "why": "Light warmth when rest is the priority."
        },
    },

    "boredom": {
        "high": {
            "genre": "House Pop",
            "bpm_range": "115–126",
            "links": [SPOT_HAPPY],
            "local": "app/music/happy.mp3",
            "why": "Add momentum and novelty to break monotony."
        },
        "medium": {
            "genre": "Indie Dance",
            "bpm_range": "100–120",
            "links": [SPOT_FEEL],
            "local": "app/music/happy.mp3",
            "why": "Playful energy to re-spark interest."
        },
        "low": {
            "genre": "Funk / Groove",
            "bpm_range": "95–115",
            "links": [SPOT_GROOV],
            "local": "app/music/happy.mp3",
            "why": "Invite movement and curiosity with groove."
        },
    },

    "loneliness": {
        "high": {
            "genre": "Uplifting Pop",
            "bpm_range": "95–115",
            "links": [SPOT_FEEL],
            "local": "app/music/happy.mp3",
            "why": "Add social color and a sense of togetherness."
        },
        "medium": {
            "genre": "Indie Folk",
            "bpm_range": "75–95",
            "links": [SPOT_WARM],
            "local": "app/music/calm.mp3",
            "why": "Human, intimate timbres for felt connection."
        },
        "low": {
            "genre": "Warm Piano",
            "bpm_range": "65–80",
            "links": [SPOT_CALM],
            "local": "app/music/calm.mp3",
            "why": "Soft closeness when energy is low."
        },
    },

    "hopeful": {
        "high": {
            "genre": "Anthemic Pop",
            "bpm_range": "110–125",
            "links": [SPOT_HAPPY],
            "local": "app/music/happy.mp3",
            "why": "Celebrate momentum with wider harmonies."
        },
        "medium": {
            "genre": "Indie Pop",
            "bpm_range": "90–110",
            "links": [SPOT_FEEL],
            "local": "app/music/happy.mp3",
            "why": "Bright but measured optimism."
        },
        "low": {
            "genre": "Dream Pop",
            "bpm_range": "80–100",
            "links": [SPOT_FEEL],
            "local": "app/music/calm.mp3",
            "why": "Hold the vibe softly while plans form."
        },
    },

    "frustration": {
        "high": {
            "genre": "Indie Groove",
            "bpm_range": "90–105",
            "links": [SPOT_FEEL],
            "local": "app/music/happy.mp3",
            "why": "Channel friction into rhythm and forward motion."
        },
        "medium": {
            "genre": "Downtempo",
            "bpm_range": "60–80",
            "links": [SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "Lower tempo decreases reactivity."
        },
        "low": {
            "genre": "Chillhop",
            "bpm_range": "70–90",
            "links": [SPOT_CHILL],
            "local": "app/music/calm.mp3",
            "why": "Groove + stability without spikes."
        },
    },

    "excitement": {
        "high": {
            "genre": "EDM / Pop",
            "bpm_range": "120–128",
            "links": [SPOT_HAPPY],
            "local": "app/music/happy.mp3",
            "why": "Ride the wave with structured, celebratory energy."
        },
        "medium": {
            "genre": "Feel-good Mix",
            "bpm_range": "95–115",
            "links": [SPOT_FEEL],
            "local": "app/music/happy.mp3",
            "why": "Keep joy present without tipping into overload."
        },
        "low": {
            "genre": "Chill Electronic",
            "bpm_range": "90–105",
            "links": [SPOT_FEEL],
            "local": "app/music/calm.mp3",
            "why": "Smooth edges while still sparkling."
        },
    },

    "confusion": {
        "high": {
            "genre": "Soft Electronic",
            "bpm_range": "80–100",
            "links": [SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "Gentle pulse supports information sorting."
        },
        "medium": {
            "genre": "Lo-Fi Focus",
            "bpm_range": "70–90",
            "links": [SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "Minimal distractions for clarity."
        },
        "low": {
            "genre": "Minimal Piano",
            "bpm_range": "60–80",
            "links": [SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "Clean harmonic space reduces cognitive load."
        },
    },

    "gratitude": {
        "high": {
            "genre": "Funky Pop",
            "bpm_range": "105–120",
            "links": [SPOT_HAPPY],
            "local": "app/music/happy.mp3",
            "why": "Celebrate with groove and brightness."
        },
        "medium": {
            "genre": "Acoustic Sunshine",
            "bpm_range": "85–105",
            "links": [SPOT_WARM],
            "local": "app/music/happy.mp3",
            "why": "Warm timbres mirror appreciation."
        },
        "low": {
            "genre": "Warm R&B / Soul",
            "bpm_range": "70–95",
            "links": [SPOT_WARM],
            "local": "app/music/happy.mp3",
            "why": "Sustained connection and warmth."
        },
    },

    "motivation": {
        "high": {
            "genre": "EDM Workout",
            "bpm_range": "125–132",
            "links": [SPOT_HAPPY],
            "local": "app/music/happy.mp3",
            "why": "Push phases with crisp, predictable drive."
        },
        "medium": {
            "genre": "Pop Motivation",
            "bpm_range": "105–125",
            "links": [SPOT_HAPPY],
            "local": "app/music/happy.mp3",
            "why": "Anthemic direction for long sessions."
        },
        "low": {
            "genre": "Groove / Indie",
            "bpm_range": "95–110",
            "links": [SPOT_FEEL],
            "local": "app/music/happy.mp3",
            "why": "Find momentum without forcing it."
        },
    },

    # Safe generic for any unknown/missing
    "neutral": {
        "low": {
            "genre": "Focus / Lo-Fi",
            "bpm_range": "70–90",
            "links": [SPOT_FOCUS],
            "local": "app/music/calm.mp3",
            "why": "Steady state that supports concentration."
        }
    },
}

def get_music_recommendation(emotion: str, stress: str) -> Dict[str, Any]:
    """
    Returns a dict: {genre, bpm_range, links, local?, why}
    Uses smart fallbacks if exact (emotion, stress) is missing.
    """
    e = (emotion or "").lower().strip()
    s = (stress or "").lower().strip()

    if e in MUSIC_MAP and s in MUSIC_MAP[e]:
        return MUSIC_MAP[e][s]

    # Try any bucket for that emotion
    if e in MUSIC_MAP:
        return next(iter(MUSIC_MAP[e].values()))

    # Try neutral
    if "neutral" in MUSIC_MAP:
        return next(iter(MUSIC_MAP["neutral"].values()))

    # Last-resort
    return {
        "genre": "Lo-Fi / Calm",
        "bpm_range": "70–90",
        "links": [SPOT_FOCUS],
        "local": "app/music/calm.mp3",
        "why": "Default calming selection to reduce arousal and support focus."
    }
