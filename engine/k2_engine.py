import json

def load_k2():
    with open("is875_data/k2.json") as f:
        return json.load(f)

def interpolate(h1, k21, h2, k22, h):
    return k21 + (k22 - k21) * ((h - h1) / (h2 - h1))

def get_k2(height, terrain="2", struct_class="A"):
    data = load_k2()

    terrain = str(terrain)

    if terrain not in data:
        raise ValueError(f"Terrain '{terrain}' not found in k2.json")

    table = data[terrain][struct_class]

    # Convert keys to floats but keep mapping to original strings
    height_map = {float(h): h for h in table.keys()}
    heights = sorted(height_map.keys())

    # Exact match
    if float(height) in height_map:
        return table[height_map[float(height)]]

    # Interpolation
    for i in range(len(heights) - 1):
        h1, h2 = heights[i], heights[i + 1]
        if h1 <= height <= h2:
            k21 = table[height_map[h1]]
            k22 = table[height_map[h2]]
            return interpolate(h1, k21, h2, k22, height)

    # If height exceeds max table height → use last value
    return table[height_map[heights[-1]]]
