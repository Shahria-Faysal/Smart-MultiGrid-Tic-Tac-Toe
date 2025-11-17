# 🎮 Multi-Layout Tic Tac Toe

A modern twist on the classic Tic Tac Toe game! Play in multiple grid layouts, either against another player or challenge the computer.  

## About
This project is a **Python console-based Tic Tac Toe game** with multiple layouts:
- **3x3** – Classic Tic Tac Toe  
- **4x4** – Bigger board with a smart AI opponent  
- **5x5** – Only playable in Player vs Player mode  

The AI uses a **Minimax algorithm** (with depth limit for 4x4) to make strategic moves.  

## Features
- Player vs Player mode  
- Player vs Computer mode (smart AI for 3x3 and 4x4)  
- Dynamic board display for 3x3, 4x4, and 5x5  
- Input validation and win/draw detection  
- Fast and smooth gameplay  

## How to Play
1. Run the Python script:  
   ```bash
   python TicTacToe.py
Select your grid size (3x3, 4x4, or 5x5).

Choose the game mode (PvP or PvC).

Pick your letter (x or o) if playing against the computer.

Enter positions to place your mark. The board updates after each move.

The game ends when a player wins or the board is full (draw).

Example Board (3x3)
markdown
Copy code
       |       |
___1___|___2___|___3___
       |       |
___4___|___5___|___6___
       |       |
___7___|___8___|___9___
       |       |
Tech Stack
Python 3.x

License
This project is open-source. Feel free to use and modify it for learning purposes!