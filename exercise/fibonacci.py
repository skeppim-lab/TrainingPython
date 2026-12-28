def fibonacci(n):
    if n <=2:
        return 1
    else:   
        return fibonacci(n - 1) + fibonacci(n - 2)


print(f"fibonacci(10) = {fibonacci(10)}")
print(f"fibonacci(45) = {fibonacci(25)}")
