def calculate_footprint(data):
    weight = float(data["weight"])
    distance = float(data["distance"])
    food = data["food"]
    transport = data["transport"]

    # Basic scoring system
    footprint = 0

    # Food impact
    if food == "vegetarian":
        footprint += 10
    else:
        footprint += 25

    # Transport impact
    if transport == "car":
        footprint += distance * 0.2
    elif transport == "bus":
        footprint += distance * 0.1
    elif transport == "bike":
        footprint += distance * 0.05
    else:
        footprint += distance * 0.01

    # Weight factor
    footprint += weight * 0.05

    # Categorization
    if footprint < 50:
        category = "Low"
        suggestion = "Great job! Keep going 🌱"
    elif footprint < 120:
        category = "Moderate"
        suggestion = "Try using public transport or reducing travel 🚶"
    else:
        category = "High"
        suggestion = "Reduce car usage and consider a plant-based diet ⚡"

    return round(footprint, 2), category, suggestion