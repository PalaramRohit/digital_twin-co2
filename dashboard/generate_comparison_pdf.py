import fpdf

problem_statement = """
Digital Twin for CO₂ Capture in Urban Settings

Background:
With urbanization, cities face rising carbon emissions from traffic, industries, and households. Deploying carbon capture technologies requires simulation and planning for maximum efficiency.

Challenge:
Design a digital twin of a city or urban neighborhood that simulates CO₂ generation, dispersion, and potential capture methods (e.g., roadside capture units, vertical gardens, biofilters). The twin should visualize hotspots and predict the impact of interventions.

Expected Solution:
- Models emissions across transport, power, and industry.
- Tests different carbon capture interventions.
- Predicts impact on air quality and carbon reduction.
- Provides decision-support dashboards for planners.
"""

prototype_summary = """
Our Prototype: CO₂ Digital Twin Web Application

Features Implemented:
- Interactive dashboard showing CO₂ levels by zone, air quality, and system status.
- Map interface visualizing traffic hotspots and CO₂ dispersion using clusters and heatmaps.
- Simulation tool to test interventions (vertical gardens, capture units, biofilters) and see predicted CO₂ reduction.
- Layered map visualization with toggles for traffic and CO₂.
- Secure authentication and user navigation.
- Insights page explaining the application, its benefits, and use cases.

Comparison:
- The prototype matches the problem statement by providing a digital twin for urban CO₂ simulation and planning.
- It models emissions from traffic and visualizes hotspots.
- Users can simulate interventions and see their impact.
- Decision-support metrics and insights are available for planners.
- The architecture is extensible for real sensor data and more advanced analytics.
"""

pdf = fpdf.FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)
pdf.multi_cell(0, 10, "Problem Statement vs. Prototype Comparison\n", align='C')
pdf.set_font("Arial", style='B', size=12)
pdf.cell(0, 10, "Problem Statement", ln=True)
pdf.set_font("Arial", size=11)
pdf.multi_cell(0, 8, problem_statement)
pdf.set_font("Arial", style='B', size=12)
pdf.cell(0, 10, "Our Prototype", ln=True)
pdf.set_font("Arial", size=11)
pdf.multi_cell(0, 8, prototype_summary)
pdf.output("c:/Users/palar/OneDrive/Documents/digitalTwin-co2/CO2_DigitalTwin_Comparison.pdf")
