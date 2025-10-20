def is_in(str_1, str_2):
    print(str_1 in str_2 or str_2 in str_1)

def test_is_in(str_array_1, str_array_2):
    for str_1 in str_array_1:
        for str_2 in str_array_2:
            print(f'String 1: {str_1} | String 2: {str_2}')
            is_in(str_1, str_2)

str_array_1 = ['a', 'the boat', 'it is wednesday', '3' ]
str_array_2 = ['a', 'the car' , 'no it is tuesday', '4']
test_is_in(str_array_1, str_array_2)
