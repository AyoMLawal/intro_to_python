sum = 0
for num in range(2,1000):
    prime = True
    
    for test in range(2,num):
        if num%test == 0:
            prime = False

    if prime:
        sum += num

print(sum)
        
    
