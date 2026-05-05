# Weather App

A Flask web application that fetches real-time weather data for any city using the [wttr.in](https://wttr.in) API — no API key required.

## Features

- Search weather by city name
- Current temperature in °C and °F
- Feels like temperature
- Weather condition description
- Today's max / min / avg temperature
- Humidity, pressure, visibility, cloud cover
- UV index and precipitation
- Wind speed and direction
- Sunrise, sunset, moonrise, moonset
- Moon phase and illumination
- Location details (region, country, coordinates)

## Project Structure

```
weather-app/
├── app.py               # Flask app + wttr.in API logic
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
├── NOTES.md             # Session notes
├── .gitignore
├── templates/
│   └── index.html       # Jinja2 template (search form + weather cards)
└── static/
    └── style.css        # Dark glassmorphism UI
```

## Setup & Run

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd weather-app
```

### 2. Create a virtual environment (optional but recommended)
```bash
python3 -m venv venv
source venv/bin/activate      # Linux / macOS
venv\Scripts\activate         # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
python app.py
```

Open your browser at **http://127.0.0.1:5000**

## API Used

| Provider | Endpoint | Auth |
|----------|----------|------|
| wttr.in  | `https://wttr.in/<CITY>?format=j1` | None |

## Data Fields Extracted

| Field | Source Key |
|-------|-----------|
| City / Region / Country | `nearest_area` |
| Temperature (°C / °F) | `current_condition.temp_C / temp_F` |
| Feels Like | `current_condition.FeelsLikeC / FeelsLikeF` |
| Description | `current_condition.weatherDesc` |
| Humidity | `current_condition.humidity` |
| Pressure | `current_condition.pressure` |
| Visibility | `current_condition.visibility` |
| Cloud Cover | `current_condition.cloudcover` |
| UV Index | `current_condition.uvIndex` |
| Wind Speed & Direction | `current_condition.windspeedKmph / winddir16Point` |
| Precipitation | `current_condition.precipMM` |
| Max / Min / Avg Temp | `weather[0].maxtempC / mintempC / avgtempC` |
| Sunrise / Sunset | `weather[0].astronomy` |
| Moon Phase & Illumination | `weather[0].astronomy` |

## Tech Stack

- **Backend:** Python 3, Flask
- **Frontend:** HTML5, CSS3 (Glassmorphism dark theme)
- **API:** wttr.in (free, no key needed)
- **Templating:** Jinja2

## License

MIT
