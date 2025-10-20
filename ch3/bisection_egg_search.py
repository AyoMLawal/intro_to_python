import math

x = int(input("Enter the floor the egg survives on:"))
epsilon = 0.01
num_guesses = 0
lower_bound = 0
upper_bound = 102
ans = math.floor((upper_bound - lower_bound)/2)

while (ans - x) >= epsilon:
    print(f'low = {lower_bound}, high = {upper_bound}, ans = {ans}')
    num_guesses +=1
    if ans < x:
        lower_bound = ans
    else:
        upper_bound = ans
    ans = math.floor((upper_bound - lower_bound)/2)
print(f'Number of guesses: {num_guesses}')
print(f'The floor at which the egg would surivive is: {ans}')
