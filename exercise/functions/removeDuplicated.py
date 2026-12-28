    
def removeDuplicated(lst):
    """
    This function takes a list as input and returns a new list with all the duplicated elements removed.
    
    Parameters:
    lst (list): A list of elements.
    
    Returns:
    list: A new list with duplicates removed.
    """
    unique_values = []
    for ele in lst:
        if ele not in unique_values:
            unique_values.append(ele)
    unique_values.sort()
    return unique_values
##only for educational purposes, the correct way is List(set(lst))
##set helps to remove duplicates from the list and then we convert 
# it back to a list using the list() function, because set() returns
#  a set object which is an unordered collection of unique elements.