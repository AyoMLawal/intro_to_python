#For a given interger find the root and power of that number between 1 and 6

x = int(input('Enter an interger: '))

root = None

for possible_root in range(2,6):
    
    if x%possible_root == 0:
        pwr = 0
        while possible_root**pwr < abs(x):
            pwr += 1

    if possible_root**pwr == abs(x):
        root = possible_root
        break

if root != None:
    print(f'The interger {x} has root {root} with power {pwr}')
else:
    print(f'The interger x has no root between 1 and 6.')
