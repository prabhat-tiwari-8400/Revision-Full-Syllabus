# Revision-Full-Syllabus
This Folder contain end to end from python to ML, Deep Learning, Agentic AI , Tools  => Complete AI  Engineer Syllabus from Module wise and Day wise 
### Module 1 
## Basics and Core Concepts of Python
# Day 1  
      Task :- Variable, Datatype, Operator, Conditions, Loops, List, Tuple, Set, Dictionary, Function 
      Individual Topic Practice Questions and In Last Assessment Questions

   # 1. Variable  
      Assigning a name of Value inside a Memory
      example :- name = "AI Engineer"
                 experience = 2
                 accuracy = 9.5
                 is_learning = True
            
      Here, Variable = (name = "AI Engineer", experience = 2, accuracy = 9.5, is_learning = True)
           Identifier = (name,experience,accuracy,is_learning)

      In Python Variable name refers to an object
      It is good habiit to write datatype before variable name
      Python is dynamically typed language means it is not mandatory to inialize datatype before name of the variable

# 2. Datatype:-
     It defines the type of data which variable stores.
     example :- experience = 2 it is int type 

     There are Different types of Data Class exist in Python
 **<u>    1. On Basis of Primitive/ Pre-defined Datatypes are :-  **</u>
      (i) `int`  (contain all the non decimal positive and negative values including 0 and excluding decimal Values)

     (ii) `float` (Contain all the decimal  positive and Negative values excluding zero)

      (iii) `string` (contain text or character inside double quotes (""))

      (iv) `bool` (contains two values either True or False)

      (v) `None` (Shows empty or not any value assigned)

 **<u>    2. On the basis of Collection Data-types : **</u>

      (i)`list` (A list is an ordered, mutable (changeable) collection of items that allows duplicate values. It is written with square brackets [].)  

      (ii) `Tuple` (A tuple is an ordered, immutable (unchangeable) collection of items that allows duplicate values. It is written with round brackets ().)

      (iii) `dict` (•  dictionary is an ordered (as of Python 3.7+), mutable collection that stores data in key-value pairs. Keys must be unique, while values can be duplicated. It is written with curly braces {}.)

      (iv) `set` (• Definition: A set is an unordered, mutable collection of unique items (duplicates are automatically removed). It is written with curly braces {}.)

# Mutable Data-types :-
The Datatypes in which We can change the value after becoming an Object is called Mutable data-type.
"Mutable datatype":- set, dict, and list ...(these 3 are mutable data types)
example :- skills = ["python","ML"]
           skills.append("LLM")
           print(skills)
          
     Expected Output :- ['python', 'ML', 'LLM']

# Immutable Datat-types :-
The Datatypes in which We can't change the value after becoming an object is termed as Immutable data-types.
"Immutable Datatypes" :- int, float, bool, str(string), tuple
example :- name = "python"
           name = name + "Programming"
           print(name)

     Here Orignal String is not modified. A New String is assigned with name and that was refering in second time.

# To check Datatypes in Python 
 print(type(identifier_name))

 example :- name = "Rahul"
            age = 22
            print(type(name))                // output:  str
            print(type(age))                 // output is : int

# Memory and Object Identity
 a = [10,20,30]
 b = a
 b.append(40)
 print(a)
 print(b)

 Expected output :- [10,20,30,40]                 // This is because a and b both are refering to same liat of object
                    [10,20,30,40]                    so any changes in a or b affted another one.

# Difference between (==) and (is) :-
(==) refers to compare the value of object
(is) is used to check both value and object were referencing to same object or not

example :-
a = [1,2,3]  and b = [1,2,3]
print(a==b)     / True
print(a is b)   /False  because a and b refrecing to their own list of object

# None Datat-type :-
means - Not any value assigned yet.
example :- model_output = None    or
if model_output is None:
              print("Model has not generated output")

AI Use case :- Useful in AI application for API responses, model output or optional value

# String Operation:-
There are various operation which can perform in string. Lets uderstand with example:-

text = "  I am learning python for AI  "
1. print(text.strip()) :- Use to remove unwanted space from starting and ending of the sentence
   expected output :- I am learning python for AI
2. print(text.lower()) :- Use to make every words in small letter 
   expected output :- i am learning a python for ai
3. print(text.upper):- Use to capitalize eaxh letters of every senetence and words
   expected output :- I AM LEARNING PYTHON FOR AI
4. print(text.replace("python","LLM")):- It replaces the word python by LLM in sentence
   expected output :- I am leaning LLM for AI
5. print(text.split()) :- It split(Separate) the every words of the senetence.
   expected output :- ['I', 'am', 'learning', 'LLM', 'for', 'AI']
6. print(text.startwith("I")) :- used to print the text that starts with word I.
   expected output :- False (because here text started with space)
7. print(text.endswith("AI")):- means print the text that ends with word AI.
   expected output :- False , because here it ends with space
8. print(len(text)):- It calculate the length of string means(total alphabates + whitespace + character including comma and full stop or slash)

# f-String :- 
used to make dynamic output
example :- model = "YOLOv11"
           accuracy = 95.5
           print(f"Model:{model}, Accuracy:{accuracy})

   Expected Output :- Model: YOLOv11, Accuracy: 95.5

Use Cases :- for logging, API message and AI models outputs

# KeyWords :-
They are reserved words in python menas -> They have fix meaning in python 
A keywords can not be used as identifiers 
example :- False, True, in, while, from, return, break, await, global, def, case, yield, lambda, if , else, elif, or, not, None, del, as......etc.

# Comments :-
Starting with '#'
Highlight with basically Green Colour
These lines were basically for uman read to understood the line of code not for machine to execute
For multiline Comments we use triple quotes ('''    ''')

# Style Guide :-
Help to assign the name of different identifier so that easily can be understood

1. Snake Case :- using underscore between words such as :- total_price
2. Camel Case :- first small letter of word and other is capital such as :- totalPrice
3. Pascal Case :- First letter should be capital of all words such as :- TotalPrice

Python Follows Basically Snake Case

# Difference between Deep copy and Shallow copy :-
1. Shallow Copy :- 
It is normal process of copying 
It does not copying the nested 
example :- a = [1,2,3,4,5]
           b = a.copy()
           print(b)                   // [1,2,3,4,5]

      but 

           a = [[1,2],[2,3],[4,6]]
           b = a.copy()
           b[1].append(10)
           print(a)                       //[[1,2],[2,3,10],[4,6]]  Here also appended in a because a is not 
           print(b)                       //[[1,2],[2,3,10],[4,6]]  idependent just array is copied not nested copied

2. Deep Copy :- 
I copies al the elements as well as inside of nested loops also
example :- 
           a = [[1,2],[2,3],[4,6]]
           b = copy.deepcopy(a)
           b[1].append(10)
           print(a)  // [[1,2],[2,3],[4,6]]     Here a is not changes only changes occur in b means b is now 
           print(b)  // [[1,2],[2,3,10],[4,6]]   totally independent of a. Any changes in b doesn't affect a. 
 


