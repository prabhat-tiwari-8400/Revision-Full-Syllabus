'''
Intialize the confidence value at 0.45 and print is confidence is less than 45 then print low confidence
score otherwise print object detected
'''

confidence = 0.45
if confidence >= 45:
    print("Object Detected")
else:
    print("Low Confidence Score")