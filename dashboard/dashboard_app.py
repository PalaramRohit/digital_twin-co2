import streamlit.components.v1 as components
import streamlit as st
import plotly.express as px
from datetime import datetime

import pandas as pd
# --- MongoDB integration ---
from pymongo import MongoClient
import datetime

# Connect to MongoDB (update URI as needed)
client = MongoClient('mongodb://localhost:27017/')
db = client['digitaltwin']
collection = db['user_queries']

# --- Config import for API keys ---
from config import TOMTOM_API_KEY
import requests

# --- Auth imports ---
from auth import show_login_page, show_signup_page


tab_labels = ["Dashboard", "Map", "Insights"]
selected_tab = st.sidebar.radio("Navigation", tab_labels)

# --- Authentication logic ---
if 'authenticated' not in st.session_state:
    st.session_state['authenticated'] = False
if 'show_signup' not in st.session_state:
    st.session_state['show_signup'] = False
if 'username' not in st.session_state:
    st.session_state['username'] = ''

if not st.session_state['authenticated']:
    if st.session_state['show_signup']:
        show_signup_page()
    else:
        show_login_page()
    st.stop()

# --- Logout button ---
with st.sidebar:
    if st.button('Logout'):
        st.session_state['authenticated'] = False
        st.session_state['username'] = ''
        st.session_state['show_signup'] = False
        st.rerun()

# --- Botpress Webchat Integration ---
import streamlit.components.v1 as components
st.sidebar.markdown('---')
st.sidebar.markdown('**🤖 Urban CO₂ Bot**')
components.html(
    '''
    <iframe
        src="https://cdn.botpress.cloud/webchat/v3.2/shareable.html?configUrl=https://files.bpcontent.cloud/2025/09/20/01/20250920014924-OVAC6RUZ.json"
        width="100%" height="430" style="border:none; min-width:320px; min-height:430px;"
        allow="clipboard-write; microphone;"
    ></iframe>
    ''',
    height=450,
    scrolling=True
)

# Placeholder for generate_map_data

# --- Real-time traffic fetch using TomTom API ---
def get_traffic_flow(lat, lon):
    url = f"https://api.tomtom.com/traffic/services/4/flowSegmentData/absolute/10/json?point={lat},{lon}&key={TOMTOM_API_KEY}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        flow = data.get('flowSegmentData', {})
        return {
            "currentSpeed": flow.get('currentSpeed'),
            "freeFlowSpeed": flow.get('freeFlowSpeed'),
            "currentTravelTime": flow.get('currentTravelTime'),
            "frc": flow.get('frc'),
        }
    else:
        return {"error": f"Failed to fetch traffic data: {response.status_code}"}

