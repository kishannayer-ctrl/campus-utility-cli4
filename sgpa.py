def calculate_sgpa(credits, grade_points):
    total_credits = sum(credits)
    weighted = sum(c * g for c, g in zip(credits, grade_points))
    return round(weighted / total_credits, 2) if total_credits > 0 else 0.0
