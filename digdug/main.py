from os import name, system
from shutil import which
import random

# functions and such
def clear():
    if name == 'nt':
        system('cls')
    else:
        if which('clear'):
            system('clear')
        else:
            print("\033[2J\033[H", end="")
    print("\n")

def get_tile(map, col, row, replace=False, new_value=False):
    if replace and new_value != False:
        map[row][col] = new_value
    return map[row][col]

def print_map(map_data, replacements=None):
    if replacements is None:
        replacements = {}
    
    for row_idx, row in enumerate(map_data):
        for col_idx, char in enumerate(row):
            # Check if we should replace this position
            if (row_idx, col_idx) in replacements:
                print(replacements[(row_idx, col_idx)], end=' ')
            else:
                print(char, end=' ')
        print()
import random

def print_map(map_data, replacements=None):
    """
    Prints every character in the map array with a space between each character.
    Each row is printed on a separate line.
    
    Args:
        map_data: The 2D map array
        replacements: Dictionary with (row, col) tuples as keys and characters as values
                     Example: {(5, 4): Enemy, (10, 3): Player, (12, 6): Enemy}
    """
    if replacements is None:
        replacements = {}
    
    for row_idx, row in enumerate(map_data):
        for col_idx, char in enumerate(row):
            # Check if we should replace this position
            if (row_idx, col_idx) in replacements:
                print(replacements[(row_idx, col_idx)], end=' ')
            else:
                print(char, end=' ')
        print()


def move(entities, map_data, get_tile, A):
    if len(entities) <= 1:
        return entities
    
    # Convert to list to preserve order
    entity_list = list(entities.items())
    
    # Keep first entity (player) in place
    new_entities = {entity_list[0][0]: entity_list[0][1]}
    
    # Possible movements: up, down, left, right
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    # Move all other entities
    for pos, char in entity_list[1:]:
        row, col = pos
        
        # Pick a random direction
        d_row, d_col = random.choice(directions)
        new_row = row + d_row
        new_col = col + d_col
        
        # Check if new position is within bounds
        if 0 <= new_row < len(map_data) and 0 <= new_col < len(map_data[0]):
            tile = get_tile(map_data, new_col, new_row)
            # Only move if tile is 'A' (dug out)
            if tile == A:
                new_entities[(new_row, new_col)] = char
            else:
                # If tile is not 'A', keep original position
                new_entities[pos] = char
        else:
            # If out of bounds, keep original position
            new_entities[pos] = char
    
    return new_entities

#variables
A="\033[38;5;136m☐\033[0m" #whats dug out
x="\033[2;33m☐\033[0m" #undug dirt
Enemy="\033[0;32mE\033[0m" #enemy
player = "\033[1;34mP\033[0m"
map = [
#    0  1  2  3  4  5  6  7  8  9
    [x, x, x, x, A, x, x, x, x, x], # 0
    [x, x, x, x, A, x, x, x, x, x], # 1
    [x, x, x, x, A, x, x, x, x, x], # 2
    [x, x, x, x, A, x, x, x, x, x], # 3
    [x, x, x, x, A, x, x, x, x, x], # 4
    [x, x, x, x, A, x, x, x, x, x], # 5
    [x, x, x, x, A, x, x, x, x, x], # 6
    [x, x, x, x, A, x, x, A, x, x], # 7
    [x, x, x, x, A, x, x, A, x, x], # 8
    [x, x, x, x, A, x, x, A, x, x], # 9
    [x, x, x, x, x, x, x, x, x, x], # 10
    [x, x, x, x, x, x, x, x, x, x], # 11
    [x, x, x, x, x, x, x, x, x, x], # 12
    [x, A, A, A, x, x, A, A, A, A], # 13
    [x, x, x, x, x, x, x, x, x, x], # 14
    [x, x, x, x, x, x, x, x, x, x], # 15
    [x, x, x, x, x, x, x, x, x, x], # 16
    [x, x, x, x, x, x, x, x, x, x]  # 17
]


# actual game stuff
while True:
    clear()
    print_map(map)
    


#examples for later use 
#entities = {
#    (5, 4): Player,      # player at row 5, col 4
#    (10, 3): Enemy,      # enemy at row 10, col 3
#    (12, 6): Enemy,      # enemy at row 12, col 6
#    (8, 5): Enemy,       # another enemy
#}
#print_map(map_data, replacements=entities)