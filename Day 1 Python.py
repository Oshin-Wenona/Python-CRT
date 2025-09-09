# #1.To read two integer values and sum it
# num1=int(input('Enter the first number :'))
# num2=int(input('Enter the second number :'))
# print(f"Summation: {num1+num2}")

# #2.To read an int value and check whether it is a digit or number
# num=int(input('Enter the integer:'))
# #if-else
# if(num>=-9 and num<=9):
#     print("Digit")
# else:
#     print("Number")
# #ternary operator
# res="Digit" if(num>=-9 and num<=9) else "Number"
# print(res)

# #3. To read an integer and check whether it is a two-digit no or not
# num=int(input('Enter the digit:'))
# #if-else
# if((num>=10 and num<=99) or (num>=-99 and num<=-10)):
#     print("Two Digit Number")
# else:
#     print("Not a Two Digit Number")

# #4. To read an integer and check whether it is a three digit no
# num=int(input('Enter a Digit :'))
# res="Three Digit Number" if((num>=100 and num<=999) or (num>=-999 and num<=-100)) else "Not a Three Digit Number"
# print(res)

# #5. To read an integer and check 

# #6. To read two integer values and find the largest number
# num1=int(input('Enter the first number:'))
# num2=int(input('Enter the second number:'))
# # #if-else
# # if(num1>num2):
# #     print(f"{num1} is largest number")
# # else:
# #     print(f"{num2} is largest number")
# #ternary
# res=num1 if(num1>num2) else num2
# print(f"{res} is largest number")

# # 7. To read two integer values and find the smallest number
# num1=int(input('Enter the first number: '))
# num2=int(input('Enter the second number: '))
# res=num1 if(num1<num2) else num2
# print(f"{res} is smallest number")

# #8. To read three integer values and find the largest number
# num1=int(input('Enter the first number: '))
# num2=int(input('Enter the second number: '))
# num3=int(input('Enter the third number: '))
# #if-else
# if(num1>num2 and num1>num3):
#     print(f"{num1} is the largest")
# elif(num2>num3 and num2>num1):
#     print(f"{num2} is the largest")
# else:
#     print(f"{num3} is the largest")
# #ternary
# num1=int(input('Enter the first number: '))
# num2=int(input('Enter the second number: '))
# num3=int(input('Enter the third number: '))
# largest=num1 if(num1>num2 and num1>num3) else num2
# res=num3 if(num3>num2 and num3>num1) else largest
# print(f"{res} is the largest number")

# #9. To read three integer values and find the smallest number
# #if-else
# num1=int(input('Enter the first number: '))
# num2=int(input('Enter the second number: '))
# num3=int(input('Enter the third number: '))
# if(num1<num2 and num1<num3):
#     print(f"{num1} is the smallest")
# elif(num2<num1 and num2<num3):
#     print(f"{num2} is the smallest")
# else:
#     print(f"{num3} is the smallest")
# #ternary
# num1=int(input('Enter the first number: '))
# num2=int(input('Enter the second number: '))
# num3=int(input('Enter the third number: '))
# smallest=num1 if(num1<num2 and num1<num3) else num2
# res=num3 if(num3<num1 and num3<num1) else smallest 
# print(f"{res} is the smallest number")

#10. To read three integer values and find the middle no
# #if-else
# num1=int(input('Enter the first number: '))
# num2=int(input('Enter the second number: '))
# num3=int(input('Enter the third number: '))
# if(num1>num2 and num1<num3):
#     print(f"{num1} is the middle number")
# elif(num2>num1 and num2<num3):
#     print(f"{num2} is the middle number")
# else:
#     print(f"{num3} is the middle number45")
# #ternary
# num1=int(input('Enter the first number: '))
# num2=int(input('Enter the second number: '))
# num3=int(input('Enter the third number: '))
# mno=num1 if(num1<num2 and num1>num3) else num2
# res=num3 if(num3<num1)

# # 11. To read the month no and check whether it is a valid month no
# #if-else
# num=int(input('Enter the month number: '))
# if(num>=1 and num<=12):
#     print("It is the valid month number")
# else:
#     print("Not a valid month number")
# #ternary
# num=int(input('Enter the month number: '))
# res= "Valid month number" if(num>=1 and num<=12) else "Not a valid month number"
# print(res)

# # 12. To read the month no and print the respective no of days present in that particular month
# m=int(input('Enter the month number:'))
# if(m==1 or m==3 or m==5 or m==7 or m==8 or m==10 or m==12):
#     print('31 days')
# elif(m==2):
#     print('28 or 29 days')
# elif(m==4 or m==6 or m==9 or m==11):
#     print('30 days')
# else:
#     print('Invalid month number')

# #13. To check whether the user entered age is eligible to vote or not
# num=int(input('Enter the age:'))
# #if-else
# if(num>=18):
#     print("Eligible")
# else:
#     print("Not Eligible")
# #ternary
# res="Eligible" if(num>=18) else "Not Eligible"
# print(res)

# # 14. To read an integer value and check whether it is even or odd no
# num=int(input('Enter a number:'))
# if(num)

# # 15. Check whether it is a multiple of 3 and 5 or not
# num=int(input('Enter the integer value:'))
# if(num%3==0 and num%5==0):
#     print('Multiple of 3 and 5')
# else:
#     print('Not a multiple of 3 and 5')

# # 16. To read an integer and print FizzBuzz if it divisible 3 and 5; Fizz-3; Buzz-5
# num=int(input('Enter the integer value:'))
# if(num%3==0 and num%5==0):
#     print('FizzBuzz')
# elif(num%3==0):
#     print('Fizz')
# elif(num%5==0):
#     print('Buzz')

# # 17. Amount and print no of notes require in Indian currency dimension
# amount=int(input('Enter the amount:'))
# print(f"500---------->{amount//500}")
# amount=amount%500
# print(f"200---------->{amount//200}")
# amount=amount%200
# print(f"100---------->{amount//100}")
# amount=amount%100
# print(f"50---------->{amount//50}")
# amount=amount%50
# print(f"20---------->{amount//20}")
# amount=amount%20
# print(f"10---------->{amount//10}")
# amount=amount%10
# print(f"5---------->{amount//5}")
# amount=amount%5
# print(f"2---------->{amount//2}")
# amount=amount%2
# print(f"1---------->{amount//1}")



