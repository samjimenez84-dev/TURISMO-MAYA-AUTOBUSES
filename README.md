# control_autobuses

Minimal Flask app scaffold for the provided project structure.

Setup (Windows):

```powershell
py -3 -m pip install -r requirements.txt
py -3 app.py
```

The app exposes these routes:
- `/` → login
- `/vender` → vender
- `/arqueo` → arqueo
- `/admin` → admin

You can set `SECRET_KEY` or `DATABASE_URL` via environment variables before running.
