def classes_needed(attended, total, target=0.85):
    needed = 0
    while (attended + needed) / (total + needed) < target:
        needed += 1
    return needed
