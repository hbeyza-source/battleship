#### battleship
file1 = input("Player 1 ship positions file: ")
file2 = input("Player 2 ship positions file: ")

# 2D list
board1 = [list(line.strip()) for line in open(file1)]
board2 = [list(line.strip()) for line in open(file2)]

# 3. Read all moves 
moves = [line.strip() for line in open("moves.txt")]

# 4.order
for i in range(len(moves)):
    letter, number = moves[i].split(",")
    
    row = ord(letter) - ord("A")
    col = int(number) - 1

    
    if i % 2 == 0:
        if board2[row][col] == "#":
            board2[row][col] = "X"
            print("Player 1 HIT!")
        else:
            print("Player 1 MISS.")
            
        if not any("#" in r for r in board2):
            print("Player 1 Wins!")
            break

    else:
        if board1[row][col] == "#":
            board1[row][col] = "X"
            print("Player 2 HIT!")
        else:
            print("Player 2 MISS.")
            
        if not any("#" in r for r in board1):
            print("Player 2 Wins!")
            break