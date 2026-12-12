# AI-Based Tic-Tac-Toe using Minimax Algorithm

## Project Overview

This project is an interactive AI-Based Tic-Tac-Toe game developed using Python and Streamlit.

The game allows a human player to play against an AI opponent. The AI uses the **Minimax algorithm** to analyze possible future moves and select the best possible move.

The main objective of this project is to understand how AI decision-making works using recursion and the Minimax algorithm.

## Features

- Interactive 3×3 Tic-Tac-Toe game board.
- Human player uses **X**.
- AI opponent uses **O**.
- AI makes decisions using the Minimax algorithm.
- Automatic AI moves after the human player's turn.
- Win and draw detection.
- Restart Game functionality.
- Interactive web interface using Streamlit.

## Technologies Used

- Python
- Streamlit
- Minimax Algorithm
- Recursion

## How It Works

1. The game starts with an empty 3×3 board.
2. The human player selects an empty cell and places X.
3. The game checks whether the human player has won or whether the game is a draw.
4. If the game continues, the AI calculates its best move using the Minimax algorithm.
5. The AI places O in the selected cell.
6. The game checks the winning and draw conditions again.
7. The process continues until either the human wins, the AI wins, or the game ends in a draw.

## Understanding the Minimax Algorithm

Minimax is a decision-making algorithm commonly used in two-player games.

It evaluates possible future game states and selects the best move based on the opponent's possible responses.

In this project:

- **MAX Player (AI – O):** Tries to maximize the score.
- **MIN Player (Human – X):** Is assumed to minimize the AI's score.

### Score Assignment

| Game Outcome | Score |
|---|---:|
| AI wins | +10 |
| Human wins | -10 |
| Draw | 0 |

The AI explores possible moves using recursion and selects the move with the highest achievable score, assuming the opponent also plays optimally.

## Learning Outcomes

Through this project, I learned:

- Fundamentals of AI decision-making.
- Implementation of the Minimax algorithm.
- Recursion and base conditions.
- Game-tree exploration.
- Evaluating possible game outcomes.
- Building interactive applications using Streamlit.

## Conclusion

This project demonstrates how the Minimax algorithm can be used to build an AI opponent for a simple two-player game.

It helped me gain practical experience in Python programming, recursion, algorithm implementation, and interactive application development.

## 👩‍💻 Author

**Hemansi**  
Data Analytics & AI/ML Learner  
GitHub: https://github.com/hemansi-data-ai  
