def gcd(x,y): 
    while y: 
        x, y = y, x % y 
    return x 

n = int(input())

ceiling = n//2

for i in range(ceiling): 
    if gcd(n, ceiling-i) == 1: 
        print(ceiling-i) 
        break 
    

