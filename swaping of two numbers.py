#swaping of two numbers
'''problem statement get an input for Alice and bob salary
then swap their income and print there new income'''

num1=int(input("enter the Alice salary"))
num2=float(input("enter the Bob salary"))
print("Initial salary")
print("Alice's salary",num1)
print("Bob's salary1",num2)

temp=num1
num1=num2
num2=temp
print("After swaping")
print("Alice salary",num1)
print("Bob salary",num2)

'''variable discription
VARIABLE        DATATYPE       DISCRIPTION
NUM1 & NUM2     int and float  to store alice and bob salary
temp            int            act as temperory variable to store '''
