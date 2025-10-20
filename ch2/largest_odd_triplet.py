x, y, z = 3, 6, 9
ans = min(x,y,z)
if x%2 != 0:
    ans = x
if y%2 != 0 and y > ans:
    ans = y
if z%2 != 0 and z > ans:
    ans = z
print(f'The largest odd is {ans}')
