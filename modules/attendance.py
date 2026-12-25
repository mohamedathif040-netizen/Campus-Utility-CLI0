
def predict_attendance(attended, conducted, upcoming=0, target=75):

    if conducted <= 0:
        raise ValueError("Conducted classes must be positive")

    if attended < 0 or attended > conducted:
        raise ValueError("Invalid attended classes")

    if upcoming < 0:
        raise ValueError("Upcoming classes cannot be negative")

    if not 0 < target <= 100:
        raise ValueError("Target must be between 0 and 100")

    current = (attended / conducted) * 100

    projected = (
        (attended + upcoming) /
        (conducted + upcoming)
    ) * 100

    eligible = current >= target

    return {
        "current": round(current, 2),
        "projected": round(projected, 2),
        "eligible": eligible
    }
