import itertools
from collections import Counter

#this is the infinte set of points
inf_road: str = "roygbv"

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
    with open(filename,"r") as file:
        #This is the program. Where is the set of waypoints?
        instruction = file.readline().strip()
        #Need to create a system that does can take the inital position, determine commands of the same type their are, find the next longest distance after its depleted and then repeat until there are no commands left.
        collect = dict(Counter(instruction))
        ans = 0
        prime_command = 'r'
        new_instruction = ""
        count = 0
        while(len(instruction) != len(new_instruction)):
            if (prime_command in collect) and (collect[prime_command] > 0):
                new_instruction += prime_command
                collect[prime_command] = collect[prime_command] - 1
                #max distance
                ans += 6 - count
                count = 0
            else:
                #Here i want to get the new prime command based on the distance from the last one. for instance if it was 'v' the next command with the greatest distance is right before it. b (distance 5)
                #go to the index of prime_command and start going backwards
                commands = list(inf_road)
                idx = commands.index(prime_command)
                idx = idx -1
                val = commands[(idx) % len(commands) ]
                count = count + 1
                #While the prime command is not found. Find until it is in the collect
                while(val not in collect):
                    idx = idx-1
                    count = count + 1
                    val = commands[(idx) % len(commands) ]
                prime_command = val
        print(ans)
        print(new_instruction)


def main():
    # Part1("data/data2.txt")
    Part2("data/data2.txt")

if __name__ == "__main__":
    main()
