# SpaceXL - AI SpaceX Launch Intelligence Dashboard

SpaceXL is a futuristic, Python-only aerospace analytics dashboard built with Streamlit, Plotly, Pandas, and machine learning utilities. It turns the public SpaceX v4 API into a cinematic mission-control interface for launches, rockets, payloads, launchpads, telemetry simulation, AI-style insights, and predictive analytics.

## Features

- Multi-page Streamlit command-center application.
- SpaceX API integration with cached requests, pagination support, error handling, and offline fallback data.
- Mission Control overview with glowing KPI cards, live status simulation, and AI briefing.
- Launch analytics with cadence curves, success trends, outcome donut, heatmap, launch window analysis, and timeline explorer.
- Rocket intelligence with radar comparison, booster reuse analytics, recovery analysis, performance bubble charts, and Falcon 9 vs Falcon Heavy comparison.
- Mission success analytics with risk heatmaps, reliability curves, recovery success, and AI-style risk commentary.
- Payload and orbit intelligence with orbit distribution, mass analysis, treemap, deployment analytics, and orbit success signals.
- Launchpad intelligence with world maps, usage frequency, regional reliability, and weather impact simulation.
- Real-time space monitor with countdown simulation, telemetry radar, system alerts, gauges, and terminal-style logs.
- AI Insights Center with reliability analysis, orbit demand analysis, anomaly scoring, and downloadable briefing.
- Predictive analytics using Random Forest, optional XGBoost, and optional Prophet forecasting.
- Settings page for theme presets, cache management, filtering defaults, fullscreen guidance, and data export.

## Tech Stack

- Frontend: Streamlit
- Charts: Plotly, Plotly Express, Plotly Graph Objects
- Data: Pandas, NumPy, Requests
- ML: Scikit-learn, XGBoost, Prophet
- Maps: Plotly Geo, PyDeck-ready dependency
- UI: Custom CSS, glassmorphism panels, animated starfield, neon cards, terminal panels

## Project Structure

```text
project/
|-- app.py
|-- requirements.txt
|-- README.md
|-- assets/
|-- api/
|   `-- spacex_client.py
|-- pages/
|-- components/
|   `-- ui.py
|-- charts/
|-- models/
|-- utils/
|-- styles/
|-- animations/
|-- exports/
`-- config/
```

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
python -m streamlit run app.py
```

On Windows, this avoids `streamlit is not recognized` errors when the Python user Scripts directory is not on `PATH`.

## API Details

SpaceXL uses the public SpaceX v4 API:

- Base URL: `https://api.spacexdata.com/v4`
- Launches: `/launches/query`
- Rockets: `/rockets`
- Payloads: `/payloads`
- Launchpads: `/launchpads`
- Crew: `/crew`
- Capsules: `/capsules`
- Cores: `/cores`

Launches are fetched through the query endpoint with pagination. Responses are cached with Streamlit caching for performance. If the API is unreachable, the app loads a realistic fallback dataset so the interface remains usable.

## Architecture

The application separates responsibilities into clear modules:

- `api/`: external API synchronization and fallback data.
- `utils/`: normalization, metric generation, search, and shared page state.
- `charts/`: reusable Plotly chart factories with a consistent aerospace theme.
- `models/`: machine learning and forecasting helpers.
- `components/`: reusable Streamlit UI sections, KPI cards, terminal logs, and sidebar.
- `styles/`: global cinematic CSS theme.
- `animations/`: simulated telemetry and mission log generators.
- `pages/`: Streamlit multipage dashboard surfaces.

## Dashboard Screenshots

Add screenshots here after launching the dashboard:

- Mission Control Overview
- Real-Time Space Monitor
- AI Insights Center
- Predictive Analytics
- Launchpad Intelligence

## Notes

Prophet and XGBoost are optional at runtime. If unavailable, the app automatically falls back to Scikit-learn models while preserving the predictive analytics experience.
