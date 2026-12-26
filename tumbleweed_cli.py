"""Interactive CLI version of Tumbleweed to play against the heuristic bot.""" 

import sys

def create_board():
    board = []
    temp = []
    for i in range(11):
        temp = []
        for k in range(11):
            if k == 5 and i == 5:
                temp.append("N2")
            else:
                temp.append("..")
        board.append(temp)
    return board
           
def show_board(board):
    for i in range(len(board)):
        r = abs(5-i)
        print(" "*(r * 3 // 2),end="")
        for k in range(len(board[i])):
            if -5 <= i - k <= 5:
                print(board[i][k], end=" ")
        print()

def parse_coord(coord):
    LETTER_TO_ROW = {"A": 0,"B": 1,"C": 2,"D": 3,"E": 4,"F": 5,"G": 6,"H": 7,"I": 8,"J": 9,"K": 10}
    row = LETTER_TO_ROW[coord[0]]
    column = int(coord[1:]) -1
    return [row,column]

def format_coord(coord):
    ROW_TO_LETTER = "ABCDEFGHIJK"
    letter = ROW_TO_LETTER[coord[0]]
    col = coord[1]
    col += 1
    return f"{letter}{col}"

def is_valid_coord(coord):
    if len(coord) < 2 or len(coord) > 3:
        print("Invalid coordinate input format")
        return False
    try:
        row, col = parse_coord(coord)
        return 0 <= row < 11 and 0 <= col < 11 and -5 <= row - col <= 5
    except (ValueError, KeyError):
        print("Invalid coordinate input format")
        return False

def place_tower(board, coord, owner, height):
    board[coord[0]][coord[1]] = f"{owner}{height}"

def count_visible(board,coord,owner):
    row = coord[0]
    column = coord[1]
    visible = 0
    directions = [(0, -1), (0, 1), (-1, 0), (1, 0), (-1, -1), (1, 1)]
    for dr,dc in directions:
        r = row + dr
        c = column + dc
        while 0 <= r < 11 and 0 <= c < 11 and -5 <= r - c <= 5:
            cell = board[r][c]
            if cell[0].isalpha():
                if cell[0] == owner:
                    visible += 1
                break
            r += dr
            c += dc 
    return visible

def can_place(board, coord, owner):
    if owner == "R":
        enemy = "W"
    else:
        enemy = "R"
    player_vis = count_visible(board, coord, owner)
    enemy_vis = count_visible(board, coord, enemy)
    cell = board[coord[0]][coord[1]]
    has_towers = any(c.startswith(owner) for row in board for c in row)
    if not has_towers:
        return cell == ".."
    return player_vis >= 1 and player_vis >= enemy_vis and ( cell == ".." or player_vis > int(cell[1:]))

def count_empty(board, coord):
    row = coord[0]
    column = coord[1]
    not_visible = 0
    directions = [(0, -1), (0, 1), (-1, 0), (1, 0), (-1, -1), (1, 1)]
    for dr,dc in directions:
        r = row + dr
        c = column + dc
        while 0 <= r < 11 and 0 <= c < 11 and -5 <= r - c <= 5:
            cell = board[r][c]
            if cell == "..":
                not_visible += 1
            if cell[0].isalpha():
                break
            r += dr
            c += dc 
    return not_visible

def count_captured_empty(board, coord, owner):
    if owner == "R":
        enemy = "W"
    else:
        enemy = "R"
    row = coord[0]
    column = coord[1]
    captured = 0
    directions = [(0, -1), (0, 1), (-1, 0), (1, 0), (-1, -1), (1, 1)]
    for dr, dc in directions:
        r = row + dr
        c = column + dc
        while 0 <= r < 11 and 0 <= c < 11 and -5 <= r - c <= 5:
            cell = board[r][c]
            if cell[0].isalpha():
                break
            if cell == "..":
                owner_vis = count_visible(board, [r, c], owner)
                enemy_vis = count_visible(board, [r, c], enemy)
                if owner_vis == enemy_vis:
                    captured += 1
            r += dr
            c += dc
    return captured

def choose_best_move(board, owner):
    if owner == "R":
        enemy = "W"
    else:
        enemy = "R"
    best_score = -10**9
    move = None
    for i in range(11):
        for k in range(11):
            if -5 <= i - k <= 5 and can_place(board, [i, k], owner):
                vp = count_visible(board, [i, k], owner)
                ve = count_visible(board, [i, k], enemy)
                cell = board[i][k]
                if cell[0] == enemy:
                    dm = int(cell[1:]) * 2 + 1
                elif cell == "N2":
                    dm = 3
                else:
                    dm = 1
                dt = count_captured_empty(board, [i, k], owner)
                if vp <= ve:
                    vuln = 1
                else:
                    vuln = 0
                score = 3.0 * dm + 1.5 * dt + 2.0 * (vp - ve) - 4.0 * vuln
                if score > best_score:
                    best_score = score
                    move = [i, k]
    return move

board = create_board()
rounds = 2

print("-"*10 + "Tumbleweed" + "-"*10)
print("Board:")
show_board(board)
while True:
    print("-"*10 + "START ROUND" + "-"*10)
    player_color = input("Choose your color (R or W): ").strip().upper()

    if player_color == "R":
        bot_color = "W"
        while True:
            start_coord = input("Choose a start move: ").strip().upper()
            if start_coord == "QUIT":
                sys.exit()
            elif is_valid_coord(start_coord) and start_coord != "F6":
                coord = parse_coord(start_coord)
                place_tower(board,coord,"R",1)
                break
        bot_move = choose_best_move(board, "W")
        place_tower(board, bot_move, "W", 1)
        print(f"Bot's start move: {format_coord(bot_move)}")
        show_board(board)
        break

    elif player_color == "W":
        bot_color = "R"
        bot_move = choose_best_move(board, "R")
        place_tower(board, bot_move, "R", 1)
        print(f"Bot's start move: {format_coord(bot_move)}")
        while True:
            start_coord = input("Choose a start move: ").strip().upper()
            if start_coord == "QUIT":
                sys.exit()
            elif is_valid_coord(start_coord) and start_coord != "F6" and start_coord != format_coord(bot_move):
                coord = parse_coord(start_coord)
                place_tower(board,coord,"W",1)
                break
        show_board(board)
        break

    elif player_color == "QUIT":
        sys.exit()

current_turn = "R"
passes = 0
while True:
    if current_turn == "R":
        print("-"*11 + "ROUND №" + str(int(rounds/2)) + "-"*11)
    if current_turn == player_color:
        while True:
            cmd = input(f"Choose a move: ").strip().upper()
            if cmd == "QUIT":
                sys.exit()
            elif cmd == "PASS":
                passes += 1
                break
            elif is_valid_coord(cmd):
                coord = parse_coord(cmd)
                if can_place(board, coord, player_color):
                    height = count_visible(board,coord,player_color)
                    if height == 0:
                        height = 1
                    place_tower(board,coord,player_color,height)
                    passes = 0
                    break 
                else:
                    print("Impossible move")
    else:
        bot_move = choose_best_move(board, bot_color)
        if bot_move is None:
            print("Bot passes")
            passes += 1
        else:
            height = count_visible(board, bot_move, bot_color)
            if height == 0:
                height = 1
            place_tower(board,bot_move,bot_color,height)
            print(f"Bot's move: {format_coord(bot_move)}")
            passes = 0
    if passes >= 2: 
        red_score = 0
        white_score = 0
        for i in range(11):
            for k in range(11):
                if -5 <= i - k <= 5:
                    if board[i][k][0] == "R":
                        red_score += 1
                    elif board[i][k][0] == "W":
                        white_score += 1
                    elif board[i][k] == "..":
                        r_vis = count_visible(board,[i,k],"R")
                        w_vis = count_visible(board,[i,k],"W")
                        if r_vis > w_vis:
                            red_score += 1
                        elif w_vis > r_vis:
                            white_score += 1
        print("Game over!")
        print(f"Score: R:{red_score} W:{white_score}")
        if white_score > red_score:
            print("White won!")
        elif red_score > white_score:
            print("Red won!") 
        else:
            print("Draw!")
        print("Thank you for playing!")
        break
    if current_turn == "R":
        current_turn = "W"
    else:
        show_board(board)
        current_turn = "R"
    rounds += 1
