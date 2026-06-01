# 💌 Date Invitation App

A romantic Flask web app that asks the big question — and escapes from "No".

## Setup

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Add your Telegram credentials**
   ```bash
   cp .env.example .env
   # Then edit .env with your BOT_TOKEN_CONTACT and CHAT_ID_CONTACT
   ```

3. **Place your `notifier.py`** in the same folder as `app.py`

4. **Run the app**
   ```bash
   python app.py
   ```

5. Open [http://localhost:5000](http://localhost:5000) and send it to your special someone 🌹

## Project structure

```
date_invitation/
├── app.py                     # Flask routes & logic
├── notifier.py                # Your Telegram notifier (you provide this)
├── requirements.txt
├── .env                       # Your secrets (not committed)
├── .env.example
└── templates/
    ├── base.html              # Shared layout, CSS, floating hearts
    ├── page1.html             # Will you go on a date? (escaping No button)
    ├── page2.html             # I knew you'd say YES
    ├── page3.html             # Activity selection (3×2 grid)
    ├── page4_restaurant.html  # Food type (3×2 grid)
    ├── page4_cinema.html      # Movie genre (3×2 grid)
    ├── page4_museum.html      # Museum field
    └── page5.html             # Final message + Telegram notification
```

## Flow

```
/ → /yes → /activity → (restaurant) → /restaurant → /final
                     → (cinema)     → /cinema     → /final
                     → (museum)     → /museum      → /final
                     → (walk / ice-skating / other)→ /final
```
