def closest_to_zero(numbers):
    """Return the value closest to zero from a list of integers.
    If two values are equally close, return the positive one.
    If the list is empty, return 0.
    """
    if not numbers:
        return 0
    closest = numbers[0]
    for n in numbers:
        if abs(n) < abs(closest):
            closest = n
        elif abs(n) == abs(closest) and n > closest:
            closest = n
    return closest
