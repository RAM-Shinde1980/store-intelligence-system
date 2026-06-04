def get_zone(x, y):

    # Left side of frame
    if x < 400:
        return "ZONE_A"

    # Middle area
    elif x < 800:
        return "ZONE_B"

    # Right side
    else:
        return "ZONE_C"