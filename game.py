import math

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board):
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != " ":
            return row[0]
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != " ":
            return board[0][col]
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":
        return board[0][2]
    if all(cell != " " for row in board for cell in row):
        return "Draw"
    return None

def minimax(board, depth, is_maximizing):
    res = check_winner(board)
    if res == "O": return 10 - depth
    if res == "X": return depth - 10
    if res == "Draw": return 0

    if is_maximizing:
        best_score = -math.inf
        for r in range(3):
            for c in range(3):
                if board[r][c] == " ":
                    board[r][c] = "O"
                    score = minimax(board, depth + 1, False)
                    board[r][c] = " "
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for r in range(3):
            for c in range(3):
                if board[r][c] == " ":
                    board[r][c] = "X"
                    score = minimax(board, depth + 1, True)
                    board[r][c] = " "
                    best_score = min(score, best_score)
        return best_score

def best_move(board):
    best_score = -math.inf
    move = None
    for r in range(3):
        for c in range(3):
            if board[r][c] == " ":
                board[r][c] = "O"
                score = minimax(board, 0, False)
                board[r][c] = " "
                if score > best_score:
                    best_score = score
                    move = (r, c)
    return move

def main():
    board = [[" " for _ in range(3)] for _ in range(3)]
    print("AI: O | You: X")
    
    while True:
        print_board(board)
        res = check_winner(board)
        if res:
            print(f"Game Over: {res}")
            break
        
        try:
            user_input = input("Your move (row col, e.g., 0 1): ").split()
            if len(user_input) != 2:
                print("Enter TWO numbers separated by a space.")
                continue
            r, c = map(int, user_input)
            
            if 0 <= r <= 2 and 0 <= c <= 2 and board[r][c] == " ":
                board[r][c] = "X"
                if check_winner(board): continue
                
                m = best_move(board)
                if m: board[m[0]][m[1]] = "O"
            else:
                print("Invalid position!")
        except ValueError:
            print("Error: Please enter numbers only.")

if __name__ == "__main__":
    main()