def quadratic(n):
    for i in range(n):
        for j in range(n):
            print("*", end=" ")
        print()
    print("This prints a frid of size n x n - quadratic time!")
quadratic(58)            