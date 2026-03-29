from models.building import Building
from engine.force_engine import calculate_storey_forces
# from exporters.staad_export import export_to_staad
# from exporters.etabs_export import export_to_etabs

building = Building(height=30, length=40, width=30, storey_height=3)

Vb = 47
k1 = 1.0
k3 = 1.0
k4 = 1.0

forces = calculate_storey_forces(building, Vb, k1, k3, k4)

for f in forces:
    print(f)

# export_to_staad(forces)
# export_to_etabs(forces)
