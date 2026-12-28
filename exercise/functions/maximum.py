
def maximum(L):
    
    max_value = L[0]
    for num in L:
        if num > max_value:
            max_value = num
    return max_value