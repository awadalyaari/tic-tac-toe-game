import random 

def print_board(board):
    # print the current state of the board.
    print("\n")
    for i in range(3):
        print(f"{board[i*3]} | {board[i*3]} | {board[i*3+2]}")
        if i<2:
            print("------------")
        print("")

def chech_winner(board):
    # Check if there's a winner and return the winner's symbol, or None if no winner
    # Winning combinations
    winning_combinations= [
        [0,1,2],[3,4,5],[6,7,8], # Rows
        [0,3,6],[1,4,7],[2,5,8], # Columns
        [0,4,8],[2,4,6]          # Diagonals
    ]

    for combo in winning_combinations:
        if board[combo[0]] == board[combo[1]]==board[combo[2]] is not " ":
            return board[combo[0]]
    return None

def is_board_full(board):
    # Check if the board is full.
    return " " not in board

def get_empty_positions(board):
    # Return a list of indices of empty positions on the board.
    return [ i for i, spot in enumerate(board) if spot == " "]

def minimax(board, depth, is_maximizing, alpha=-float('inf'),beta=float('inf')):
    # Minimax algorithm with alpha-beta pruning for AI decision makin.
    winner = chech_winner(board)

    # Base cases
    if winner =="O": # AI wins
        return 1
    elif winner == "X": # Player wins
        return -1
    elif is_board_full(board): # Tie
        return 0
    
    if is_maximizing:
        max_eval= -float('inf')
        for move in get_empty_positions(board):
            board[move] = "O" # AI's move
            eval= minimax(board,depth +1,False,alpha,beta)
            board[move]= " " # Undo move
            max_eval = max(max_eval,eval)
            alpha = max(alpha,eval)
            if beta <= alpha:
                break
        return max_eval
    else:
        min_eval = float('inf')
        for move in get_empty_positions(board):
            board[move] = "X" # Player's move
            eval = minimax(board,depth+1,True,alpha,beta)
            board[move]=" "#Undo move
            min_eval =min(min_eval,eval)
            beta= min(beta,eval)
            if beta<= alpha:
                break
        return min_eval
    
def ai_move(board):
    # Determin the best move for the AI using minimax.
    best_score = -float('inf')
    best_move = None

    # Check if AI can win in one move
    for move in get_empty_positions(board):
        board[move]="O"
        if chech_winner(board)=="O":
            board[move]=" "
            return move
        board[move]= " "

    
    # Use minimax for other cases
    for move in get_empty_positions(board):
        board[move]="O"
        score = minimax(board,0,False)
        board[move]=" "

        if score > best_score:
            best_score= score
            best_move = move

    return best_move

def player_move(board):
    # Get and validate the player's move
    while True:
        try:
            move = int(input("Enter your move (1-9): "))-1
            if 0 <= move <=8 and board[move]==" ":
                return move
            else:
                print("Invalid move. Try again.")
        except ValueError:
            print("Please enter a number between q and 9.")


def play_game():
    # Min game loop
    board= [" " for _ in range(9)]
    print("Welcome to Tic Tac Toe!") 
    print("You are 'X' and the AI is 'O'")
    print("Positions are numbered 1-9 from top-left to bottom-right")
    print_board(["1","2","3","4","5","6","7","8","9"])


    # Randomly decide who goes first
    if random.choice([True,False]):
        print("You go first")
        player_turn= True
    else:
        print("AI goes first!")
        player_turn= False
    
    while True:
        print_board(board)

        if player_turn:
            move = player_move(board)
            board[move]= "X"
        else:
            print("AI is thinking...")
            move = ai_move(board)
            board[move]="O"
            print(f"AI placed 'O' at position {move+1}")
        
        # Check for game over conditions
        winner = chech_winner(board)
        if winner:
            print_board(board)
            if winner =="X":
                print("Congratulations! You win!")
            else:
                print("AI wins! Better luck next time.")
            break
        elif is_board_full(board):
            print_board(board)
            print("It's a tie!")
            break

        # Switch turns
        player_turn = not player_turn

if __name__=="__main__":
    play_game()