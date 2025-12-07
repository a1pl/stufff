from os import system, name
from shutil import which

def clear(test):
    if test:
        return
    if name == 'nt':
        system('cls')
    else:
        if which('clear'):
            system('clear')
        else:
            print("\033[2J\033[H", end="")
    print("\n")

def check(posx, posy, width, height):
    return 1 <= posx < width - 1 and 1 <= posy < height - 1

def map(map_data, pos_x, pos_y, player, enemies, test):
    if test:
        print(f"x={pos_x}, y={pos_y}")
    x = pos_x
    y = pos_y
    view = []
    for dy in range(-1, 2):
        row = []
        for dx in range(-1, 2):
            check_x, check_y = x + dx, y + dy
            if dy == 0 and dx == 0:
                row.append(player)
            else:
                is_enemy = False
                for enemy in enemies:
                    if enemy["x"] == check_x and enemy["y"] == check_y:
                        row.append(enemy["sprite"])
                        is_enemy = True
                        break
                if not is_enemy:
                    row.append(map_data[check_y][check_x])
        view.append(" ".join(row))
    
    print("\n", view[0], "\n", view[1], "\n", view[2], "\n")

def run_game(map_data, sprites, start_x, start_y, enemies=None, test=False):
    if enemies is None:
        enemies = []
    
    positionx, positiony = start_x, start_y
    z = sprites.get("player", "P")
    height = len(map_data)
    width = len(map_data[0]) if height > 0 else 0
    
    clear(test)
    print("you are P, move around the map using WASD")
    
    while True:
        clear(test)
        print("\n")
        map(map_data, positionx, positiony, z, enemies, test)
        move = input(">")
        
        if move == "quit":
            break
        elif move == "w" and check(positionx, positiony - 1, width, height):
            positiony -= 1
        elif move == "a" and check(positionx - 1, positiony, width, height):
            positionx -= 1
        elif move == "s" and check(positionx, positiony + 1, width, height):
            positiony += 1
        elif move == "d" and check(positionx + 1, positiony, width, height):
            positionx += 1
