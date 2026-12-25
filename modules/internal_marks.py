
def validate_marks(obtained, maximum):

    if maximum <= 0:
        raise ValueError("Maximum marks must be positive")

    if obtained < 0 or obtained > maximum:
        return False

    return True
