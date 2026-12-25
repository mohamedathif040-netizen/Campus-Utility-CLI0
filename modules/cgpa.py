
def calculate_cgpa(semesters):

    total_credits = 0
    total_points = 0

    for credits, sgpa in semesters:

        if credits <= 0:
            raise ValueError("Credits must be positive")

        if not 0 <= sgpa <= 10:
            raise ValueError("SGPA must be between 0 and 10")

        total_credits += credits
        total_points += credits * sgpa

    if total_credits == 0:
        raise ValueError("Total credits cannot be zero")

    cgpa = total_points / total_credits

    return round(cgpa, 2)
