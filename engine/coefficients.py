def get_cf(height, width, shape="rectangular"):
    ratio = height / width

    if shape == "rectangular":
        if ratio < 1:
            return 1.2
        elif ratio < 5:
            return 1.3
        else:
            return 1.4
    elif shape == "circular":
        return 0.7
