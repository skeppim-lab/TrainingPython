import time
start_time = time.time()
for i in range(0,8):
    for j in range(5,21):
        print(j, end=" ")
    print()
end_time = time.time()
print(f"Execution time: {end_time - start_time} seconds")