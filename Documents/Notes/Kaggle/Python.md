---
tags:
  - kaggle
  - python
  - concept
course: Kaggle
status: complete
---

# Welcome to Python

Python was used in the [[IntroToProgramming]], and will be used in [[IntroToMachineLearning]].

## Arithmetic Operations

As covered in [[IntroToProgramming#Arithmetic]], Python can be used to perform arithmetic. There are a few operations, however, that were not initially covered. 

| Operator | Name           | Description                                    |
| -------- | -------------- | ---------------------------------------------- |
| a + b    | Addition       | Sum of a and b                                 |
| a - b    | Subtraction    | Difference of a and b                          |
| a * b    | Multiplication | Product of a and b                             |
| a / b    | True Division  | Quotient of a and b                            |
| a // b   | Floor Division | Quotient of a and b, removing fractional parts |
| a % b    | Modulus        | Integer remainder after division of a and b    |
| a ** b   | Exponentation  | a raised to the power of b                     |
| -a       | Negation       | The negative of a                              |
The order of operations are evaluated by PEMDAS--Parentheses. Exponents, Multiplication/Division, Addition/Subtraction.

### Functions for Arithmetic

There are a number of functions built in to work with numbers:

| Function | Description                               |
| -------- | ----------------------------------------- |
| min()    | Returns the minimum of its argument       |
| max()    | Returns the maximum of its argument       |
| abs()    | Returns the absolute value of an argument |
| int()    | Converts argument to an integer           |
| float()  | Converts argument into a float            |

# Functions and getting Help

Python includes many built-in functions as well as allowing users to create their own. One of the most important python funtions is:

```python
help(print)
```
This outputs:

```python
Help on built-in function print in module builtins:                                                                                                                                                                                 

print(*args, sep=' ', end='\n', file=None, flush=False)
    Prints the values to a stream, or to sys.stdout by default.

    sep
      string inserted between values, default a space.
    end
      string appended after the last value, default a newline.
    file
      a file-like object (stream); defaults to the current sys.stdout.
    flush
      whether to forcibly flush the stream.
```
The help function displays:

- The header of the function used as the argument
- An English description of what the function does

>[!NOTE]
>When looking up a function use the name of the function itself rather than the result of calling the function

Additionally, the help function can be used on a function being called, exampled here:

```python
 help(print("Dog"))
Dog
Help on NoneType object:                                                                                                                                                                                                            

class NoneType(object)
 |  The type of the None singleton.
 |
 |  Methods defined here:
 |
 |  __bool__(self, /)
 |      True if self else False
 |
 |  __eq__(self, value, /)
 |      Return self==value.
 |
 |  __ge__(self, value, /)
 |      Return self>=value.
 |
 |  __gt__(self, value, /)
 |      Return self>value.
 |
 |  __hash__(self, /)
 |      Return hash(self).
 |
 |  __le__(self, value, /)
 |      Return self<=value.
 |
 |  __lt__(self, value, /)
 |      Return self<value.
 |
 |  __ne__(self, value, /)
 |      Return self!=value.
 |
 |  __repr__(self, /)
 |      Return repr(self).
 |
 |  ----------------------------------------------------------------------
 |  Static methods defined here:
 |
 |  __new__(*args, **kwargs)
 |      Create and return a new object.  See help(type) for accurate signature.
```

Python runs the print function first, then provides help with the output.

Functions can also be created by the user, as shown in [[IntroToProgramming#Functions]]. Thus a full overview will not be done over, however to recap:

-  Functions are introduced with 'def' followed by a header and a colon.
- The body follows the colon and runs when the function is called.
- 'return' is a keyword uniquely associated with functions, it exits a function immediately and passes a value to the calling context.

## Docstrings

A docstring is a triple-quoted, potentially multi-line, string that comes immediately after a header. Calling help on a function displays a docstring.

```python
def plus_one(num1):

    """

    This function takes a number as input and returns the number incremented by one.

  

    Parameters:

    num1 (int or float): The number to be incremented.

  

    Returns:

    int or float: The input number incremented by one.
	
	>>> plus_one(5)
	
	6
	
    """

    return num1 + 1

  

plus_one(5)  # Example usage, should return 6

print(plus_one(5))  # This will print 6

print(plus_one(5.5))  # This will print 6.5

help(plus_one)  # This will display the docstring for the plus_one function

help(plus_one(5))  # This will display the docstring for the plus_one function and show the result of calling the function with 5 as an argument
```

>[!NOTE]
>Functions can be supplied as arguments to other functions, these are referred to as "higher order functions".


# Booleans and Conditionals

# Lists

# Loops and List Comprehension

# Strings and Dictionaries

# Working with External Libraries

