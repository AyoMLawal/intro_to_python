def find_last(s, sub):
    """s and sub are non-empty strings
    Returns the index of the last occurence of sub in s.
    Returns None if sub does not occur in s"""
    def find_string_bounds(s):
        return 0, len(s - 1)
    low, high = find_string_bounds(s)

    return bisection_solve( , low = low, high = high)
    
lambda s, sub : s.find(sub)
