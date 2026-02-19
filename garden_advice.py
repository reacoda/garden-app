# Garden Advice App
# This app provides gardening advice based on the user's season and plant type

def get_season_advice(season):
    """
    Returns gardening advice based on the current season.

    Parameter: season (str) - the current season entered by the user.
    Returns: advice (str) - gardening advice for that season.
    """
    if season == "summer":
        return "Water your plants regularly and provide some shade.\n"
    elif season == "winter":
        return "Protect your plants from frost with covers.\n"
    else:
        return "No advice for this season.\n"

def get_plant_advice(plant_type):
    """
    Returns gardening advice based on the plant type.

    Parameter: plant_type (str) - The type of plant entered by the user
    Returns: advice (str) - gardening advice based on the plant type
    """
    if plant_type == "flower":
        return "Use fertilser to encourage blooms.\n"
    elif plant_type == "vegetable":
        return "Keep an eye out for pests.\n"
    else:
        return "No advice for this type of plant"

def main():
    """
    Main function that runs the garden advice app.
    asks the user for input and prints combined gardening advice
    """
    # Ask the user for the current season
    season = input("What season is it? (summer/winter): ").lower()

    # Ask the user for the plant type
    plant_type = input("What type of plant do you have? (flower/vegetable): ").lower()

    # Get advice for the season and plant type
    season_advice = get_season_advice(season)
    plant_advice = get_plant_advice(plant_type)

    # Combine and display the advice
    print("\nYour Gardening Advice:")
    print(season_advice + plant_advice)

main()