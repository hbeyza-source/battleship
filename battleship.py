file1 = input("Player 1 ship positions file: ")
file2 = input("Player 2 ship positions file: ")


board1 = [list(line.strip()) for line in open(file1) if line.strip()]
board2 = [list(line.strip()) for line in open(file2) if line.strip()]


shots1 = [["-" for _ in range(10)] for _ in range(10)]
shots2 = [["-" for _ in range(10)] for _ in range(10)]


moves = [line.strip() for line in open("moves.txt") if line.strip()]

# game loop
for i in range(len(moves)):
  letter, number = moves[i].split(",")
  row = ord(letter.upper()) - ord("A")
  col = int(number) - 1

  if i % 2 == 0:
    
    if board2[row][col] in ("#", "*"):
      board2[row][col] = "*"
      shots1[row][col] = "*"
      print(f"Player 1 - {moves[i]} - hit")
    else:
      shots1[row][col] = "o"
      print(f"Player 1 - {moves[i]} - miss")

    if not any("#" in r for r in board2):
      print("Player 1 Wins!")
      break
  else:
    
    if board1[row][col] in ("#", "*"):
      board1[row][col] = "*"
      shots2[row][col] = "*"
      print(f"Player 2 - {moves[i]} - hit")
    else:
      shots2[row][col] = "o"
      print(f"Player 2 - {moves[i]} - miss")

    if not any("#" in r for r in board1):
      print("Player 2 Wins!")
      break

# scor
print("\nPlayer 1 shots:")
for r in shots1:
  print("".join(r))

print("\nPlayer 2 shots:")
for r in shots2:
  print("".join(r))