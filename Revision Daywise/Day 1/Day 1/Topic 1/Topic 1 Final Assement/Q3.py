'''
Create an shallow copy and deep copy of nested loop list. Demonstrate he difference
'''

a = [[1,2],[3,4,5],[7,8,9]]

# Creating Shallow Copy

b = a.copy()
print(b)
b[1].append(30)

# In shallow copy we assign an independent copy of a to b but in nested loop the elements or ojects inside
# nested loop is not copied so any changes inside nested loop in either a or b also affect the other one.
print(b)
print(a)


# Creating Deep COpy


import copy

c = copy.deepcopy(a)
c[0].append(12)

# Here changes in c does not affect a because in deep copy the object or element inside the nested loop also copied
# so now c is totally indpendent of a inside nested elements were also. So they both wee refering to different means
# their own list of objects.
print(a)
print(c)

