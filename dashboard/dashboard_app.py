import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
from datetime import datetime
import logging
import requests

# Auth functions
from auth import show_login_page, show_signup_page

# Retrieve Ambee API key from Streamlit secrets or environment variable
AMBE_API_KEY = st.secrets.get("AMBE_API_KEY", os.environ.get("AMBE_API_KEY", None))

# Session state initialization
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'show_signup' not in st.session_state:
    st.session_state.show_signup = False
if 'simulation_result' not in st.session_state:
    st.session_state.simulation_result = None

tab_labels = ["📊 Dashboard", "🗺️ City Map", "📖 Insights"]
if 'active_tab' not in st.session_state or st.session_state.active_tab not in tab_labels:
    st.session_state.active_tab = tab_labels[0]

selected_tab = st.radio("Navigation", tab_labels, index=tab_labels.index(st.session_state.active_tab))

def generate_sample_data():
    zones = [f"Zone {i+1}" for i in range(5)]
    return pd.DataFrame({
        'Zone': zones,
        'CO2 (ppm)': np.random.normal(400, 50, len(zones)).clip(300, 600).astype(int),
        'Temperature (°C)': np.random.normal(22, 3, len(zones)).round(1),
        'Humidity (%)': np.random.normal(60, 10, len(zones)).clip(30, 90).astype(int)
    })

def generate_map_data():
    return [
        {"zone": "A", "lat": 12.9716, "lon": 77.5946, "traffic": np.random.randint(1, 10), "co2": np.random.randint(350, 600)},
        {"zone": "B", "lat": 12.9721, "lon": 77.5950, "traffic": np.random.randint(1, 10), "co2": np.random.randint(350, 600)},
        {"zone": "C", "lat": 12.9730, "lon": 77.5960, "traffic": np.random.randint(1, 10), "co2": np.random.randint(350, 600)},
    ]

def fetch_ambee_co2(lat, lon):
    """
    Fetch CO₂ and air quality data from Ambee API for given coordinates.
    Returns dict with CO₂, temperature, humidity, etc.
    """
    if not AMBE_API_KEY:
        st.warning("Ambee API key not set. Please add it to Streamlit secrets or environment variables.")
        return None
    url = f"https://api.ambeedata.com/latest/by-lat-lng?lat={lat}&lng={lon}"
    headers = {"x-api-key": AMBE_API_KEY}
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            # Example: extract CO₂, temperature, humidity
            aq = data.get("stations", [{}])[0]
            return {
                "CO2 (ppm)": aq.get("co2", None),
                "Temperature (°C)": aq.get("temp", None),
                "Humidity (%)": aq.get("humidity", None)
            }
        else:
            st.error(f"Ambee API error: {resp.status_code} {resp.text}")
            return None
    except Exception as e:
        st.error(f"Error fetching Ambee data: {e}")
        return None

# Auth check
if not st.session_state.authenticated:
    if st.session_state.show_signup:
        show_signup_page()
    else:
        show_login_page()
    st.stop()

# Sidebar
with st.sidebar:
    st.markdown(f"### Welcome, {st.session_state.username}!")
    if st.button("🚪 Logout"):
        st.session_state.authenticated = False
        st.session_state.username = None
        st.rerun()
    
    st.markdown("---")
    st.markdown("### Navigation")
    
st.markdown("""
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
    
    .stTabs [data-baseweb="tab"] {
        background: var(--card-bg);
        border-radius: 8px 8px 0 0;
        padding: 0.75rem 1.5rem;
        margin: 0;
        color: var(--light);
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(90deg, var(--primary), var(--secondary));
        color: white !important;
        font-weight: 600;
    }
    
    /* Cards */
    .card {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        margin-bottom: 1.5rem;
    }
    
    /* Metrics */
    .metric-card {
        background: linear-gradient(135deg, rgba(0, 242, 254, 0.1) 0%, rgba(79, 172, 254, 0.1) 100%);
        border-left: 4px solid var(--primary);
        padding: 1.5rem;
        border-radius: 8px;
        margin-bottom: 1rem;
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        margin: 0.5rem 0;
        background: linear-gradient(90deg, var(--primary), var(--secondary));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    /* Footer */
    .footer {
        margin-top: 3rem;
        padding: 1.5rem 0;
        text-align: center;
        color: #64748b;
        font-size: 0.9rem;
    }
    
    /* Responsive adjustments */
    @media (max-width: 768px) {
        .card {
            padding: 1rem;
        }
        
        .metric-value {
            font-size: 1.5rem;
        }
    }
    
    /* Map container */
    .map-container {
        height: 600px;
        width: 100%;
        border-radius: 12px;
        overflow: hidden;
        position: relative;
    }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #888;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #555;
    }
    </style>
""", unsafe_allow_html=True)

# Generate sample data
df = generate_sample_data()

# Add session state for tab switching

