import itertools

#this is the infinte set of points
inf_road: str = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

#The flow. You always start a 'r' however you don't include your starting place in your waypoint count. This goes for whenever you start the count.
def Part1(filename):
    with open(filename,"r") as file:
        #This is the program. Where is the set of waypoints?
        instruction = file.readline().strip()
        waypoint = itertools.cycle(inf_road)
        count = 0
        ans = 0
        val = next(waypoint)
        #I don't think you count the starting position
        for command in (instruction):
            #if the place you are starting includes the waypoint move to the next
            while(command!=val or count == 0):
                # print(f"{command}, waypoint: {val}")
                val = next(waypoint)
                print(count)
                count = count + 1
            ans+=count
            print(f"distance traveled: {count}")
            print(f"{command}, waypoint: {val}")
            count = 0
        print(ans)



def Part2(filename):
    print("part1")


def main():
    Part1("data/data2.txt")
    # Part2("data/example2.txt")

if __name__ == "__main__":
    main()
