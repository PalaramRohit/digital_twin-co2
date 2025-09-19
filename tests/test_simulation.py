from backend.simulation_engine import simulate_co2

def test_simulate_co2_basic():
    zones = [{'id': 'A'}, {'id': 'B'}]
    traffic = {'A': 3, 'B': 2}
    industry = {'A': 2, 'B': 1}
    households = {'A': 5, 'B': 4}
    result = simulate_co2(zones, traffic, industry, households, 2, 90)
    assert isinstance(result, dict)