# Example: Bengaluru coordinates
def generate_map_data():
    # All Indian state capitals with lat/lon
    locations = [
        {"zone": 1, "name": "New Delhi", "lat": 28.6139, "lon": 77.2090},
        {"zone": 2, "name": "Mumbai", "lat": 19.0760, "lon": 72.8777},
        {"zone": 3, "name": "Kolkata", "lat": 22.5726, "lon": 88.3639},
        {"zone": 4, "name": "Chennai", "lat": 13.0827, "lon": 80.2707},
        {"zone": 5, "name": "Bengaluru", "lat": 12.9716, "lon": 77.5946},
        {"zone": 6, "name": "Hyderabad", "lat": 17.3850, "lon": 78.4867},
        {"zone": 7, "name": "Jaipur", "lat": 26.9124, "lon": 75.7873},
        {"zone": 8, "name": "Lucknow", "lat": 26.8467, "lon": 80.9462},
        {"zone": 9, "name": "Bhopal", "lat": 23.2599, "lon": 77.4126},
        {"zone": 10, "name": "Gandhinagar", "lat": 23.2156, "lon": 72.6369},
        {"zone": 11, "name": "Thiruvananthapuram", "lat": 8.5241, "lon": 76.9366},
        {"zone": 12, "name": "Bhubaneswar", "lat": 20.2961, "lon": 85.8245},
        {"zone": 13, "name": "Patna", "lat": 25.5941, "lon": 85.1376},
        {"zone": 14, "name": "Ranchi", "lat": 23.3441, "lon": 85.3096},
        {"zone": 15, "name": "Raipur", "lat": 21.2514, "lon": 81.6296},
        {"zone": 16, "name": "Panaji", "lat": 15.4909, "lon": 73.8278},
        {"zone": 17, "name": "Shimla", "lat": 31.1048, "lon": 77.1734},
        {"zone": 18, "name": "Dehradun", "lat": 30.3165, "lon": 78.0322},
        {"zone": 19, "name": "Dispur", "lat": 26.1433, "lon": 91.7898},
        {"zone": 20, "name": "Itanagar", "lat": 27.0844, "lon": 93.6053},
        {"zone": 21, "name": "Imphal", "lat": 24.8170, "lon": 93.9368},
        {"zone": 22, "name": "Shillong", "lat": 25.5788, "lon": 91.8933},
        {"zone": 23, "name": "Aizawl", "lat": 23.7271, "lon": 92.7176},
        {"zone": 24, "name": "Kohima", "lat": 25.6701, "lon": 94.1077},
        {"zone": 25, "name": "Agartala", "lat": 23.8315, "lon": 91.2868},
        {"zone": 26, "name": "Gangtok", "lat": 27.3314, "lon": 88.6138},
        {"zone": 27, "name": "Puducherry", "lat": 11.9416, "lon": 79.8083},
        {"zone": 28, "name": "Chandigarh", "lat": 30.7333, "lon": 76.7794},
        {"zone": 29, "name": "Port Blair", "lat": 11.6234, "lon": 92.7265},
        {"zone": 30, "name": "Daman", "lat": 20.3974, "lon": 72.8328},
        {"zone": 31, "name": "Kavaratti", "lat": 10.5667, "lon": 72.6167},
        {"zone": 32, "name": "Leh", "lat": 34.1526, "lon": 77.5771},
    ]
    map_data = []
    for loc in locations:
        traffic = get_traffic_flow(loc["lat"], loc["lon"])
        map_data.append({
            "zone": loc["zone"],
            "lat": loc["lat"],
            "lon": loc["lon"],
            "traffic": traffic.get("currentSpeed", "N/A"),
            "co2": None,  # Placeholder, update with real CO2 if available
            "city": loc["name"],
        })
    return map_data

def generate_sample_data():
    data = {
        "Zone": [1, 2, 3],
        "CO2 (ppm)": [500, 420, 380],
        "Traffic": [8, 5, 3],
        "Temperature (°C)": [28.5, 27.0, 26.2],
        "Humidity (%)": [60, 55, 50],
    }
    return pd.DataFrame(data)

# --- Streamlit session state initialization ---
if 'simulation_result' not in st.session_state:
    st.session_state.simulation_result = None

# Insights tab HTML
insights_html = """<h4>What is this application?</h4>
<p>
This web app is a digital twin platform for urban CO₂ monitoring, simulation, and planning. It helps city planners, researchers, and citizens understand, visualize, and reduce carbon emissions in urban environments.
</p>
<h4>Why should you use it?</h4>
<ol>
    <li><b>CO₂ Hotspot Detection:</b> Instantly visualize areas with high carbon emissions using interactive maps and dashboards.</li>
    <li><b>Traffic & Emission Analysis:</b> See how traffic patterns affect air quality and CO₂ levels in different city zones.</li>
    <li><b>Simulation of Interventions:</b> Test the impact of vertical gardens, roadside capture units, and biofilters before real-world deployment.</li>
    <li><b>Decision Support:</b> Get actionable insights for urban planners and environmental agencies to make data-driven decisions.</li>
    <li><b>Interactive Dashboard:</b> Monitor key metrics, trends, and system status in a user-friendly interface.</li>
    <li><b>Layered Map Visualization:</b> Toggle between traffic clusters, CO₂ heatmaps, and intervention overlays for deeper analysis.</li>
    <li><b>Customizable Simulations:</b> Adjust parameters and interventions to fit your city’s needs and goals.</li>
    <li><b>Educational Tool:</b> Learn about urban carbon dynamics and sustainable solutions.</li>
    <li><b>Scalable & Extensible:</b> Designed to expand for more zones, sensors, and advanced analytics.</li>
    <li><b>Secure & Private:</b> Authentication ensures only authorized users access sensitive data.</li>
    <li><b>Future-Ready:</b> Built to integrate with IoT, AI, and smart city platforms for advanced urban management.</li>
    <li><b>Visual Impact Assessment:</b> Instantly see the predicted effect of interventions on CO₂ levels and air quality.</li>
    <li><b>Real-Time & Historical Data:</b> Capable of integrating sensor data for live and historical analysis.</li>
    <li><b>Engaging Visualizations:</b> Designed for both experts and the public to explore and understand urban sustainability.</li>
    <li><b>Data-Driven Policy Making:</b> Supports evidence-based decisions for emission reduction and urban planning.</li>
</ol>
<h4>What can you expect?</h4>
<ul>
    <li>Comprehensive monitoring of urban CO₂ and air quality.</li>
    <li>Simulation tools to plan and optimize carbon capture strategies.</li>
    <li>Clear, actionable insights for sustainable city development.</li>
    <li>Easy navigation between dashboard, map, and insights pages.</li>

    <li>Ability to test and compare different interventions digitally before implementation.</li>
</ul>"""
# --- Custom CSS for Streamlit UI ---

