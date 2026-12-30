def count_up(n):
    if n < 0:
        print("Please enter a non-negative integer.")
        return

    # Base case: stop at 0
    if n == 0:
        print(0)
        return

    # Recursive step: count up to n - 1 first, then print n
    count_up(n - 1)
    print(n)


def count_down(n):
    if n < 0:
        print("Please enter a non-negative integer.")
        return

    # Print current number first
    print(n)

    # Base case: stop after printing 0
    if n == 0:
        return

    # Recursive step: count down from n - 1
    count_down(n - 1)


# Call the functions
count_up(5)
print("---")
count_down(5)
