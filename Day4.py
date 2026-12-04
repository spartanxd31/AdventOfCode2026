from collections import Counter
def Part1(filename):
    ans = 0
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip('\n')
            collect = dict(Counter(line))

           #I think the hardest thing for me is to quanitfy when the puzzle is solved
           # The total number of required instructions is the goal
           # I could go thorugh all possible combinations
           # I don't know how to get from I have the known colors to use for the pattern and then figuring out the pattern based on the missing colors.

#             #Could do this and try to find a smart way
#             if '?' not in collect:
#                 ans += len(collect)
#             #only illegal colors
#             elif (len(collect) == 1) and ('?' in collect):
#                 ans =+ 1
#             #Contains illegal color
#             #This is the main case. Problem is that it looks like we will need to find some sub strings to reproduce some pattern
#             else:
#                 sub_strings = [c for c in line.split('?') if c]
#                 char = list(line)
#                 while('?' in char):
#                     char.remove('?')
#                 print(f"char {char}")
#
#
#
#
#                 #now that we have the sub strings. the easiest way to make a pattern is to find how many spaces are before
#                 print(f"collect: {collect}  ,line {line}, Substring:")
#                 #should I do these as substrings or chars? Might be easier to do theses as chars
#                 print(sub_strings)
#


def Part2(filename):
    with open(filename, 'r') as file:
        for line in file:
            print(line)
def main():
    Part1("data/example4.txt")
    # Part2("data/data3.txt")

if __name__ == "__main__":
    main()
