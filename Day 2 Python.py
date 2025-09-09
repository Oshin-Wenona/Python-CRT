# #1. ATM withdrawal validation
# amount=int(input('Enter the amount:'))
# if(amount<=5000 and amount%100==0):
#     print("Allow Withdrawal")
# else:
#     print("Insufficient Amount")
# #2nd method
# amount=int(input('Enter the amount:'))
# act_balance=5000
# if(amount<=act_balance and amount%100==0):
#     print("Withdrawal Successful")
# else:
#     print("Insufficient Balance")

# #2. Traffic signal decision
# color=str(input('Enter the Traffic light color:'))
# color="Red", "Yellow", "Green"
# if(color==Red):
#     print("Stop Immediately")
# elif(color==Yellow):
#     print("Get ready to move")
# elif(color==Green):
#     print("You can go")
# else:
#     print("Not the traffic light color")

# #3. Movie ticket pricing
# age=int(input('Enter the age:'))
# if(age<12):
#     print("Ticket=Rs 150")
# elif(age>=12 and age<18):
#     print("Ticket=Rs 200")
# elif(age>18):
#     print("Ticket=Rs 300")

# #4. Employee overtime pay
# working_hour=int(input('Enter the no of hours:'))
# if(working_hour>8):
#     print("Rs 100 per extra hour")
# else:
#     print("No overtime pay")

# #5. Restaurant discount system
# bill=int(input('Enter the bill:'))
# if(bill>1000):
#     print("10% discount")
#     discount=bill*0.1
#     print("Discount amount:",discount)
# if(bill>500):
#     amount=bill*5%100
#     discount=bill*0.05
#     print("Discount amount:",discount)
# if(bill<=500):
#     print("No discount")

# #7. Water Reminder app
# hours=int(input('Enter the no of hours since you drank water:'))
# if(hours>4):
#     print("You are dehydrated! Drink water now!")
# elif(hours>=2 and hours<=3):
#     print("Drink a glass of water")
# elif(hours<2):
#     print("You're fine")

# #sequence data types
# List=[10,20,30,40]
# Tuple=(10,20,30,40)
# Set={10,20,30,40} 
# print(List,type(List))
# print(Tuple,type(Tuple))
# print(Set,type(Set))   

# #range
# #range(stop)
# #range(start,stop)
# #range(start,stop,stepsize)
# R1=range(10)
# print(R1)
# print(type(R1))
# #for stop
# for i in range(10):
#     print(i)
# #for start,stop
# for i in range(11,16):
#     print(i)
# #for start,stop,stepsize
# for i in range(1,11,2):
#     print(i)

# #1. To print natural no from 1 to n 
# n=int(input('Enter the number:'))
# print(f"Natural Numbers from 1 to {n}")
# for i in range(1,n+1):
#     print(i)

# #2. to print natural no from n to 1
# n=int(input('Enter the number:'))
# print(f"Natural numbers from n to{1}")
# for i in range(n,0,-1):
#     print(i)

# #3. to print even no from 1 to n
# n=int(input('Enter the number:'))
# print(f"Even numbers from 1 to {n}")
# for i in range(2,n+1,2):
#     print(i)

# #4. even no from n to 1
# n=int(input('Enter the number:'))
# print(f"Even numbers from n to {1}")
# for i in range(n,0,-1):
#     if(i%2==0):
#         print(i)

# #5. odd no from 1 to n
# n=int(input('enter the number:'))
# print(f"Odd numbers from 1 to{n}")
# for i in range(1,n+1,2):
#     print(i)

# #6. odd no from n to 1
# n=int(input('Enter the number:'))
# print(f"Odd numbers from n to {1}")
# for i in range(n,0,-1):
#      print(i)

# #7. multiplication table of n
# n=int(input('Enter the value:'))
# print(f"Multiplication Table of {n}:")
# for i in range(1,11):
#     print(f"{n} * {i} = {n*i}")


   