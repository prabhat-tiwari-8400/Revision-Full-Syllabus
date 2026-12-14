''' PDF Text cleaning Questions 
raw_text = "  BHAgat Singh was an INDIAN revolutionary  "
clean_text = raw_text.strip()
clean_text = clean_text.lower()
clean_text = clean_text.replace("indian", "Indian")
words = clean_text.split()

print("original:",raw_text)
print("cleaned:",clean_text)
print("words:",words)
print("Total Characters:",len(clean_text))

What happen if we write clean_text.lower() instead of clean_text = clean_text.lower(0)
'''