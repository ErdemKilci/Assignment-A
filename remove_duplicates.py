from collections import Counter


def remove_duplicates(lst):
    """Remove all elements that appear more than once.
    Returns only elements appearing exactly once, in original order.
    """
    counts = Counter(lst)
    return [x for x in lst if counts[x] == 1]
