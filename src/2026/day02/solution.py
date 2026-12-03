ORDER = ["r", "o", "y", "g", "b", "v"]
OPTIMAL_ORDER = ["r", "v", "b", "g", "y", "o"]

def task1(data):
    count = 0
    order_index = 1
    for letter in data:
        while letter != ORDER[order_index]:
            count += 1
            order_index = (order_index + 1) % len(ORDER)
        count += 1
        order_index = (order_index + 1) % len(ORDER)
    return count    


def task2(data):
    new_order = ""
    count_letters = {} 
    for letter in data:
        if letter in count_letters:
            count_letters[letter] += 1
        else:
            count_letters[letter] = 1

    for letter in OPTIMAL_ORDER:
        if letter in count_letters:
            new_order += letter * count_letters[letter]
    return new_order


def main():
    with open("input.txt", "r") as infile:
        data = infile.read().strip()

    solution1 = task1(data)
    print("Solution task 1:", solution1)


    new_order = task2(data)
    solution2 = task1(new_order)
    print("Solution task 2:", solution2)
    
    
    # print(task1("roygbv"))
    # print(task1("vbgyor"))
    # print(task1("vvvvvv"))














if __name__ == "__main__":
    main()