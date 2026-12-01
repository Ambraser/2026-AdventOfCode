# Day one of Advent of code

import os 

f = open("data/1.txt", 'r')
count = {}

for line in f : 
    val = int(line.strip())
    if val in count.keys() : 
        count[val] += 1
    else : 
        count[val] = 1

sorted = dict(sorted(count.items(), key = lambda item: item[1]))
print(sorted)



