def log(x, base, epsilon):
    """Assumes x and epsilon int or float, base an int,
    x > 1, epsilon > 0 & power >= 1
    Returns float y such that base**y is within epsilon
    of x."""
    def find_log_bounds(x, base):
        upper_bound = 0
        while base**upper_bound < x:
            return upper_bound += 1
        return upper_bound - 1, upper_bound
    low, high = find_log_bounds(x, base)
    return bisection_solve(x, lambda ans: base**ans, epsilon, low, high)

def test_log(x_vals, bases, epsilons):
    for x in x_vals:
        for b in bases:
            for e in epsilons:
                result = log(x, b, e)
                if result == None:
                    val = 'No root power'
                else:
                    val = 'Okay'
                    if abs(b**result - x) > e:
                        val = 'Bad'
                print(f'x = {x}, base = {b}, power = {result}, epsilon = {e}: {val} , x_hat = {b**result}')


x_vals = (25, 8, 16)
bases = (2, 3, 4)
epsilons = (0.001, 0.0001)
test_log(x_vals, bases, epsilons)



