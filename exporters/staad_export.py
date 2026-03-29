def export_to_staad(forces, filename="wind_load.std"):
    with open(filename, "w") as f:
        f.write("LOAD 3 WIND +X\n")
        f.write("JOINT LOAD\n")
        joint_id = 10
        for data in forces:
            load = round(data["Force"] / 1000, 2)  # kN
            f.write(f"{joint_id} FX {load}\n")
            joint_id += 1
