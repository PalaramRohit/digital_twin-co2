import numpy as np

def simulate_co2(city_zones, traffic_density, industry_activity, household_energy, wind_speed, wind_dir):
    """
    Simulate CO₂ emissions and dispersion for each city zone.
    Args:
        city_zones (list): List of zone dicts with coordinates.
        traffic_density (dict): Zone-wise traffic levels.
        industry_activity (dict): Zone-wise industry levels.
        household_energy (dict): Zone-wise household energy use.
        wind_speed (float): Wind speed (m/s).
        wind_dir (float): Wind direction (degrees).
    Returns:
        dict: zone_id -> CO₂ concentration (ppm)
    """
    co2_map = {}
    for zone in city_zones:
        zone_id = zone['id']
        # Simple emission model
        base_emission = (
            traffic_density.get(zone_id, 0) * 2 +
            industry_activity.get(zone_id, 0) * 3 +
            household_energy.get(zone_id, 0) * 1
        )
        # Dispersion effect (wind reduces concentration)
        dispersion = max(1, wind_speed / 2)
        co2_ppm = base_emission / dispersion
        co2_map[zone_id] = co2_ppm
    return co2_map
