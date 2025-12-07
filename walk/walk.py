from main import *
if True: # moved over from being in main.py with __main__
    x = "_"
    y = "x"
    z = "P"
    test = False

    game_map = [
        [x, x, x, x, x, x, x, x, x, x],
        [x, x, y, y, y, x, x, x, x, x],
        [x, x, y, y, y, x, x, x, x, x],
        [x, x, y, y, y, x, x, x, x, x],
        [x, x, x, x, x, x, x, x, x, x]
    ]

    sprites = {"player": "P", "grass": "_", "water": "x"}

    while True:
        print("welcome")
        print("type play to play, type help to see keys and such, and thats it")
        command = input(">")
        if command == "help":
            clear(test)
            print("WASD to move whenever you hit an input, type quit to quit")
        elif command == "test":
            test = True
        elif command == "play":
            run_game(game_map, sprites, 4, 2, None, test)