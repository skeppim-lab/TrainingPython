def addElementToDict(dictionary, key, value):
    """
    Adds a new element to the dictionary with the specified key and value.
    
    Parameters:
    dictionary (dict): The dictionary to which the element will be added.
    key: The key for the new element.
    value: The value for the new element.
    
    Returns:
    dict: The updated dictionary with the new element added.
    """
    dictionary[key] = value
    return dictionary

dict = {}
addElementToDict(dict, 'name', 'Alice')  
print(addElementToDict({}, 'name', 'Alice2')) 
print(dict)