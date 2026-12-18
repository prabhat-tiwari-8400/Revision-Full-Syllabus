# Conditional Statements 

It is used to choose the condition either one of them from multiple condition is true and tht being executed

#  If Statement :-
It is used to execute the code when if condition is true
example :- accuracy = 95
           if accuracy >= 90:
             print("Model is Good")

# if - else Statement :-
It is used when if condition is not true then else condition will be executed.
exmple :- accuracy = 95
          if accuracy >= 90:
            print("Model is Good")
          else:
               print("Model is not Good")

# if - elif - else Statement :
When more than two conditions were given then we use this to get either one of them is correct
example :- accuracy = 85
           if accuracy >= 90:
             print("Excellent Model")
           elif accuracy >= 70:
             print("Good Model")
           else:
                print("Poor Model")

# Multiple Conditions [and , or , not]
It is used when we add operators to conditional statements.
example :-    accuracy = 95
              is_tested = True
              if accuracy >= 90 and is_tested:
                 print("Model Ready for Deployment")
              else:
                   print("Model need Improvement")

# Nested if - statement :-
We use when we give multiple conditions inside conditional statement
example :-   accuracy = 95
             is_tested = True
             if accuracy >= 90:
                print("Accuracy is good")
                if is_tested:
                    print("Model is ready")
                else:
                     print("Testing Pending !!")
             else:
                  print("Improvement Needed")
