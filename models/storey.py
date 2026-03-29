def cumulative_shear(forces):
    shear = 0
    shear_profile = []
    for f in reversed(forces):
        shear += f["Force"]
        shear_profile.append({"height": f["height"], "Shear": shear})
    return shear_profile
