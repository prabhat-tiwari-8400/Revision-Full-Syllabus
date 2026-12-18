'''
initialize score = 75 and print excellent for 90+, Good for 70+, Average for 50+, and Fail less than 50.
'''

score = 75
if score > 90:
    print("Excellent")
elif score > 70:
    print("Good")
elif score > 50:
    print("Average")
else:
    print("Fail")