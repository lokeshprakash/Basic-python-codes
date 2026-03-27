'''In Python, you use the built-in input() function to get data from the user through the console.
This function pauses the program and waits for the user to type something and press the Enter key. 
1. Basic Input (String)
The input() function always returns the user's entry as a string data type, even if they type numbers.
'''
name=input()
print(name)
print(type(name))
'''2. Numerical Input (Integer/Float)
To perform mathematical operations, you must convert the input string to the appropriate numerical type using int() or float().'''
intnum=int(input())
print(intnum)
print(type(intnum))

floatnum=float(input())
print(floatnum)
print(type(floatnum))

'''3. getting input by showcasing a message'''
name2=input("enter your name")
print(name2)
print(type(name2))

intnum2=int(input("enter integer number"))
print(intnum2)
print(type(intnum2))

floatnum2=float(input("enter float number"))
print(floatnum2)
print(type(floatnum2))
