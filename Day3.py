def Part1(filename):
    matrix = []
    with open(filename, 'r') as file:
        for line in file:
            matrix.append(line.strip())
        ans = 0
        #Pretty sure this is a brute force approach
        for r in range(len(matrix)) :
            for c in range(len(matrix[r])):
                print(f"Current: {r}, {c}")
                if matrix[r][c] == '#':
                    for k in range(len(matrix) - c):
                        if matrix [r][c+k] == '#' and (r,c+k) != (r,c) and (((r+k) < len(matrix)) and ((c+k) < len(matrix))) and (
                            (matrix[r][c]) == (matrix[r+k][c+k]) == (matrix[r+k][c]) == (matrix[r][c+k]))     :
                            ans +=1

        print(ans)
def Part2(filename):
    matrix = []
    with open(filename, 'r') as file:
        for line in file:
            matrix.append(line.strip())
        trees = []
        ans=0
        for r in range(len(matrix)) :
            for c in range(len(matrix[r])):
                if matrix[r][c] == '#':
                  trees.append((r,c))
        #trying to find the midpoint of a square between points thanks https://en.wikipedia.org/wiki/Square
        for i in range(len(trees)):
            for j in range(i + 1, len(trees)):
                Mx = (trees[i][0] + trees[j][0]) / 2
                My =  (trees[i][1] + trees[j][1]) / 2
                dx = (trees[i][0] - trees[j][0]) / 2
                dy =  (trees[i][1] - trees[j][1]) / 2
                B = (Mx-dy,My+dx)
                D = (Mx+dy,My-dx)
                # print(B)
                # print(D)
                if (B in trees) and (D in trees) and (trees[i] != trees[j]):
                    ans += 1
        #every square has two midpoints so this will be double. Divide by 2 to get answer
        print(ans // 2 )
def main():
    #Part1("data/data3.txt")
    Part2("data/data3.txt")

if __name__ == "__main__":
    main()
