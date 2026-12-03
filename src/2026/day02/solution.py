ORDER = ["r", "o", "y", "g", "b", "v"]




def main():
    count = 0
    order_index = 0
    with open("input.txt", "r") as infile:
        data = infile.read().strip()

    print(data)
    print(ORDER)    


    for letter in data:
        while letter != ORDER[order_index]:
            count += 1
            order_index = (order_index + 1) % len(ORDER)
        count += 1
        order_index = (order_index + 1) % len(ORDER)
        print(count)
    solution = count - 1
    print(solution)













if __name__ == "__main__":
    main()