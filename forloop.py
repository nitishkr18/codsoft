
'''n = int(input("which table you want")) 
for i in range(1,11):
 print(f"{n} * {i} = {n*i}")'''
 
'''n = int(input("enter your number"))
fact = 1
for i in range(1,n+1):
 fact = fact * i
 print(f"the factorial is{fact}")'''
'''n = int(input("enter your number:"))
even = 0
odd = 0
for i in range(1, n+1):
    if i%2 ==0:
        even = even + i
    else:
        odd = odd + i
print(f"your even and odd sum are{even},{odd}")'''
'''n = int (input("enter the number you want to factor:"))
for i in range(1,n+1):
    if n%i == 0:
     print(i)'''
n  = int(input("check your number is prime or not:"))
count = 0
for i in range(1,n+1):
    if n%i == 0:
        count = count + 1
if count == 2:
    print("your number is prime")
else:
    print("not prime")
       