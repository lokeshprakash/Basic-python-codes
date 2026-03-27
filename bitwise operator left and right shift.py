#program to do left shift and right shift
'''what is left and right shift?In Python, left and right shifts are bitwise operators that
manipulate the binary representation of integers.The left shift operator (<<) shifts bits to
the left, effectively multiplying the number by a power of two, while the right shift operator
(>>)shifts bits to the right, effectively performing integer division by a power of two. '''
edge1=int(input())
edge2=int(input())
leftshift=edge1<<edge2
rightshift=edge1>>edge2
print("leftshifted value",leftshift)
print("rightshifted value",rightshift)
