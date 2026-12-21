no1 = 0
no2 = 0
ans = 0

print("Enter the first number:-")
no1 = int(input())

print("Enter the Second number")
no2 = int(input())

ans = no1+no2
print("Addition of this is:",ans)

print(id(no1))
print(id(no2))
print(id(ans))


#all the id number are same because the value object or the place in which the data is stored is the same 
#python dont allow inatilasized of multiple variable in single line