
amount = 11

for num_stars in range(1, amount + 1):
    if num_stars % 2 == 0 or num_stars == 1:
        print('*' * num_stars)

## printing stars when the number of stars is even or equal to 1, using a for loop and range function