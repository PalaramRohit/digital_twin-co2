def apply_gardens(co2_map, zones):
    for zone in zones:
        co2_map[zone] *= 0.85
    return co2_map

def apply_capture_units(co2_map, zones):
    for zone in zones:
        co2_map[zone] *= 0.75
    return co2_map

def apply_biofilters(co2_map, zones):
    for zone in zones:
        co2_map[zone] *= 0.80
    return co2_map
