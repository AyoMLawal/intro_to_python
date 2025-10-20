x = int(input('Enter and interger: '))
epsilon = 0.01
num_guesses = 0
low = -max(0,abs(x))
high = max(1, x)
ans = (high + low)/2

while abs(ans**3 - x)/2 >= epsilon:
    print(f'low = {low}, high = {high}, ans = {ans}')
    num_guesses += 1
    if ans**3 < x:
        low = ans
    else:
        high = ans
    ans = (high + low)/2
print(f'number of guesses = {num_guesses}')
print(f'{ans} is close to square root of {x}')
