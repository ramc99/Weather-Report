# Session Notes

## Project: Weather App (Flask + wttr.in)
**Date:** 2026-05-05  
**Stack:** Python 3, Flask, requests, Jinja2, CSS3

---

## What Was Built

A Flask weather app that queries `https://wttr.in/<CITY>?format=j1` and renders a detailed weather dashboard with no API key required.

---

## Files Created

| File | Purpose |
|------|---------|
| `app.py` | Flask app — single route (GET/POST), calls wttr.in, passes data to template |
| `templates/index.html` | Jinja2 template — search form, 4 grouped card sections |
| `static/style.css` | Dark glassmorphism UI, responsive grid layout |
| `requirements.txt` | `flask>=3.0.0`, `requests>=2.31.0` |
| `.gitignore` | Excludes `__pycache__`, `.env`, `venv/` |
| `README.md` | Full project documentation |
| `NOTES.md` | This file |

---

## API Response Structure (wttr.in `?format=j1`)

```
root
├── nearest_area[0]
│   ├── areaName[0].value       → City name
│   ├── region[0].value         → State / region
│   ├── country[0].value        → Country
│   ├── latitude, longitude     → Coordinates
│   └── population              → City population
│
├── current_condition[0]
│   ├── temp_C / temp_F         → Current temperature
│   ├── FeelsLikeC / FeelsLikeF → Feels like
│   ├── weatherDesc[0].value    → Condition text
│   ├── humidity                → %
│   ├── pressure                → hPa
│   ├── visibility              → km
│   ├── cloudcover              → %
│   ├── uvIndex                 → 0–11+
│   ├── precipMM                → mm
│   ├── windspeedKmph / windspeedMiles
│   ├── winddir16Point          → e.g. N, NE, SW
│   ├── winddirDegree           → 0–360
│   └── localObsDateTime        → Observation timestamp
│
└── weather[0]  (today's forecast)
    ├── maxtempC / mintempC / avgtempC
    ├── maxtempF / mintempF / avgtempF
    ├── sunHour
    ├── uvIndex
    └── astronomy[0]
        ├── sunrise / sunset
        ├── moonrise / moonset
        ├── moon_phase
        └── moon_illumination
```

---

## UI Sections

1. **Header Card** — location info + main temperature
2. **Today's Forecast** — max/min/avg temp, sun hours, UV, precipitation
3. **Atmosphere** — humidity, pressure, visibility, cloud cover, UV index
4. **Wind** — speed (km/h + mph), direction + degrees
5. **Astronomy** — sunrise, sunset, moonrise, moonset, moon phase, illumination

---

## How to Run

```bash
pip install -r requirements.txt
python app.py
# → http://127.0.0.1:5000
```

---

## Notes & Decisions

- Used `raise_for_status()` so invalid city names trigger an `HTTPError`, caught and shown as a friendly error message.
- No API key, no `.env` file needed — wttr.in is fully public.
- Fahrenheit values included alongside Celsius for international users.
- CSS uses `backdrop-filter: blur` (glassmorphism) — works on all modern browsers.
- `auto-fill` grid with `minmax(160px, 1fr)` makes the layout responsive without media queries (one breakpoint added for the header card).
