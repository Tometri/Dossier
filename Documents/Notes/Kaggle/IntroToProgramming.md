# Intro to Programming

Python is a popular programming language for data science. Programming is writing (programming) instructions (code) to have a computer perform a certain task.

## Arithmetic and Variables

### Printing

One of the simplest tasks to have a computer perform is printing a message. In python a message is printed with the code:

```python
print("Hello, world!")
```
with 'print()' being the function and the text inside the parentheses, with single or double quotes for strings, is the output to be printed.

### Arithmetic

We can also print the value of arithmetic operations (addition, substraction, multiplication, or division).

```python
print(1+2)
```
this outputs "3". For arithmetic operations as these quotations aren't needed.

Operation|Symbol|Example
-|-|-
Addition|+|1 + 2 = 3
Subtaction|-|3 - 2 = 1
Multiplication|*|2 * 2 = 4
Division|/|6 / 3 = 2
Exponent|**|3 ** 2 = 9

You can control the order of operations in long calculations using parentheses, though python generally follows the PEMDAS rule when deciding order of operations.

```python
print (((1+3)*(9-2)/2)**2)
```

### Comments

Comments are used to annotate what code is doing, to help others understand your code, and can be helpful when reviewing old code.

To indicate that a line is a comment a pound sign is used as the first character on a line. Comments are ignored by the computer.

```python
# This is a comment
```

### Variables

A variable holds an assigned value.

```python
# Creating the variable 
variable1 = 2+2
# Printing the variable
print(variable1)
```

You must create a name for a variable and meet the requirements to use it. Those being:
1. Can't use spaces.
2. Can only use letters, numbers, or underscores.
3. Can't start with a number.
4. An equal (=) sign is used to assign value.
#### Manipulating Variables

Values may be overridden by reassigning a new value

```python
var1 = 1
print(var1)
#var1 will output "1"
var1 = 2
print(var1)
#var1 will now print "2"
```

When assigning a value to a variable, that value is stored for the code which follows.

```python
#var1 will hold the value of "1"
var1=1
print(var1)
#Since this value is stored we can increment it
var1=var1+1
print(var1)
#var1 will now print 2
```

Multiple variables may be used. In one program.

### Debugging

Common errors are syntax and name errors. NameErrors indicate that a variable being called may include a typo, and a SyntaxError may indicate the inappropriate useage of a function.

## Functions

A function is a block of code which performs a specific task. As noted [[IntroToProgramming#Printing| above]], 'print()' is an example of a function. While the print function is native to python, you can also create your own.

```python
#Defining a function to add 1 to a variable
def plus_one(input_var):
	output_var = input_var + 1
	return output_var
```

Functions are composed of a header and a body.

### Header

The function header defines the function name and arguments. A header:

- Begins with 'def', telling python a function is being defined.
- In the example the function is plus_one.
- The argument is input_var. The argument names the variable used as input to the function. It must be enclosed in parentheses following the function name. A function may contain no or multiple arguments.
- After defining the function name and enclosing its arguments, a colon ends the header.

### Body

The body defines the work of the function.

- Code within the body must be indented by four spaces, whether by using tab or the space bar*4.
- Function bodies run from top to bottom.
- The argument is taken as input (input_var).
- A new variable (output_var) is created by the function.
- The return code returns the value in output_var as the function output.

### Running the Function

To run the function plus_one:

```python
one_plus_one = plus_one(1)
#to verify run
print(one_plus_one)
```

#### Scope of Variables

Variables defined within a function are scoped locally, they are accessed only within the function. Variables can be defined outside functions, making the scope global and accessible anywhere.

#### Functions with Multiple or No Arguments

To add multiple arguments, simply add more within the parentheses in the header separated by a comma.

```python
def multi_arg(arg1,arg2,arg3):
	arg4 = arg1 + arg2 + arg3
	return arg4
```

Functions may also hold no arguments or a return statement:

```python
#define
def hello():
	print("Howdy fella!")
#run
hello()
```

## Data Types

Data types determine the type of action that can be performed with them. There are many including, and not limited to:

- Integers
- Floats
- Booleans
- Strings
- Dictionaries
- Sets
- Lists
- Tuples
- Etc.

### Integers

Integers are numbers without any fractions. They can be:

- Negative (-1,-2,-3)
- Zero (0)
- Positive (1,2,3)

### Floats

Floats are numbers with fractional parts.

- 1.
- 1.0
- 1.00
- 27/7

###  Booleans

Booleans are either:

- True
- False

### Strings

Strings are a collection of characters contained in quotations, they can be:

- Alphabet letters
- Punctuation marks
- Numerical digits
- Symbols
- A string can also be empty: ""

