# Topic 2
## Task :- Python Operators

Operators :- 
Operators are special symbol or keywords that perform operations on variable and values.
example :- a = 10
           b = 5
           result = a+b
           print(result)

    // output = 15

# Types of Operators :-
1. Arithematic Operators :-
It performs mathematical Operations.
Operators :- 
" '+' -> Addition ,'-'-> Subtraction ,'*'-> Multiplication,'/'-> Division,'//'-> Floor Divison,'%'-> Modulus(Reaminder),'**'-> Exponential  "

Use Case Example :-   for epochs in range(1,21)
                    if epochs % 5 == 0:
                       print("Evaluate model at epochs:",epochs)

2. Comparison Operator :- 
It is used to compare two values and return the result as Boolean datatypes.
Operators :- 
(" '=='-> comparsion, '!='-> not equal to, '>'-> greater than,'<'-> less than, '>='->greater than or equal to, '<='-> less than or equal to)

Use cases :-       confidence = 0.87
                   threshold = 0.70
                   if confidence >= threshold:
                      print("Object Detected")
                   else:
                      print("Object Rejected")

3. Logical Operators :- 
It combine multiple conditions
operators :-
" 'AND', 'OR', 'NOT' "
Use Case :- (Practical RAG Example)
            retrieved_document = 5
            similarity_score = 0.82
            if retrieved_document >0 and similarity_score >= 0.70:
                print("Generated Using Text")
            else:
                print("Insufficient Information")
@ Truth Table :-
(1). For AND operator -> only and only true if both the operand values were true otherwise False
(2). FOr OR operator -> True when any one of operand value is true and only False when both operand have false       value 
(3). For NOT operator -> Make the reverse decision of operands

4. Assignment Operator :-
It is used to assign or update variable values
Operator :- " '=', '+=', '-=', '*=', '/=', '//=', '%=', '**=' " 

Use Cases :-      total_epochs = 0
                  toal_epochs += = 10
                  toal_epochs -= 10
                  total_epochs *= 10
                  total_epochs %= 10
                  print(total_epochs)

5. Membership Operators :- 
It checks whether elements an element exists inside a sequence or collection
operators :- 
" 'in', 'not in' "

Use Cases :-     query ="Explain Machine Learning"
                 if "machine learning" in query.lower();
                    print("ML- Related Query")

6. Identity Operators :-
They are used to check the list of object which is referenced by variable.
Operators :- " 'is', 'is not' "

Example :- a = [10,20,30,40,50]
           b = a
           c = a.copy()
           print(a is b)        // True because both object refers to same list of object
           print(a is c)        // False because both are refrencing to their own (difference)list of object
           print(a is not c)    // True because a==c but not is c because both have independent list of objects.

7. Bit-Wise Operator :- 
It work on binary representation of integers.
Operators :-
" '&'->AND,  '\|'-> Division, '^'->XOR, '~'->NOT, '<<'-> Left Shift, '>>'-> Right Shift ".

@ Comparison Operator is always compare object identity (not value not dataypes).


