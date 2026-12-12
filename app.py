import streamlit as st

from tic_tac_toe import  check_winner, check_draw, find_best_move

st.set_page_config(page_title = "Tic-Tac-Toe")
st.title("AI Tic-Tac-Toe")
st.write("Play against an AI powered by the Minimax algorithm!")

# Custom CSS styling
st.markdown("""
    <style>
    .stButton > button:disabled {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        opacity: 1 !important;
        font-size: 26px !important;
        font-weight: bold !important;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize game board
if "board" not in st.session_state:
    st.session_state.board = [" "] * 9

# Restart function
def restart_game():
    st.session_state.board = [" "] * 9

# Handle user and AI moves
def play_user_move(index):

    board = st.session_state.board

    # Place human move
    if board[index] == " ":
        board[index] = "X"

        # Check whether human has won or game is draw
        if check_winner(board) is None and not check_draw(board):

            # Calculate AI's best move
            ai_move = find_best_move(board)

            # Place AI move
            if ai_move is not None:
                board[ai_move] = "O"


# Check game status
board = st.session_state.board
winner = check_winner(board)
draw = check_draw(board)
game_over = winner is not None or draw


# Display game board
for row in range(3):
    cols = st.columns(3)

    for col in range(3):
        index = row * 3 + col

        with cols[col]:
            cell_value = board[index]

            st.button(
                cell_value if cell_value != " " else "\u00A0",
                key=f"cell_{index}",
                use_container_width=True,
                disabled=cell_value != " " or game_over,
                on_click=play_user_move,
                args=(index,)
            )


# Display game result
if winner == "X":
    st.success("Congratulations! You won!")

elif winner == "O":
    st.error("AI wins! Better luck next time.")

elif draw:
    st.info("It's a draw!")

else:
    st.info("Your turn! You are X.")

st.button(
    "Restart Game",
    on_click=restart_game
)
