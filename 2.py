#Day 2 
from collections import Counter

f = open("data/2.txt", 'r')
gps = f.readlines()[0]

mapped = {
    "r" : 0,
    "o" : 1,
    "y" : 2,
    "g" : 3,
    "b" : 4,
    "v" : 5
}

starting_point = "r"
next_point = ''
distance = 0

def distance_to_add(c: int) -> int : 
    distance_to_add = 0 
    if c > 0 :
        distance_to_add += c
    if c == 0 : 
        distance_to_add += 6
    if c < 0 : 
        distance_to_add += 6+c
    return(distance_to_add)

for dest in gps : 
    next_point = dest
    c = mapped[next_point] - mapped[starting_point]
    distance += distance_to_add(c)
    starting_point = next_point

print(distance)

#Part two : rearrange
done = []
left = []

#Count elements
#gps = "vrvbvg"
left = Counter(list(gps))#, return_counts = True)
print(left)

starting_point = "r"
dest = ""


distance = 0 
while left != {} : 
    if left[starting_point] > 0 : 
        distance += 6 
        left[starting_point] -= 1
    else : 
        del left[starting_point]
        val_min = -99
        for e in left.keys() : 
            val = mapped[e] - mapped[starting_point]
            if val > val_min : 
                val_min = val 
                dest = e
        if(left[dest] > 0) : 
            distance += distance_to_add(val_min)
        starting_point = dest
        if(left[starting_point] > 0) : 
            left[starting_point] -= 1
print(distance)

