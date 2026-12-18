'''    
Create a list, assign it to another variable, create a copy and test is / is not.
'''

a = [1,2,3,4,5,6]
b =a

print(a is b)
print(a is not b)

c = a.copy()
print(a is not c)
print(c is a)