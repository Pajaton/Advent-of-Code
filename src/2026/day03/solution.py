

def task1(data):
    count = 0
    for y, row in enumerate(data):
        for x, column in enumerate(row):
            if column == "#":
                for x2 in range(x+1, len(row)):
                    if row[x2] == "#":
                        length = x2 - x
                        y2 = y + length
                        if y2 < len(data):
                            if (data[y2][x] == "#" and data[y2][x2] == "#"):
                                count += 1
    return count









def main():
    data = []
    with open("input.txt", "r") as infile:
        for line in infile:
            data.append(line.strip())
            
    solution1 = task1(data)
    print(solution1)








if __name__ == "__main__":
    main()