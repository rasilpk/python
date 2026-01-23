N = 4
for i in range(1, N + 1):
    print("*" * i + " " * (2 * (N - i)) + "*" * i)
for i in range(2):
    print("*" * (2 * N))
for i in range(N, 0, -1):
    print("*" * i + " " * (2 * (N - i)) + "*" * i)
