age = int(input("Enter Age :"))

if((age >= 0) and (age <=10)):
    print("Ticket Price = FREE")
elif((age >= 11) and (age <= 40)):
    print("Ticket Price = 1000₹")
elif((age >= 41) and (age <= 65)):
    print("Ticket Price = 700₹")
else:
    print("Ticket Price = 500₹")