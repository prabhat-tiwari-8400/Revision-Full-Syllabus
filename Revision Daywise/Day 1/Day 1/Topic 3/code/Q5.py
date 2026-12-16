'''
initalize accuracy = 92 and is_tested = false  first accuracy should be 90+ then check testing status
'''

accuracy = 92
is_testing = False
if accuracy > 90:
    if is_testing:
        print("Testing is Done")
    else:
        print("Testing is Failed")
else:
    print("Accuracy is less than Required")