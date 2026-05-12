def main():
    keys = []
    values = []
    swap=0
    while True:
        try:
            line = input().split()
            if not line:
                continue

            key = line[0]
            value = int(line[1])

            # Termination condition: stop immediately, do NOT store
            if key == "end" or value == 0:
                break

            # Store key and value
            keys.append(key)
            values.append(value)

        except (EOFError, ValueError, IndexError):
            break

    # Sort using simple loop (Bubble Sort)
    n = len(values)
    for i in range(n):
        for j in range(0, n - i - 1):
            if values[j] > values[j + 1]:
                # Swap values
                #values[j], values[j + 1] = values[j + 1], values[j]
                swap=values[j]
                values[j]=values[j + 1]
                values[j + 1]=swap
                # Swap corresponding keys
                #keys[j], keys[j + 1] = keys[j + 1], keys[j]
            if values[j] > values[j + 1]:
                swap=keys[j]
                values[j]=keys[j + 1]
                values[j + 1]=swap

    # Print sorted keys
    for key in keys:
        print(key)


main()