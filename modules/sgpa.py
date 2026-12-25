
def calculate_sgpa(subjects):

    total_credits = 0
    total_points = 0

    for credits, grade_point in subjects:

        if credits <= 0:
            raise ValueError("Credits must be positive")

        if not 0 <= grade_point <= 10:
            raise ValueError("Grade point must be between 0 and 10")

        total_credits += credits
        total_points += credits * grade_point

    if total_credits == 0:
        raise ValueError("Total credits cannot be zero")

    sgpa = total_points / total_credits

    return round(sgpa, 2)
