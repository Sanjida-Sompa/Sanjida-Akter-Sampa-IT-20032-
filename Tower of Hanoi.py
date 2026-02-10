def move(n, source, target, aux):
    # Base case
    if n == 1:
        print(f"Move disk from {source} to {target}")
        return

    # Recursive case
    move(n - 1, source, aux, target)
    print(f"Move disk from {source} to {target}")
    move(n - 1, aux, target, source)


def hanoi(n):
    move(n, "Left Tower", "Right Tower", "Center Tower")


# Equivalent of :- initialization(hanoi(3)).
hanoi(3)
