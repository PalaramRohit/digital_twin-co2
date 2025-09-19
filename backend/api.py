from fastapi import FastAPI, Request
from simulation_engine import simulate_co2
from interventions import apply_gardens, apply_capture_units, apply_biofilters

app = FastAPI()

@app.post("/simulate")
async def simulate(request: Request):
    data = await request.json()
    city_zones = data["city_zones"]
    traffic_density = data["traffic_density"]
    industry_activity = data["industry_activity"]
    household_energy = data["household_energy"]
    wind_speed = data["wind_speed"]
    wind_dir = data["wind_dir"]
    interventions = data.get("interventions", {})
    co2_map = simulate_co2(
        city_zones, traffic_density, industry_activity,
        household_energy, wind_speed, wind_dir
    )
    zones = [z['id'] for z in city_zones]
    if interventions.get("gardens"):
        co2_map = apply_gardens(co2_map, zones)
    if interventions.get("capture_units"):
        co2_map = apply_capture_units(co2_map, zones)
    if interventions.get("biofilters"):
        co2_map = apply_biofilters(co2_map, zones)
    return {"co2_map": co2_map}
