"""
Moodify — Emoji Mood to Music Suggester
========================================
Flask web app that:
1. Takes emoji input from user
2. Detects mood via emoji mapping
3. Searches iTunes API for matching songs (free, no auth needed)
4. Returns song suggestions with 30-sec previews + Apple Music links

Tech Stack:
- Flask       : Web framework
- iTunes API  : Free music search (no API key needed!)
- requests    : HTTP calls to iTunes API

Setup:
1. pip install -r requirements.txt
2. python app.py → open http://127.0.0.1:5000
"""

from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)


# ─── Mood Map ─────────────────────────────────────────────────────────────────
# Maps emojis → mood label → Spotify search query

MOOD_MAP = {
    # Happy / Excited
    "😊": ("happy",     "feel good happy upbeat"),
    "😄": ("happy",     "happy pop hits"),
    "😁": ("excited",   "party energy upbeat"),
    "🥳": ("excited",   "party celebration hits"),
    "😍": ("romantic",  "romantic love songs"),
    "🤩": ("excited",   "hype energetic songs"),
    "😆": ("happy",     "fun feel good songs"),

    # Sad / Emotional
    "😢": ("sad",       "sad emotional ballads"),
    "😭": ("heartbreak","heartbreak sad songs"),
    "😔": ("melancholy","melancholy indie songs"),
    "💔": ("heartbreak","heartbreak breakup songs"),
    "😞": ("sad",       "sad slow songs"),
    "🥺": ("emotional", "emotional touching songs"),

    # Angry / Frustrated
    "😠": ("angry",     "angry rock metal songs"),
    "😤": ("frustrated","frustrated aggressive rap"),
    "🤬": ("angry",     "rage metal hard rock"),
    "😡": ("angry",     "anger punk rock"),

    # Chill / Relaxed
    "😌": ("chill",     "chill lofi relaxing"),
    "🧘": ("calm",      "meditation calm peaceful"),
    "😴": ("sleepy",    "sleep ambient music"),
    "🌙": ("night",     "late night chill vibes"),
    "☕": ("cozy",      "cozy morning acoustic"),

    # Focused / Productive
    "💪": ("motivated", "workout motivation gym"),
    "🔥": ("hype",      "hype motivation songs"),
    "📚": ("focused",   "focus study concentration"),
    "💻": ("focused",   "lo-fi study beats"),
    "🎯": ("motivated", "motivation success songs"),

    # Romantic
    "❤️":  ("romantic", "romantic love songs"),
    "💕": ("love",      "love songs sweet"),
    "🌹": ("romantic",  "classic romantic songs"),

    # Nostalgic / Thoughtful
    "🌧️": ("rainy",    "rainy day indie folk"),
    "🤔": ("thoughtful","deep thinking indie"),
    "😶": ("empty",     "empty hollow ambient"),
    "🌊": ("calm",      "ocean waves ambient chill"),
}

MOOD_COLORS = {
    "happy":      "#FFD700",
    "excited":    "#FF6B35",
    "romantic":   "#FF69B4",
    "sad":        "#6B8DD6",
    "heartbreak": "#8B4A6B",
    "melancholy": "#708090",
    "emotional":  "#9B59B6",
    "angry":      "#E74C3C",
    "frustrated": "#E67E22",
    "chill":      "#1DB954",
    "calm":       "#5DADE2",
    "sleepy":     "#BDC3C7",
    "night":      "#2C3E50",
    "cozy":       "#D4856A",
    "motivated":  "#F39C12",
    "hype":       "#FF4500",
    "focused":    "#3498DB",
    "love":       "#FF1493",
    "rainy":      "#4A90D9",
    "thoughtful": "#8E44AD",
    "empty":      "#95A5A6",
}

MOOD_LABELS = {
    "happy":      "Happy & Uplifted 😊",
    "excited":    "Excited & Energetic 🎉",
    "romantic":   "Romantic & In Love 💕",
    "sad":        "Sad & Blue 😢",
    "heartbreak": "Heartbroken 💔",
    "melancholy": "Melancholic & Reflective 😔",
    "emotional":  "Emotional & Touched 🥺",
    "angry":      "Angry & Intense 😠",
    "frustrated": "Frustrated 😤",
    "chill":      "Chill & Relaxed 😌",
    "calm":       "Calm & Peaceful 🧘",
    "sleepy":     "Sleepy & Dreamy 😴",
    "night":      "Late Night Vibes 🌙",
    "cozy":       "Cozy & Warm ☕",
    "motivated":  "Motivated & Pumped 💪",
    "hype":       "Hyped & On Fire 🔥",
    "focused":    "Focused & Productive 💻",
    "love":       "In Love ❤️",
    "rainy":      "Rainy Day Feels 🌧️",
    "thoughtful": "Deep in Thought 🤔",
    "empty":      "Empty & Numb 😶",
}


# ─── Mood Detector ───────────────────────────────────────────────────────────

def detect_mood(emoji_input: str) -> tuple:
    """
    Detect mood from emoji string input.
    Returns (mood_label, search_query, color)
    """
    # Extract emojis from input
    for emoji, (mood, query) in MOOD_MAP.items():
        if emoji in emoji_input:
            color = MOOD_COLORS.get(mood, "#1DB954")
            return mood, query, color

    # Default fallback
    return "happy", "feel good songs", "#1DB954"


# ─── iTunes Search ───────────────────────────────────────────────────────────

def get_songs(query: str, limit: int = 6) -> list:
    """
    Search iTunes API for tracks matching a query.
    Completely free — no API key needed!
    Returns list of track dicts with name, artist, url, preview, image.
    """
    try:
        response = requests.get(
            "https://itunes.apple.com/search",
            params={
                "term"    : query,
                "media"   : "music",
                "entity"  : "song",
                "limit"   : limit
            },
            timeout=10
        )
        results = response.json().get("results", [])
        songs   = []

        for track in results:
            songs.append({
                "name"      : track.get("trackName", "Unknown"),
                "artist"    : track.get("artistName", "Unknown"),
                "album"     : track.get("collectionName", ""),
                "url"       : track.get("trackViewUrl", "#"),
                "preview"   : track.get("previewUrl", ""),
                "image"     : track.get("artworkUrl100", "").replace("100x100", "300x300"),
                "embed_url" : ""
            })

        return songs

    except Exception as e:
        print(f"iTunes API error: {e}")
        return []


# ─── Routes ──────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    moods = list(MOOD_MAP.keys())
    return render_template("index.html", emojis=moods)


@app.route("/suggest", methods=["POST"])
def suggest():
    data        = request.get_json()
    emoji_input = data.get("emoji", "😊")

    mood, query, color = detect_mood(emoji_input)
    songs              = get_songs(query)
    mood_label         = MOOD_LABELS.get(mood, mood.capitalize())

    return jsonify({
        "mood"       : mood,
        "mood_label" : mood_label,
        "color"      : color,
        "songs"      : songs,
        "query"      : query
    })


# ─── Run ─────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=True)
