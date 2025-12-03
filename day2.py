# print('Hello First')
# print('Hello Second')
# print('Hello)
# print('Hello Third')

 
# while True: 
#     a = int(input('Enter a number '))
#     if a % 2 == 0:
#         print(f'{a} is even')
#     else:
#         print(f'{a} is odd')



# while True:
#     a = int(input('Enter first number '))
#     b = int(input('Enter second number '))
#     print(f'{a} divided by {b} is {a/b}')

# while True:
#     try:
#         # risky code
#         # code that can throw errors
#         pass
#     except:
#         # alternative code
#         # code to run when there is error
#         pass
    



    
while True:
    try:
        a = int(input('Enter first number '))
        b = int(input('Enter second number '))
        print(f'{a} divided by {b} is {a/b}')
    except ZeroDivisionError:
        print('scond number cannot be 0')
    except ValueError:
        print('inputs must be numbers')
    except Exception as e:
        print(type(e))
        print('An error occured')
    else:
        print('i am else')
    finally:
        print('Thank you for visiting us.')
