num_iterations = 0
ans = False
while num_iterations < 10:
    usr_num = int(input(f'Progress ({num_iterations}/10) | Enter an interger: '))
    if usr_num%2 != 0 and usr_num > ans:
        ans = usr_num
    num_iterations += 1

if ans:
    to_print = f'The largest odd number you entered was {ans}'
else:
    to_print = f"You didn't enter any odd numbers."
    
print(to_print)

