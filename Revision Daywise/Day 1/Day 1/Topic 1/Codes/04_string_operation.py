# Possible basic string Operations 

text = " I am learning a Python.  "

# Strip is used to remove unwanted space from starting and ending
print(text.strip())
# It converts all the letters to lower letter

print(text.lower())

# It converts all the letters to upper letter

print(text.upper())

# It replace the word Python with LLM

print(text.replace("Python", "LLM"))

# Calculate the length of string including white spaces , . or any special character 

print(len(text))
print(text.startswith("I"))
print(text.endswith(" Python.  "))

# Spilit every word of sentence (Text)

print(text.split())