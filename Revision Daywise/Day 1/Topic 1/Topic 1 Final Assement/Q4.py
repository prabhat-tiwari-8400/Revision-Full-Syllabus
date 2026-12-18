'''
Demosntrate == and is with two lists
'''

a = [1,2,3,4,5]
b = a

# Here both are true because we assign list to b same a ==b is true
# and the a and b identifiers are refering to same list of object so make changes in a or b also affect another one 
# that's why a is b also true 
print(a==b)
print(a is b)

c = a.copy()

# Here a ==c because here ve copy the list from a and assign it to c so in the term of coparison a==c is True.
# but we can make changes in either a or c does not affect the other one so a is c is : False

print(a ==c)
print(a is c)