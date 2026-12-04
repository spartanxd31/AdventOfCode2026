from ast import pattern
from collections import Counter
def Part1(filename):
    ans = 0
    with open(filename, 'r') as file:
        for line in file:
            done = 0
            line = line.strip('\n')
            collect = dict(Counter(line))
            if '?' in collect:
                collect.pop('?')
            pattern_len = len(collect)
            if not collect:
                done = 1
            while(not done):
                list =[[] for _ in range(pattern_len)]
                for a in range(pattern_len):
                    for index in range(a,len(line), pattern_len):
                        if index < len(line) and line[index] != '?':
                            list[a].append(line[index])

             # Check if ANY bucket has more than 1 unique character
                if any(len(Counter(item)) > 1 for item in list):
                    pattern_len += 1
                else:
                    done = pattern_len
                    break
            ans += done

        print(ans)


def Part2(filename):
        ans = 0
        with open(filename, 'r') as file:
            barcode = ""
            done = 0
            for line in file:
                line = line.strip('\n')
                barcode += line
            collect = dict(Counter(barcode))
            if '?' in collect:
                collect.pop('?')
            pattern_len = len(collect)
            if not collect:
                done = 1
            while(not done):
                list =[[] for _ in range(pattern_len)]
                for a in range(pattern_len):
                    for index in range(a,len(barcode), pattern_len):
                        if index < len(barcode) and barcode[index] != '?':
                            list[a].append(barcode[index])

                # Check if ANY bucket has more than 1 unique character
                if any(len(Counter(item)) > 1 for item in list):
                    pattern_len += 1
                else:
                    done = pattern_len
                    break
            ans += done

        print(ans)



def main():
    Part1("data/data4.txt")
    Part2("data/data4.txt")

if __name__ == "__main__":
    main()
