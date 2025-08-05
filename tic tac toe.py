
board = [' ' for _ in range(9)]  

def print_board():
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("--+---+--")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("--+---+--")
    print(f"{board[6]} | {board[7]} | {board[8]}")
    print("\n")

def check_winner(player):
    win_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  
        [0, 4, 8], [2, 4, 6]             
    ]
    for combo in win_combinations:
        if all(board[i] == player for i in combo):
            return True
    return False

def is_valid_move(move):
    return 0 <= move <= 8 and board[move] == ' '

def player_move(player):
    while True:
        try:
            move = int(input(f"Player {player}, enter a move (0-8): "))
            if is_valid_move(move):
                board[move] = player
                break
            else:
                print("Invalid move. Try again.")
        except ValueError:
            print("Invalid input. Enter a number between 0 and 8.")

def check_tie():
    return ' ' not in board
    
def main():
    print_board()
    current_player = 'X'
    
    while True:
        player_move(current_player)
        print_board()

        if check_winner(current_player):
            print(f"Player {current_player} wins!")
            break
        elif check_tie():
            print("It's a tie!")
            break
            
        current_player = 'O' if current_player == 'X' else 'X'

if __name__ == "__main__":
    main()