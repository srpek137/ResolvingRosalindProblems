def rabbit_pairs(n, k):
    # Initialize an array to store the number of rabbit pairs for each month
    F = [0] * (n + 1)

    # Base cases
    F[1] = 1
    F[2] = 1

    # Compute the number of rabbit pairs for each month
    for i in range(3, n + 1):
        F[i] = F[i - 1] + k * F[i - 2]

    # Return the result for the n-th month
    return F[n]


# Example usage:
n = 31
k = 3
print(rabbit_pairs(n, k))  # Output will depend on the values of n and k