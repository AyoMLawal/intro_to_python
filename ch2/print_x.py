num_x = int(input('How many times should I print the letter X? '))
to_print = ''

#concatenate X to to_print num_x times
num_iterations = 0
while (num_iterations < num_x):
    to_print += 'X'
    num_iterations += 1

print(to_print)

