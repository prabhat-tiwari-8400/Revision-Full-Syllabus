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