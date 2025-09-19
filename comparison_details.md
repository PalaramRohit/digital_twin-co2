# Problem Statement

**Digital Twin for CO₂ Capture in Urban Settings**

**Background:**  
With urbanization, cities face rising carbon emissions from traffic, industries, and households. Deploying carbon capture technologies requires simulation and planning for maximum efficiency.

**Challenge:**  
Design a digital twin of a city or urban neighborhood that simulates CO₂ generation, dispersion, and potential capture methods (e.g., roadside capture units, vertical gardens, biofilters). The twin should visualize hotspots and predict the impact of interventions.

**Expected Solution:**  
- Models emissions across transport, power, and industry.
- Tests different carbon capture interventions.
- Predicts impact on air quality and carbon reduction.
- Provides decision-support dashboards for planners.

---

# Tech Stack Used

- **Python**: Core programming language.
- **Streamlit**: For interactive web dashboard and UI.
- **Plotly**: For data visualization (charts, graphs).
- **Folium**: For advanced map visualizations (traffic, CO₂ hotspots).
- **NumPy & Pandas**: For data manipulation and simulation.
- **fpdf**: For PDF generation (optional).
- **FastAPI & Uvicorn**: For backend API (if needed).
- **pymongo**: For database integration (if needed).
- **streamlit-extras**: For enhanced UI components.

---

# Our Prototype: CO₂ Digital Twin Web Application

**Features Implemented:**
- Interactive dashboard showing CO₂ levels by zone, air quality, and system status.
- Map interface visualizing traffic hotspots and CO₂ dispersion using clusters and heatmaps.
- Simulation tool to test interventions (vertical gardens, capture units, biofilters) and see predicted CO₂ reduction.
- Layered map visualization with toggles for traffic and CO₂.
- Secure authentication and user navigation.
- Insights page explaining the application, its benefits, and use cases.

---

# Comparison: Problem Statement vs. Prototype

| Requirement from Problem Statement | How Our Prototype Addresses It |
|------------------------------------|-------------------------------|
| Models emissions across transport, power, and industry | Simulates CO₂ emissions from traffic; extensible for other sources |
| Tests different carbon capture interventions | Users can select and simulate vertical gardens, capture units, biofilters |
| Predicts impact on air quality and carbon reduction | Simulation results show predicted CO₂ reduction and air quality improvement |
| Provides decision-support dashboards for planners | Dashboard displays key metrics, trends, and system status for planners |
| Visualizes hotspots | Map shows traffic and CO₂ hotspots with clusters and heatmaps |
| Allows planning before implementation | Interventions can be tested digitally before real-world deployment |
| Secure and user-friendly | Authentication and intuitive navigation between dashboard, map, and insights |
| Extensible and future-ready | Architecture supports integration with sensors, IoT, and advanced analytics |

---

# Insights: Why Use This Application?

1. **CO₂ Hotspot Detection:** Instantly visualize areas with high carbon emissions.
2. **Traffic & Emission Analysis:** See how traffic affects air quality and CO₂ levels.
3. **Simulation of Interventions:** Test impact of solutions before real-world deployment.
4. **Decision Support:** Actionable insights for planners and agencies.
5. **Interactive Dashboard:** Monitor metrics and trends easily.
6. **Layered Map Visualization:** Toggle traffic clusters, CO₂ heatmaps, and interventions.
7. **Customizable Simulations:** Adjust parameters for your city’s needs.
8. **Educational Tool:** Learn about urban carbon dynamics.
9. **Scalable & Extensible:** Expand for more zones, sensors, analytics.
10. **Secure & Private:** Authentication for sensitive data.
11. **Future-Ready:** Integrates with IoT, AI, smart city platforms.
12. **Visual Impact Assessment:** See predicted effects of interventions.
13. **Real-Time & Historical Data:** Integrate sensor data for analysis.
14. **Engaging Visualizations:** For experts and the public.
15. **Data-Driven Policy Making:** Supports evidence-based decisions.

---

# What to Expect

- Comprehensive monitoring of urban CO₂ and air quality.
- Simulation tools to plan and optimize carbon capture strategies.
- Clear, actionable insights for sustainable city development.
- Easy navigation between dashboard, map, and insights pages.
- Ability to test and compare interventions digitally before implementation.

---

# Sources for Integrating Real-Time CO₂ Data (RealBot Integration)

Below are some sources and APIs you can use to integrate real-time CO₂ sensor data or "RealBot" data into your digital twin application:

1. **OpenAQ API**  
   - Global air quality data from government and research-grade sensors.  
   - [https://docs.openaq.org/](https://docs.openaq.org/)

2. **World Air Quality Index (WAQI) API**  
   - Real-time air quality and CO₂ data from thousands of stations worldwide.  
   - [https://aqicn.org/api/](https://aqicn.org/api/)

3. **Breezometer API**  
   - Real-time air quality, CO₂, and pollutant data for any location.  
   - [https://docs.breezometer.com/api-documentation/](https://docs.breezometer.com/api-documentation/)

4. **PurpleAir API**  
   - Community-driven sensor network for real-time particulate and CO₂ data.  
   - [https://api.purpleair.com/](https://api.purpleair.com/)

5. **Sensor.Community API**  
   - Open sensor network for air quality and CO₂ data.  
   - [https://sensor.community/en/docs/](https://sensor.community/en/docs/)

6. **Local IoT Devices**  
   - Integrate with MQTT brokers or REST APIs from your own deployed CO₂ sensors (e.g., Arduino, Raspberry Pi, ESP32).

7. **Google Environmental Data APIs**  
   - Various environmental datasets, including air quality and CO₂.  
   - [https://developers.google.com/public-data/docs/environmental](https://developers.google.com/public-data/docs/environmental)

8. **OpenWeatherMap Air Pollution API**  
   - Real-time air pollution and CO₂ data for cities worldwide.  
   - [https://openweathermap.org/api/air-pollution](https://openweathermap.org/api/air-pollution)

9. **EPA AirData API (USA)**  
   - Official US government air quality and CO₂ data.  
   - [https://www.epa.gov/outdoor-air-quality-data](https://www.epa.gov/outdoor-air-quality-data)

10. **Custom REST API Endpoints**  
    - Build your own API to stream data from RealBot or other sensor platforms.

---

**Integration Tips:**
- Use Python libraries like `requests`, `aiohttp`, or `pymongo` to fetch and process data.
- For MQTT, use the `paho-mqtt` Python package.
- Store and visualize incoming data in your Streamlit dashboard and maps.

**Example Integration (Python):**
```python
import requests

response = requests.get("https://api.openaq.org/v2/latest?city=Bangalore")
data = response.json()
# Parse and use 'data' in your dashboard
```

---

**Next Steps:**
- Choose a source/API based on your region and sensor availability.
- Register for API keys if required.
- Integrate the data fetching logic into your Streamlit app for real-time updates.