# Dashboard tab
if selected_tab == tab_labels[0]:
    st.session_state.active_tab = tab_labels[0]

    # Dashboard header with stats
    st.title("URBAN CO₂ MONITORING DASHBOARD")
    st.caption("Real-time monitoring and simulation of urban CO₂ emissions and air quality metrics")
    st.write(f"Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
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

    # Quick Actions row
    st.write("Quick Actions: [Generate Report] [Alerts] [Settings]")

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
    st.caption(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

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

    # Add button to redirect to map interface
    if st.button("Show Traffic Map"):
        st.session_state.map_data = generate_map_data()
        st.session_state.active_tab = tab_labels[1]
        st.rerun()

    # Add button to fetch live Ambee data for a sample location
    st.markdown("#### Fetch Live CO₂ Data (Ambee)")
    ambee_lat, ambee_lon = st.number_input("Latitude", value=12.9716), st.number_input("Longitude", value=77.5946)
    if st.button("Get Live Data from Ambee"):
        ambee_data = fetch_ambee_co2(ambee_lat, ambee_lon)
        if ambee_data:
            st.success(f"Live CO₂: {ambee_data['CO2 (ppm)']} ppm\n"
                       f"Temperature: {ambee_data['Temperature (°C)']} °C\n"
                       f"Humidity: {ambee_data['Humidity (%)']}%")
        else:
            st.info("No data received from Ambee API.")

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

    m = folium.Map(location=[12.9721, 77.5950], zoom_start=14, tiles="cartodbpositron")

    traffic_cluster = MarkerCluster(name="Traffic Hotspots").add_to(m)
    for zone in traffic_data:
        color = "red" if zone["traffic"] > 7 else "orange" if zone["traffic"] > 4 else "green"
        folium.CircleMarker(
            location=[zone["lat"], zone["lon"]],
            radius=8 + zone["traffic"] * 2,
            color=color,
            fill=True,
            fill_opacity=0.7,
            popup=folium.Popup(
                f"<b>Zone {zone['zone']}</b><br>Traffic Level: {zone['traffic']}<br>CO₂: {zone['co2']} ppm<br>Hotspot: {'Yes' if zone['traffic'] > 7 else 'No'}",
                max_width=200
            ),
            tooltip=f"Zone {zone['zone']}: Traffic {zone['traffic']}, CO₂ {zone['co2']} ppm"
        ).add_to(traffic_cluster)
        folium.Marker(
            location=[zone["lat"], zone["lon"]],
            icon=folium.DivIcon(html=f"""<div style="font-size:12px;color:#fff;background:#23272f;padding:2px 6px;border-radius:6px;">{zone['zone']}</div>""")
        ).add_to(m)

    # CO₂ heatmap layer
    heat_data = [[z["lat"], z["lon"], z["co2"]] for z in traffic_data]
    HeatMap(heat_data, name="CO₂ Heatmap", min_opacity=0.4, radius=30, blur=20, max_zoom=1).add_to(m)

    # Layer control
    folium.LayerControl().add_to(m)

    # Legend
    legend_html = """
     <div style="
     position: fixed; 
     bottom: 50px; left: 50px; width: 200px; height: 130px; 
     background-color: #23272f; color: #f8fafc; z-index:9999; font-size:14px;
     border:2px solid #bbb; border-radius:8px; padding:10px;">
     <b>Legend</b><br>
     <span style="color:green;">●</span> Low Traffic (1-4)<br>
     <span style="color:orange;">●</span> Medium Traffic (5-7)<br>
     <span style="color:red;">●</span> High Traffic (8-10)<br>
     <span style="color:#00f2fe;">■</span> CO₂ Hotspot (Heatmap)
     </div>
    """
    m.get_root().html.add_child(folium.Element(legend_html))

    # Add click handler for coordinates
    m.add_child(folium.LatLngPopup())

    # Ensure st_folium is imported before usage
    from streamlit_folium import st_folium
    map_result = st_folium(m, width=850, height=550)

    if map_result and map_result.get("last_clicked"):
        lat, lon = map_result["last_clicked"]["lat"], map_result["last_clicked"]["lng"]
        st.info(f"Clicked location: Latitude {lat:.5f}, Longitude {lon:.5f}")
        # Add button to fetch Ambee data for clicked location
        if st.button("Get Ambee Data for Clicked Location"):
            ambee_data = fetch_ambee_co2(lat, lon)
            if ambee_data:
                st.success(f"Live CO₂: {ambee_data['CO2 (ppm)']} ppm\n"
                           f"Temperature: {ambee_data['Temperature (°C)']} °C\n"
                           f"Humidity: {ambee_data['Humidity (%)']}%")
            else:
                st.info("No data received from Ambee API.")
        else:
            st.write("Simulated details for this location: No sensor data available. (Integrate with real API for live data)")

    st.caption("Toggle layers for traffic and CO₂. Click anywhere on the map for coordinates and details.")

    # Navigation to Insights tab
    if st.button("Go to Insights"):
        st.session_state.active_tab = tab_labels[2]
        st.rerun()

# Insights tab
elif selected_tab == tab_labels[2]:
    st.session_state.active_tab = tab_labels[2]
    st.title("📖 Insights: About This CO₂ Digital Twin Web Application")
    st.markdown("""
    <h4>What is this application?</h4>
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
    </ul>
    """, unsafe_allow_html=True)
    st.info("Use the sidebar to navigate back to Dashboard or Map.")