st.markdown(
"""
<style>
/* Main page */
.main {
    font-family: Arial, sans-serif;
    background-color: #f8f9fa;
}

/* Sidebar: change background to dark */
[data-testid="stSidebar"] {
    background-color: #23272f !important;
    color: #f8fafc !important;
}
[data-testid="stSidebar"] .sidebar-content {
    color: #f8fafc !important;
}
/* Sidebar headings and text */
[data-testid="stSidebar"] h1, 
[data-testid="stSidebar"] h2, 
[data-testid="stSidebar"] h3, 
[data-testid="stSidebar"] p, 
[data-testid="stSidebar"] li {
    color: #f8fafc !important;
}

    .stButton>button {
        width: 100%;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        transition: all 0.3s ease;
        background: linear-gradient(90deg, var(--primary), var(--secondary));
        color: white;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(0, 241, 254, 0.4);
    }
    
    /* Sliders */
    .stSlider {
        margin: 1.5rem 0;
    }
    
    .stSlider>div>div>div>div {
        background: linear-gradient(90deg, var(--primary), var(--secondary)) !important;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        margin-bottom: 1.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Generate sample data
df = generate_sample_data()

# Add session state for tab switching

# Dashboard tab
if selected_tab == tab_labels[0]:
    st.session_state.active_tab = tab_labels[0]

    # Dashboard header with stats
    st.title("URBAN CO₂ MONITORING DASHBOARD")
    st.caption("Real-time monitoring and simulation of urban CO₂ emissions and air quality metrics")
    st.write(f"Last Updated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    st.write("System Status: Operational 🟢")

    # Metrics row
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Avg CO₂ Level", "412 ppm", "-2.5%")
    with col2:
        st.metric("Air Quality Index", "68 Moderate", "+1.2%")
    with col3:
        st.metric("Active Sensors", "24/24 online", "All systems operational")
    with col4:
        st.metric("Emission Reduction", "18% target met", "+2% ahead")



    # Main content
    col1, col2 = st.columns([2, 1])
    with col1:
        st.subheader("CO2 Levels by Zone")
        fig_dashboard = px.bar(df, x='Zone', y='CO2 (ppm)', color='CO2 (ppm)',
                               color_continuous_scale='RdYlGn_r')
        st.plotly_chart(fig_dashboard, width='stretch')  # updated
    with col2:
        st.subheader("Zone Details")
        st.dataframe(df, width='stretch')  # updated
    st.caption(f"Last updated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Add simulation controls
    st.markdown("#### CO₂ Capture Simulation")
    intervention = st.selectbox(
        "Select Intervention Type",
        ["None", "Vertical Gardens", "Roadside Capture Units", "Biofilters"]
    )
    if st.button("Run CO₂ Simulation"):
        # Simple simulation logic for prototype
        base_co2 = df['CO2 (ppm)'].mean()
        if intervention == "Vertical Gardens":
            reduction = 0.12
        elif intervention == "Roadside Capture Units":
            reduction = 0.18
        elif intervention == "Biofilters":
            reduction = 0.09
        else:
            reduction = 0.0
        new_co2 = base_co2 * (1 - reduction)
        st.session_state.simulation_result = {
            "intervention": intervention,
            "base_co2": int(base_co2),
            "new_co2": int(new_co2),
            "reduction_pct": int(reduction * 100)
        }
        st.rerun()

    # Show simulation result
    if st.session_state.simulation_result:
        sim = st.session_state.simulation_result
        st.success(
            f"**Simulation Result:**\n\n"
            f"Intervention: {sim['intervention']}\n\n"
            f"Average CO₂ before: {sim['base_co2']} ppm\n"
            f"Average CO₂ after: {sim['new_co2']} ppm\n"
            f"Estimated Reduction: {sim['reduction_pct']}%"
        )



# Map tab
elif selected_tab == tab_labels[1]:
    st.subheader("Advanced Traffic & CO₂ Map")

    # Ensure map data is initialized and persistent
    if 'map_data' not in st.session_state:
        st.session_state.map_data = generate_map_data()
    if st.button("Refresh Map Data"):
        st.session_state.map_data = generate_map_data()

    traffic_data = st.session_state.map_data

    # Folium imports (should be imported at top if not already)
    # from streamlit_folium import st_folium
    import folium
    from folium.plugins import MarkerCluster, HeatMap



    # Responsive map size
    map_width = st.slider("Map Width (px)", min_value=600, max_value=1200, value=900, step=50)
    map_height = st.slider("Map Height (px)", min_value=400, max_value=900, value=600, step=50)
    m = folium.Map(location=[22.5937, 78.9629], zoom_start=5, tiles="cartodbpositron", width=map_width, height=map_height)

    traffic_cluster = MarkerCluster(name="Traffic Hotspots").add_to(m)


    # --- Enhanced map markers ---

    # --- Dynamic marker color by CO₂ (color gradient) ---
    def co2_color(co2):
        try:
            val = float(co2)
        except (ValueError, TypeError):
            val = 400  # default/low
        # Green (low) to Red (high) gradient
        if val < 420:
            return "#2ecc40"  # green
        elif val < 450:
            return "#ffb700"  # yellow
        else:
            return "#ff4136"  # red

    for zone in traffic_data:
        traffic = zone["traffic"]
        try:
            traffic_val = int(traffic)
        except (ValueError, TypeError):
            traffic_val = 0
        color = co2_color(zone["co2"])
        popup_html = f'''
            <b>{zone['city']}</b><br>
            Traffic: {zone['traffic']}<br>
            CO₂: {zone['co2']} ppm<br>
        '''
        folium.CircleMarker(
            location=[zone["lat"], zone["lon"]],
            radius=8 + traffic_val * 2,
            color=color,
            fill=True,
            fill_opacity=0.7,
            popup=folium.Popup(popup_html, max_width=250),
            tooltip=f"{zone['city']}: Traffic {zone['traffic']}, CO₂ {zone['co2']} ppm"
        ).add_to(traffic_cluster)
        folium.Marker(
            location=[zone["lat"], zone["lon"]],
            icon=folium.DivIcon(html=f'<div style=\"font-size:12px;color:#fff;background:#23272f;padding:2px 6px;border-radius:6px;\">{zone["zone"]}</div>')
        ).add_to(m)

    # --- Weather overlay (OpenWeatherMap demo, static icon for now) ---
    # In production, fetch real weather data per city using OpenWeatherMap API
    for zone in traffic_data:
        folium.Marker(
            location=[zone["lat"], zone["lon"]],
            icon=folium.CustomIcon(
                icon_image="https://openweathermap.org/img/wn/10d.png",  # demo: rain icon
                icon_size=(24, 24)
            ),
            popup=f"Weather: Demo (replace with real data)"
        ).add_to(m)

    # --- Streamlit-native city selection for calculator ---
    city_names = [z['city'] for z in traffic_data]
    st.markdown("### Carbon Emission Calculator")
    selected_city = st.selectbox("Select a city", city_names, key="city_select")
    vehicle = st.selectbox("Vehicle Type", ["Car", "Bus", "Bike", "Electric"], key="veh")
    distance = st.number_input("Distance (km)", min_value=0.0, key="dist")
    fuel = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG", "Electric"], key="fuel")

    # Example: city-specific emission factors (kg CO2 per km)
    city_factors = {
        "New Delhi": {"Car": 0.22, "Bus": 0.12, "Bike": 0.06, "Electric": 0.01},
        "Mumbai": {"Car": 0.21, "Bus": 0.11, "Bike": 0.05, "Electric": 0.01},
        "Bengaluru": {"Car": 0.20, "Bus": 0.10, "Bike": 0.05, "Electric": 0.01},
        # ...add more cities as needed, fallback below
    }
    default_factors = {"Car": 0.2, "Bus": 0.1, "Bike": 0.05, "Electric": 0.01}
    factors = city_factors.get(selected_city, default_factors)



    # Store and display emission results in session state and MongoDB
    if 'emission_summary' not in st.session_state:
        st.session_state.emission_summary = {}

    username = st.session_state.get('username', 'guest')

    if st.button("Calculate Emission", key="calc_emission"):
        emission = distance * factors.get(vehicle, 0.2)
        st.session_state.emission_summary[selected_city] = emission
        st.success(f"Estimated CO₂ emission: {emission:.2f} kg for {distance} km in {selected_city}")
        # Store query in MongoDB
        collection.insert_one({
            "username": username,
            "timestamp": datetime.datetime.utcnow(),
            "city": selected_city,
            "vehicle": vehicle,
            "distance": distance,
            "fuel": fuel,
            "emission": emission
        })

    # Retrieve all past queries for this user from MongoDB
    user_queries = list(collection.find({"username": username}))
    if user_queries:
        st.markdown("#### Carbon Emission Query History (from database)")
        history_df = pd.DataFrame([
            {
                "Date": q.get("timestamp", "").strftime("%Y-%m-%d %H:%M") if q.get("timestamp") else "",
                "City": q.get("city", ""),
                "Vehicle": q.get("vehicle", ""),
                "Distance (km)": q.get("distance", ""),
                "Fuel": q.get("fuel", ""),
                "CO₂ (kg)": f"{q.get('emission', 0):.2f}"
            }
            for q in user_queries
        ])
        st.dataframe(history_df, use_container_width=True)


    # CO₂ heatmap layer (filter out invalid values)
    heat_data = []
    for z in traffic_data:
        try:
            co2_val = float(z["co2"])
            lat = float(z["lat"])
            lon = float(z["lon"])
            heat_data.append([lat, lon, co2_val])
        except (ValueError, TypeError):
            continue
    if heat_data:
        HeatMap(heat_data, name="CO₂ Heatmap", min_opacity=0.4, radius=30, blur=20, max_zoom=1).add_to(m)

    # Layer control
    folium.LayerControl().add_to(m)

    # Legend
    legend_html = (
        '<div style="'
        'position: fixed; '
        'bottom: 50px; left: 50px; width: 200px; height: 130px; '
        'background-color: #23272f; color: #f8fafc; z-index:9999; font-size:14px;'
        'border:2px solid #bbb; border-radius:8px; padding:10px;">'
        '<b>Legend</b><br>'
        '<span style="color:green;">●</span> Low Traffic (1-4)<br>'
        '<span style="color:orange;">●</span> Medium Traffic (5-7)<br>'
        '<span style="color:red;">●</span> High Traffic (8-10)<br>'
        '<span style="color:#00f2fe;">■</span> CO₂ Hotspot (Heatmap)'
        '</div>'
    )
    m.get_root().html.add_child(folium.Element(legend_html))

    # Add click handler for coordinates
    m.add_child(folium.LatLngPopup())

    # Ensure st_folium is imported before usage
    from streamlit_folium import st_folium
    map_result = st_folium(m, width=850, height=550)

    if map_result and map_result.get("last_clicked"):
        lat, lon = map_result["last_clicked"]["lat"], map_result["last_clicked"]["lng"]
        import random
        co2 = random.randint(350, 600)  # ppm
        temp = round(random.uniform(18, 32), 1)  # °C
        humidity = random.randint(35, 85)  # %
        st.success(f"**Location:**  [1mLatitude {lat:.5f}, Longitude {lon:.5f}**\n"
                   f"**Simulated CO₂:** {co2} ppm\n"
                   f"**Temperature:** {temp} °C\n"
                   f"**Humidity:** {humidity}%")
        st.caption("(Simulated sensor data for demonstration. Integrate with real API for live data.)")

    st.caption("Toggle layers for traffic and CO₂. Click anywhere on the map for coordinates and details.")

    # Navigation to Insights tab
    if st.button("Go to Insights"):
        st.session_state.active_tab = tab_labels[2]
        st.rerun()

# Insights tab
elif selected_tab == tab_labels[2]:
    st.session_state.active_tab = tab_labels[2]
    st.title("📖 Insights: About This CO₂ Digital Twin Web Application")
    st.markdown(insights_html, unsafe_allow_html=True)
    st.info("Use the sidebar to navigate back to Dashboard or Map.")

