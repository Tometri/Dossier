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

## Booleans

One type of variable is a "bool", with inly two possible values: true or false.

Boolean values often come from boolean operators.

### Boolean Operators

| Operation | Description                  |
| --------- | ---------------------------- |
| a == b    | a equal to b                 |
| a < b     | a less than b                |
| a <= b    | a less than or equal to b    |
| a > b     | a greater than b             |
| a >= b    | a greater than or equal to b |
| a != b    | a not equal to b             |

>[!NOTE]
>Boolean values can be combined with "and", "or", "not".
>Example: 
>```python
>def discount(age,member):
>	return member or age >= 65
>```
>There is an order of operations with these, "and" is evaluated before "or". Being so, using parentheses can help when combining multiple pieces of code to be compared.

## Conditionals

Conditionals use the keywords:

- if
- elif
- else

### Boolean Conversion

Python can convert things into booleans with:

```python
bool()
```

# Lists

Lists represent ordered sequences of values.

```python
items = ["gun","armor","ammo","honda civic"]
#lists can all be nested
numbers = [
	[1,2,3],
	['one','two','three'],
	[1,'two',3],
]
```

## Indexing

Indexing in python is zero-based.
```python
#indexing the first item
items[0]
#indexing the last item
items[-1]
```

## Slicing

Lists can also be sliced to pull a portion:
```python
items[0:3]
```
This indexes the list from 0, the first item, up to but not including index item 3.

The starting and ending indices are optional, leaving the first empty (items[:3]) assumes 0 as the start. The inverse, (items[2:]) starts at the third item and assumes the length of the list.

## List Mutations

An item in a list can be mutated such as this:
```python
items[0]="Taurus G2C"
```
This assigns a new item to the index at 0 (originally "gun" from the above list).

## List Functions

| Function        | Description                                               |
| --------------- | --------------------------------------------------------- |
| len()           | length of a list                                          |
| sorted()        | returns sorted version of a list                          |
| sum()           | sums the list                                             |
| min() and max() | apply to lists as they do above with integers,floats,etc. |
## List Methods

Practically everything in python is an object, and some objects carry additional things. This can be accessed with 'dot' syntax. A function attached to an object is called a method, and non-functional things are called attributes.

```python
#.append adds an item to the end of a list
list.append()
#example
items.append("One shot of vodka")
#.pop removes and returns the last element of a list
items,pop()
#search a list with .index
items.index('armor')
#alternatively
'armor' in items
```

## Tuples

Tuples are similar to lists but differ in that:

- They use parentheses rather than brackets
- They cannot be modified and are immutable
# Loops and List Comprehension

Loops repeatedly execute code. 
# Strings and Dictionaries

# Working with External Libraries

