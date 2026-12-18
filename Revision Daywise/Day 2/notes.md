# LOOPS :-
Suppose we want to print a block of code multiple time. So instead, of writing multiple times of same code of line we use loops.

With the help of loop we can write same line of code to any number of time

example :- for i in range(5):
             print("Hello AI")

1. For Loops :-
We use when we have to execute over sequence or collection of elements.
example :- skills = ["Python", "ML", "LLM", "Deep Learning"]
           for skill in skills:
             print(skill)

@ Range Function :- 
It is used to generate the number of sequnce.
Most Common function of for loop

SYNTAX = range(start, stop, steps)

example :- for i in range (2,11,2):
            print(i)

Practical Use :- 
(1).  for epoch in range(1,6):
       print("Training Epoch:", epochs)

(2) chunks = ["Chunks1", "Chunks2", "Chunks3", "Chunks4"]
    for chunk in chunks:
        print(chunk)

2. While Loops :-
A while loop repeteadly execute a block of code as long as its condition is True.
SYNTAX = while (condition):

Example :- count = 1
           while count <= 5:
             print(count)
             count += 1


@ Difference between FOr lops and While Loops 

@ For Loops :-
(I) Iterate over an sequence
(II) Know the numbr of iteration before start iterating 
(III) Basically range function is used
(IV) Used to Process the Dataset Element
Example :- for i in range(1,6):
              print(i)

@ While Loops :-
(I) It rus meand iterate on basis of condtions
(II) It is not necessaryor mandatory to know the iteration before processing 
(III) Conditions and countes basically used
(IV) Retry/ wait /condition based processing
Example :- i = 1
           while count < 5:
             print(i)
             i += 1

@ Infinite Loops :- 
When the condition is always True then loop will never end.
Example :- count = 1
           while cunt <= 5:
             print(count)

@ Practical Example :- 
        accuracy = 50
        epoch = 1
        while accuracy < 90:
            print("Training Epoch:",epoch)
            accuracy += 10
            epoch += 1
        print("Target Accuracy Achieved :", accuracy)

# Break Statement :-
It is used to terminate the loop when the condition is reached there.
It terminate the Loops.
Next Iteration will not iterate
Example :-
        count = 1
        while count <= 10:
            print(count)

            if count == 5:
                break

            count += 1

# Continue Keyword :-
It is used to skip the current iteration of the loop.
Only current iteration skipped
Next iteration iterates.
Example :- 
        count = 1
        while count < 5:
            count += 1
            if count == 3:
                continue
            print(count)

    

