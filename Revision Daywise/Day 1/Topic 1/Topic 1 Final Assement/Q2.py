'''
Create a list assign it to another variable , append an element. Explain the result
'''
a = [1,2,3,4,5]
b = a.copy()
b.append(20)

# Here any changes made in b does not affect a because b has an independent list means bothe list were refering to 
# their own list of object
print(b)
print(a)

c = [1,2,3,4,5,6,7,8,9,10]
d = c
d.append(25)

# Any changes in d also changes in c meand changes in d also affect c because they both c and d were also refering
# same list of object
print(c)
print(d)
