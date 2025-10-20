def mult(x, y = None):
    
    if y != None:
        print(x,y)
    else:
        print(x)

def test_mult(x_array, y_array):
    for x in x_array:
        for y in y_array:
            mult(x,y)

x_array = [3, 4, 5]
y_array = [6, 7, 8, None]
test_mult(x_array,y_array)
