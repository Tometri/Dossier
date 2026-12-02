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

Operation | Symbol | Example
Addition | + | 1 + 2 = 3
Subtaction | - | 3 - 2 = 1
Multiplication | * | 2 * 2 = 4
Division | / | 6 / 3 = 2
Exponent | ** | 3 ** 2 = 9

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

You must create a name for a variable and meet the requirements to use it. Those being that they can't use spaces, they can only use letters/numbers/underscores, and can't start with a number. Then the equals sign must be used to assign a value.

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