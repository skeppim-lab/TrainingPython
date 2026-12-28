
def sumList(lst):
    """
    This function takes a list of numbers as input and returns the sum of all the numbers in the list.
    
    Parameters:
    lst (list): A list of numbers.
    
    Returns:
    int or float: The sum of all the numbers in the list.
    """
    sum = 0
    for num in lst:
        sum += num
    return sum
##note: this is only for educational purposes the correct 
# way to do this is using the built-in sum() function in python