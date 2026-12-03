# Day 3 



f = open("data/3.txt", 'r')

# Load the file in a 2D table 
map = [[c for c in line.strip()] for line in f.readlines()]

MAP_SIZE = len(map) # I have checked its a square
#map = [[(1 if c=='#' else 0) for c in line.strip()] for line in f.readlines()]

#We precompute the coordinates of the tree to do the checks
trees = {(r, c) for r, row in enumerate(map) for c, ch in enumerate(row) if ch == '#'}

#print(map)
def check_square(map, index_row, index_column): 
    """Count how many squares has this tree for top left angle (part 1) 

    Args:
        map (2D table): map
        index_row (Int): Row of the element
        index_column (Int): Column of the element
    """
    nb_squares = 0 
    j=1
    for i in range(index_row+1, MAP_SIZE) : 
        if index_column + j >= MAP_SIZE : 
            return nb_squares
        if(map[index_row][index_column + j] == '#' and 
           map[i][index_column] == '#' and 
           map[i][index_column + j] == '#' ) :
            #print("oe")
            nb_squares +=1
        j+=1
    return nb_squares



def check_square_sideways(map, index_row, index_column): 
    """Count how many squares has this tree for top (left) angle (part 2) 

    Args:
        map (2D table): map
        index_row (Int): Row of the element
        index_column (Int): Column of the element
    """
    nb_squares = 0 
    i=1
    while index_row + i < MAP_SIZE :
    #for i in range(index_row+1, MAP_SIZE) : 
        for j in range(0, i) : 
            #print(i, j)
            y = i - j
            x = j 
            if( (index_row + x, index_column + y) in trees and 
                (index_row + y, index_column - x) in trees and 
                (index_row + x + y, index_column + y - x) in trees) :   
                    #print(([index_row + x], [index_column + y]), ([index_row + y], [index_column - x]), ([index_row + x + y], [index_column + y - x]))
                    nb_squares +=1
        i+=1
    return nb_squares


total_squares = 0 
for index_row, row in enumerate(map) : 
    for index_case, case in enumerate(row) : 
        if case =='#' : 
            #print("yup")
            #total_squares += check_square(map, index_row, index_case)
            total_squares += check_square_sideways(map, index_row, index_case)

print(total_squares)