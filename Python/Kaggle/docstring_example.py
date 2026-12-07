def plus_one(num1):
    """
    This function takes a number as input and returns the number incremented by one.

    Parameters:
    num1 (int or float): The number to be incremented.

    Returns:
    int or float: The input number incremented by one.
    """
    return num1 + 1

plus_one(5)  # Example usage, should return 6
print(plus_one(5))  # This will print 6
print(plus_one(5.5))  # This will print 6.5
help(plus_one)  # This will display the docstring for the plus_one function
help(plus_one(5))  # This will display the docstring for the plus_one function and show the result of calling the function with 5 as an argument