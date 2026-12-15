'''
Use has_python=True, has_ml=False, has_llm=True. Test AND, OR and NOT.

 '''

has_ml = False
has_python = True
has_llm = True

# Using AND operators

# TRUE

print(has_llm == True and has_python == True)
# can write as print(has_llm and has_python)

# False

print(has_python == True and has_llm == False)
# Using OR Operators
# True

print(has_llm == True or has_python == True)

# False 

print(has_python == False or has_llm == False)
