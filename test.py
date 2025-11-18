try:
    L1 = [1,2,3]
    print(L1[9])
except IndexError:
    print("Index out of range")
else:
    print("The try block successfully worked")
'''
3
The try block successfully worked
'''


try:
    L1 = [1,2,3]
    print(L1[9])
except IndexError:
    print("Index out of range")
else:
    print("The try block successfully worked")
'''
Index out of range
'''
