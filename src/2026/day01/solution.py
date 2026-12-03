def main():
    numbers = {}
    highest_numbers = []
    lowest_numbers = []
    solution1 = 1
    solution2 = 1

    with open("input.txt", "r") as infile:
        data = [int(row) for row in infile]
    
    for row in data:
        if row in numbers:
            numbers[row] += 1
        else:
            numbers[row] = 1

    for _ in range(3):
        highest = max(numbers, key=numbers.get)
        highest_numbers.append(highest)
        numbers.pop(highest)
        solution1 *= highest
        lowest = min(numbers, key=numbers.get)
        lowest_numbers.append(highest)
        numbers.pop(lowest)
        solution2 *= lowest

    
    print(highest_numbers)
    print(solution1)
    print(lowest_numbers)
    print(solution2)



if __name__ == "__main__":
    main()