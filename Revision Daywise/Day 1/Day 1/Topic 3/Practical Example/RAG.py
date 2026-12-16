'''
initaize the document_found = 3, similarity score = 0.82, and if document found is greater  than zero and similarity sore is 
greater than 0.70 then print Answer Generated otherwise print No Relevent Context
'''

document_found = 3
similarity = 0.82

if document_found >0 and similarity >= 0.70:
    print("Answer Generated")
else:
    print("No Relevent Context")