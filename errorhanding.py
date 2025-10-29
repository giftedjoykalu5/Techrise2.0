#retirement age calculator.
# worker_age=input("enter worker age").strip()
# if worker_age.isdigit():
#     age=int(worker_age)
#     retirement_age=age +35
#     print (retirement_age)
# # else:
#     print("wrong input write age in figures")
# try:
#     value=int(input("enter a number: "))
#     result=100/value
#     print(result)
# except ZeroDivisionError:
#     print("you cannot divide by zero")
    
# except ValueError:
#     print("enter number in figure")
    
# finally: 
# #     print("😊😊😊😊😊😊😊😊")
# try:
#     worker_age=18
# raise ValueError("enter age in figure")
# age=int(worker_age) 
# if not 18<=age <= 25:
#     raise ValueError ("worker\'s age must be better 18 and 25")
# except ValueError as e:
#open user password file
# #
# password=()
# try:
#     user_data=open("data txt","r").strip()
#     content =user_data.read()
# except FileNotFoundError:
#     print("file not found.")
# finally:
#     print("closing file...")
#strong numbers collection
class zeroError(Exception):
    """this is the error raised if the number is Zero"""
    pass
Even_numbers=[]
while True:
    try:
        numbers=input("enter any number").strip()
        if not numbers.isdigit():
            raise ValueError("enter number in figure")
        Numbers=int(numbers) 
        if numbers==0:
            raise ZeroDivisionError
        if Numbers <=2:
            raise ValueError("Enter a number >=2")
    except ValueError as n:
        print(f"Enter correct number:{n}")
        break
    else: 
        if Numbers %2==0:
            print(f"{Numbers}is an even number")
            Even_numbers.append(numbers)
            print(f"Even number are:{Even_numbers}")
        else:
            print("the number is odd")
    finally:
        print("i am  angry")
        

