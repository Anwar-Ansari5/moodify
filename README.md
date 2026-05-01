# 🎵 Moodify — Music for Your Mood

A Flask web app that detects your mood from emojis and suggests matching Spotify songs with auto-play support.

---

## 🗂️ Project Structure

```
moodify/
├── app.py               # Flask backend + mood detection + Spotify API
├── requirements.txt
├── .env.example         # Rename to .env and add credentials
├── .gitignore
└── templates/
    └── index.html       # Frontend UI
```

---

## ⚙️ Setup

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/moodify
cd moodify

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up credentials
cp .env.example .env
# Fill in your Spotify Client ID and Secret

# 4. Run
python app.py
# Open http://localhost:5000
```

---

## 🔑 Spotify API Credentials (Free)

1. Go to [developer.spotify.com/dashboard](https://developer.spotify.com/dashboard)
2. Log in with your Spotify account
3. Click **Create App**
4. Name: `Moodify` | Redirect URI: `http://localhost:5000`
5. Copy **Client ID** and **Client Secret**
6. Paste into `.env`

---

## 🎭 Supported Moods & Emojis

| Emoji | Mood | Songs Genre |
|-------|------|-------------|
| 😊 😄 | Happy | Feel-good pop |
| 🥳 🤩 | Excited | Party & hype |
| 😢 😭 | Sad | Emotional ballads |
| 💔 | Heartbreak | Breakup songs |
| 😠 🤬 | Angry | Rock & metal |
| 😌 🧘 | Chill | Lo-fi & ambient |
| 💪 🔥 | Motivated | Workout & gym |
| 📚 💻 | Focused | Study beats |
| ❤️ 💕 | Romantic | Love songs |
| 🌧️ | Rainy | Indie folk |

---

## 🧠 Key Concepts Used

| Concept | Where |
|---------|-------|
| Flask routing | `app.py` — `/` and `/suggest` endpoints |
| Spotipy (Spotify API) | Track search with `sp.search()` |
| Emoji → mood mapping | `MOOD_MAP` dictionary |
| Jinja2 templating | `index.html` with `{{ emojis }}` |
| Fetch API (JS) | Async POST to `/suggest` |
| Spotify embed player | `iframe` with `open.spotify.com/embed` |
| `python-dotenv` | Secure credential management |

---

## 📌 Resume Bullet Points

- Built a mood-based music recommender using **Flask**, **Spotipy**, and the **Spotify Web API**
- Implemented emoji-to-mood detection with 30+ emoji mappings and dynamic song search
- Integrated **Spotify embed player** for in-browser auto-play alongside direct Spotify links
- Designed a responsive dark-themed UI with real-time async fetch and dynamic rendering
