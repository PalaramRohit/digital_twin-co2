# Digital Twin CO2 Project: Technical Documentation

## 1. Overview
This project is a digital twin platform for monitoring, simulating, and reducing CO2 emissions. It consists of a backend for data processing and simulation, and a dashboard frontend for visualization and user interaction.

---

## 2. Technical Stack

### Backend
- **Language:** Python 3.12
- **Framework:** Flask (for API endpoints)
- **Core Modules:**
  - `api.py`: Exposes RESTful APIs
  - `data_ingestion.py`: Handles data import (CSV, JSON)
  - `simulation_engine.py`: Runs CO2 emission simulations
  - `prediction_model.py`: Predicts future emissions
  - `interventions.py`: Models interventions to reduce emissions
  - `utils.py`: Shared utility functions

### Frontend (Dashboard)
- **Language:** Python
- **Framework:** Streamlit (for interactive dashboards)
- **Core Modules:**
  - `dashboard_app.py`: Main dashboard UI
  - `charts.py`: Visualization components
  - `auth.py`: Authentication logic
  - `db_utils.py`: Database helpers
  - `generate_comparison_pdf.py`: PDF report generation

### Database
- **Type:** Likely SQLite or PostgreSQL (based on `db_utils.py`)
- **Purpose:** Store sensor data, simulation results, user info

### Data
- **Sources:**
  - `sample_emissions.csv`: Example emissions data
  - `sensors_demo.json`: Example sensor readings

### Testing
- **Location:** `tests/`
- **Example:** `test_simulation.py` for simulation engine tests

---

## 3. API Endpoints (Sample)

- **GET /api/data**: Fetches latest sensor or emissions data
- **POST /api/simulate**: Runs a simulation with given parameters
- **POST /api/intervention**: Applies an intervention scenario
- **GET /api/predict**: Returns predicted emissions

> See `backend/api.py` for full endpoint details and usage.

---

## 4. Component Explanations

- **Backend**: Handles all data processing, simulation, and exposes APIs for the dashboard.
- **Dashboard**: Provides a user interface for data visualization, running simulations, and generating reports.
- **Database**: Stores persistent data for analysis and reporting.
- **Data Files**: Used for initial data loading and demo purposes.

---

## 5. Key Challenges & Solutions

- **Data Integration**: Handling multiple data formats (CSV, JSON) and ensuring data consistency.
  - *Solution*: Centralized ingestion module with validation.
- **Simulation Accuracy**: Modeling real-world CO2 emissions and interventions.
  - *Solution*: Iterative model development and validation with test data.
- **API Design**: Ensuring APIs are robust and easy to use for the dashboard.
  - *Solution*: RESTful design, clear input/output formats, error handling.
- **Scalability**: Preparing for larger datasets and more users.
  - *Solution*: Modular code, database indexing, and potential for cloud deployment.
- **Security**: User authentication and data protection.
  - *Solution*: Authentication module, secure API endpoints.

---

## 6. Deployment & Integration Notes

- **Local Development**: Run backend and dashboard separately (see respective README or main files).
- **API Integration**: Dashboard communicates with backend via HTTP APIs.
- **Testing**: Use scripts in `tests/` to validate core logic.
- **Dependencies**: See `requirements.txt` for all Python package requirements.

---

## 7. References
- `docs/problem_statement.md`: Project goals and requirements
- `docs/user_flow.md`: User journey and system flow
- `comparison_details.md`: Details on comparison logic and reporting

---

## 8. Future Improvements
- Add real-time data streaming
- Enhance prediction models with ML
- Expand intervention scenarios
- Improve UI/UX of dashboard

---

## 9. Recommended Real-Time API Sources for Map and Data

To upgrade the map and provide advanced, real-time information for all Indian capitals, use the following APIs:

### Traffic Data APIs
- **Google Maps Traffic API**  
  Real-time traffic conditions, congestion, and travel times.  
  https://developers.google.com/maps/documentation/traffic
- **TomTom Traffic API**  
  Real-time traffic flow, incidents, and congestion data.  
  https://developer.tomtom.com/traffic-api/traffic-api-documentation-traffic

### Air Quality & CO₂ Emission APIs
- **OpenAQ API**  
  Free, open-source air quality data (PM2.5, CO, NO₂, etc.) for many cities worldwide, including Indian capitals.  
  https://docs.openaq.org/
- **World Air Quality Index (WAQI) API**  
  Real-time AQI and pollutant data for global cities.  
  https://aqicn.org/api/
- **Breezometer API**  
  Real-time air quality, pollen, and pollutant data (free tier available).  
  https://docs.breezometer.com/api-documentation/air-quality-api/v2/
- **OpenWeatherMap Air Pollution API**  
  Provides current, forecast, and historical air pollution data.  
  https://openweathermap.org/api/air-pollution

### Carbon Emission Data
- **Carbon Interface API**  
  Provides carbon emission estimates for various activities (flights, vehicles, electricity, etc.).  
  https://www.carboninterface.com/docs/
- **Global Carbon Atlas**  
  Datasets for CO₂ emissions by country and city (not real-time, but useful for baselines).  
  https://www.globalcarbonatlas.org/

---

---

*Prepared: September 20, 2025*
