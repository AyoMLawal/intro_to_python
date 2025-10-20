'''
This code runs forever if the interger entered is
This is because the value we're searching for is
below the range of values we're seaching for.
The value trends ever closer and closer to zero
until the float overflows :)
'''
x = int(input('Enter and interger: '))
epsilon = 0.01
num_guesses, low = 0, 0
high = max(1, x)
ans = (high + low)/2
while abs(ans**2 -x)/2 >= epsilon:
    print(f'low = {low}, high = {high}, ans = {ans}')
    num_guesses += 1
    if ans**2 < x:
        low = ans
    else:
        high = ans
    ans = (high + low)/2
print(f'number of guesses = {num_guesses}')
print(f'{ans} is close to square root of {x}')
