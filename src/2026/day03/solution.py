

def task1(data):
    count = 0
    for y1, row in enumerate(data):
        for x1, column in enumerate(row):
            if column == "#":
                for x2 in range(x1+1, len(row)):
                    if row[x2] == "#":
                        length = x2 - x1
                        y2 = y1 + length
                        if y2 < len(data):
                            if (data[y2][x1] == "#" and data[y2][x2] == "#"):
                                count += 1
    return count


def task2(data):
    count = 0
    for y1, row in enumerate(data):
        for x1, column in enumerate(row):
            if column == "#":
                for y2 in range(y1, len(data)):
                    for x2 in range(x1+1, len(row)):
                        if data[y2][x2] == "#":
                            length = x2 - x1
                            height = y2 - y1
                            x3 = x1 - height
                            y3 = y1 + length
                            x4 = x2 - height
                            y4 = y2 + length
                            if x3 >= 0 and x4 >= 0 and y3 < len(data) and y4 < len(data):
                                if data[y3][x3] == "#" and data[y4][x4] == "#":
                                    count += 1
    return count
                            





def main():
    data = []
    with open("input.txt", "r") as infile:
        for line in infile:
            data.append(line.strip())
            
    solution1 = task1(data)
    print(solution1)
    solution2 = task2(data)
    print(solution2)






if __name__ == "__main__":
    main()