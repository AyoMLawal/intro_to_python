#Newton-Raphson for square root
#Find x such that x**2 - 24 is within epsilon of 0

k = int(input('Enter and interger: '))
num_iterations = 0
epsilon = 0.01
guess = k/2
while abs(guess**2 - k) >= epsilon:
    num_iterations += 1
    guess = guess - (((guess**2) - k)/(2*guess))
print(f'Number of iterations: {num_iterations}')
print(f'Square root of {k} is about {guess}')
 
 
