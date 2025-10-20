#Test if an int > 2 is prime. If not, print smallest divisor
x = int(input('Enter an interger greater than 2: '))
smallest_divisor = None
if x%2 == 0:
    smallest_divisor = 2
else:
    for guess in range(3, x, 2):
        if x%guess ==0:
            smallest_divisor = guess
            break
largest_divisor = int(x / guess)
if smallest_divisor != None:
    print(f'Smallest divisor of {x} is {smallest_divisor} and the largest divisor of {x} is {largest_divisor}.')
else:
    print(f'{x} is a prime number')
