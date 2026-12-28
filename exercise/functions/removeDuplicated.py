    
def removeDuplicated(lst):
    """
    This function takes a list as input and returns a new list with all the duplicated elements removed.
    
    Parameters:
    lst (list): A list of elements.
    
    Returns:
    list: A new list with duplicates removed.
    """
    for ele in lst:
        ele_occurrences = lst.count(ele)
        if ele_occurrences >= 2: ##remove duplicates if the element occurs more than once
            for i in range(ele_occurrences - 1):
                lst.remove(ele)
    lst.sort() 
    return lst
##only for educational purposes, the correct way is List(set(lst))
##set helps to remove duplicates from the list and then we convert 
# it back to a list using the list() function, because set() returns
#  a set object which is an unordered collection of unique elements.