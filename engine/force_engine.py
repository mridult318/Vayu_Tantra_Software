from engine.wind_speed import design_wind_speed
from engine.pressure import wind_pressure
from engine.k2_engine import get_k2
from engine.coefficients import get_cf

def calculate_storey_forces(building, Vb, k1, k3, k4, terrain="2"):
    results = []

    for z in building.storeys:
        k2 = get_k2(z, terrain)
        Vz = design_wind_speed(Vb, k1, k2, k3, k4)
        Pz = wind_pressure(Vz)
        Cf = get_cf(building.height, building.width)

        area = building.length * building.storey_height
        Fz = Cf * Pz * area

        results.append({"height": float(f"{z:.3f}"),"Vz": float(f"{Vz:.3f}"),"Pz": float(f"{Pz:.3f}"),"Force": float(f"{Fz:.3f}")})


    return results
