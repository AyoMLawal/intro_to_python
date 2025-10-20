def find_root(x, power, epsilon, method = 'b'):
    #Find interval containing answer
    if x < 0 and power%2 == 0:
        return None #Negative number has no even-powered roots
    low = min(-1,x)
    high = max(1,x)

    if method == 'b':
        #Use bisection search
        ans = (high + low)/2
        while abs(ans**power - x) >= epsilon:
            if ans**power < x:
                low = ans
            else:
                high = ans
            ans = (high + low)/2

    elif method == 'n':
        #Use Newton-Raph
        num_iterations = 0
        ans = (high - low)/2
        while abs(ans**power - x) >= epsilon:
            num_iterations += 1
            ans = ans - (((ans**power) - x)/(power*ans))

    return ans


def test_find_roots(x_vals, powers, epsilons):
    for x in x_vals:
        for p in powers:
            for e in epsilons:
                result = find_root(x, p, e)
                if result == None:
                    val = 'No root exists'
                else:
                    val = 'Okay'
                    if abs(result**p - x) > e:
                        val = 'Bad'
                print(f'x = {x}, power = {p}, epsilon = {e}: {val}')

'''
x_vals = (25, -8, 16)
powers = (2, 3, 4)
epsilons = (0.001, 0.0001)
test_find_roots(x_vals, powers, epsilons)
'''


