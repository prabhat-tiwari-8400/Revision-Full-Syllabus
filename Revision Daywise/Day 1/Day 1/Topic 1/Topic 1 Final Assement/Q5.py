'''
Take the input string and clean it using methods 
'''
text = "  WE are currently wORking on the Project of Shaheed Drone Detection and Interceptor Detection at production level." \
"We have to comPLete it witHin a month.    "

# Performing String Operations 

print(text.strip())
print(text.lower())
print(text.title())
print(text.replace("Project","Assignment"))
print(text.split())
print(text.startswith(" WE"))
print(text.endswith(" month.    "))

raw_text = "     WE are currently wORking on the Project of Shaheed Drone Detection and Interceptor Detection at production level." \
"We have to comPLete it witHin a month.   "
clean_text = raw_text.strip()
clean_text = clean_text.lower()
clean_text = clean_text.title()
clean_text = clean_text.replace("Project","Assignment")
length = len(clean_text)
explit = clean_text.split()

print("Original Text:",raw_text)
print("Cleand Text:",clean_text)
print("Length of words :",length)
print("After Split:",explit)



