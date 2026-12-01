#Takes the incoming data and puts into a dictionary. If there is a hit we increment that location this way we get a count for each unique number
# Then we use the sorted function and a lambda function to sort by the number of times that key was seen.
# This works for both parts because you can change the reverse flag
def Part1(filename: str):
    inputs = dict()
    with open(filename, "r") as file:
        for line in file:
            value: int = int(line.strip())
            if value in inputs:
                inputs[value] = inputs[value] + 1
            else:
                inputs[value] = 1
        sort = dict(sorted(inputs.items(), key=lambda item: item[1], reverse=True))
        ans = 1
        for i, val in enumerate(sort):
            if not (i > 2):
                ans *= val

        print(ans)


def Part2(filename: str):
    inputs = dict()
    with open(filename, "r") as file:
        for line in file:
            value: int = int(line.strip())
            if value in inputs:
                inputs[value] = inputs[value] + 1
            else:
                inputs[value] = 1
        sort = dict(sorted(inputs.items(), key=lambda item: item[1]))
        ans = 1
        for i, val in enumerate(sort):
            if not (i > 2):
                ans *= val

        print(ans)


def main():
    Part1("real.txt")
    Part2("real.txt")


if __name__ == "__main__":
    main()
