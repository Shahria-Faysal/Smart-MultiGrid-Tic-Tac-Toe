# Tic Tac Toe Game With Minimax Algorithm


import os
os.system("cls" if os.name == "nt" else "clear")

print("============================================================")
print("           🎮  Simple Multi-Layout Tic Tac Toe  🎮")
print("============================================================\n")
print("Welcome to a modern twist on the classic Tic Tac Toe!")
print("Play against another player or challenge the computer.\n")
print("Choose from 3 awesome grid layouts:\n")
print("   1️⃣  3x3  – Classic Tic Tac Toe")
print("   2️⃣  4x4  – Bigger board, bigger brain")
print("   3️⃣  5x5  – Only playable in PvP mode\n")
print("============================================================\n")

while True:
    try:
        grid = int(input("👉 Select your grid size (1 / 2 / 3): "))
        if grid in (1, 2, 3):
            break
        else:
            print("⚠️  Please enter 1, 2 or 3.\n")
    except ValueError:
        print("⚠️  Invalid input. Enter a number.\n")

print("\n✨ Great choice! Starting the game...\n")

if grid == 1:
  print("You have selected 3x3 grid")

  def board(arr):

    print('       |       |')

    for i in range(9):
          print(f"___{arr[i]}___", end="")
          if i == 1 or i == 0 or i == 3 or i == 4 or i == 6 or i == 7:
              print("|", end="")

          elif i == 2 or i == 5:
              print('\n       |       |')

    print('\n       |       |')
    print('       |       |\n')



  arr = [1,2,3,4,5,6,7,8,9]
  board(arr)


  def ispositionfree(possition):
      if arr[possition] != 'x' and arr[possition] != 'o':
            return True
      else:
            return False


  def checkdraw():
      for i in range(9):
            if arr[i] != 'x' and arr[i] != 'o':
                return False
            
      return True

  def checkwin():
        if (arr[0] == arr[1] and arr[1] == arr[2] and (arr[0] == 'x' or arr[0] == 'o')):
          return True
        elif (arr[3] == arr[4] and arr[3] == arr[5] and (arr[3] == 'x' or arr[3] == 'o')):
          return True
        elif (arr[6] == arr[7] and arr[6] == arr[8] and (arr[6] == 'x' or arr[6] == 'o')):
          return True
        elif (arr[0] == arr[3] and arr[0] == arr[6] and (arr[0] == 'x' or arr[0] == 'o')):
          return True
        elif (arr[1] == arr[4] and arr[1] == arr[7] and (arr[1] == 'x' or arr[1] == 'o')):
          return True
        elif (arr[2] == arr[5] and arr[2] == arr[8] and (arr[2] == 'x' or arr[2] == 'o')):
          return True
        elif (arr[0] == arr[4] and arr[0] == arr[8] and (arr[0] == 'x' or arr[0] == 'o')):
          return True
        elif (arr[6] == arr[4] and arr[6] == arr[2] and (arr[6] == 'x' or arr[6] == 'o')):
          return True
        else:
          return False


  def checkwinmark(mark):
        if (arr[0] == arr[1] and arr[1] == arr[2] and arr[0] == mark):
          return True
        elif (arr[3] == arr[4] and arr[3] == arr[5] and arr[3] == mark):
          return True
        elif (arr[6] == arr[7] and arr[6] == arr[8] and arr[6] == mark):
          return True
        elif (arr[0] == arr[3] and arr[0] == arr[6] and arr[0] == mark):
          return True
        elif (arr[1] == arr[4] and arr[1] == arr[7] and arr[1] == mark):
          return True
        elif (arr[2] == arr[5] and arr[2] == arr[8] and arr[2] == mark):
          return True
        elif (arr[0] == arr[4] and arr[0] == arr[8] and arr[0] == mark):
          return True
        elif (arr[6] == arr[4] and arr[6] == arr[2] and arr[6] == mark):
          return True
        else:
          return False


  def insertmove(letter, possition):
      if ispositionfree(possition):
            arr[possition] = letter
            board(arr)
            if checkdraw():
                print("Draw")
                exit() 
                
            if checkwin():
                if letter == bot:   ##exit not return, since we just want to exit this draw function
                  print("Bot Wins")
                  exit()

                else:
                      print("Player Wins")
                      exit()
            return
      else:
            print("Position already taken")
            while True:
              possition = int(input("Enter another position:"))
              if possition > 0 and possition <= 9:
                insertmove(letter, possition-1)
                break
              else:
                print("Enter a valid position between 1 and 9")


  def insertmovePvP(letter, possition):
      if ispositionfree(possition):
            arr[possition] = letter
            board(arr)
            if checkdraw():
                print("Draw")
                exit() 
                
            if checkwin():
                if letter == 'x':   ##exit not return, since we just want to exit this draw function
                  print("Player 2 Wins")
                  exit()

                else:
                      print("Player 1 Wins")
                      exit()
            return
      else:
            print("Position already taken")
            while True:
              possition = int(input("Enter another position:"))
              if possition > 0 and possition <= 9:
                insertmove(letter, possition-1)
                break
              else:
                print("Enter a valid position between 1 and 9")



  mode = int(input("Select mode:\n\n\n1. Player vs Player\n2. Player vs Computer\n\n"))
  print("-------------------------------------")


  if mode == 2:
    player = input("Select your letter: (x/o): ")
    if player == 'x':
        bot = 'o'

    else:
        bot = 'x'
    
    print("\nPlayer vs Computer\n")
    print(f"Player is '{player}' and bot is '{bot}'\n")
    print("Player plays first\n")
    print("Starting the game....\n\n")

    board(arr)

    def botturn():
        print("\n\n")
        print("Bot is making its move...\n")
        bestscore = -1000
        bestmove = 0
        for i in range(9):
            if arr[i] != 'x' and arr[i] != 'o':
              arr[i] = bot
              score = minimax(arr, 0 , False)
              arr[i] = i+1
              if score > bestscore:
                  bestscore = score
                  bestmove = i
      
        insertmove(bot, bestmove)
        return
    
    def playerturn():
        while True:
          possition = int(input(f"\n\nEnter position for '{player}': \n"))
          possition -= 1
          if possition >= 0 and possition <= 9:
            insertmove(player, possition)
            break
          else:
              print("Enter a valid position between 1 and 9")

  else:
    print("Player vs Player\n")
    print("Player 1 is 'o' and player 2 is 'x'\n")
    print("Starting the game....\n\n")


    player = 'o'
    bot = 'x'
    board(arr)
    def botturn():
        while True:
          possition = int(input("\n\nEnter position for 'x': \n"))
          possition -= 1
          if possition >= 0 and possition <= 9:
            insertmovePvP(bot, possition)
            break
          else:
              print("Enter a valid position between 1 and 9")
    
    def playerturn():
        while True:
          possition = int(input(f"\n\nEnter position for 'o': \n"))
          possition -= 1
          if possition >= 0 and possition <= 9:
            insertmovePvP(player, possition)
            break
          else:
              print("Enter a valid position between 1 and 9")
      


  def minimax(arr, depth, ismaximizing):
    if checkwinmark(bot):
        return 100 - depth
    
    elif checkwinmark(player):
        return -100 + depth
    
    elif checkdraw():
        return 0
    
    if ismaximizing:
        bestscore = -1000
        for i in range(9):
          if arr[i] != 'x' and arr[i] != 'o':
              arr[i] = bot
              score = minimax(arr, 0, False)
              arr[i] = i+1
              if score > bestscore:
                bestscore = score
        return bestscore
    
    else:
        bestscore = 1000
        for i in range(9):
          if arr[i] != 'x' and arr[i] != 'o':
              arr[i] = player
              score = minimax(arr, 0, True)
              arr[i] = i+1
              if score < bestscore:
                bestscore = score
        return bestscore



  def playgame():
      while not checkdraw():
          playerturn()
          botturn()

  playgame()



elif grid == 2:
     
     print("You have selected 4x4 grid\n")

     def board(arr):
          print('        |        |        |')

          for i in range(16):
              print(f"___{arr[i]}___", end="")
              
              if i % 4 != 3:
                  print("|", end="")
              else:
                  print('\n        |        |        |')
                  
          print('        |        |        |\n')


     arr = [f"{i:02}" for i in range(1, 17)]
     board(arr)




     def checkwin():
        # Rows
       for i in [0, 4, 8, 12]:
           if arr[i] == arr[i+1] == arr[i+2] == arr[i+3] and arr[i] in ('-x', '-o'):
               return True

        # Columns
       for i in range(4):
           if arr[i] == arr[i+4] == arr[i+8] == arr[i+12] and arr[i] in ('-x', '-o'):
               return True

        # Diagonals
       if arr[0] == arr[5] == arr[10] == arr[15] and arr[0] in ('-x', '-o'):
           return True
       if arr[3] == arr[6] == arr[9] == arr[12] and arr[3] in ('-x', '-o'):
           return True

       return False


     def checkwinmark(mark):
        # Rows
       for i in [0, 4, 8, 12]:
           if arr[i] == arr[i+1] == arr[i+2] == arr[i+3] == mark:
               return True

        # Columns
       for i in range(4):
           if arr[i] == arr[i+4] == arr[i+8] == arr[i+12] == mark:
               return True

        # Diagonals
       if arr[0] == arr[5] == arr[10] == arr[15] == mark:
           return True
       if arr[3] == arr[6] == arr[9] == arr[12] == mark:
            return True

       return False
     
     def ispositionfree(possition):
        if arr[possition] != '-x' and arr[possition] != '-o':
          return True
        else:
          return False


     def checkdraw():
          for i in range(16):
                if arr[i] != '-x' and arr[i] != '-o':
                    return False
                
          return True

     def insertmove(letter, possition):
      if ispositionfree(possition):
          arr[possition] = "-"+letter
          board(arr)
          if checkdraw():
               print("Draw")
               exit() 
               
          if checkwin():
               if letter == bot:   ##exit not return, since we just want to exit this draw function
                print("Bot Wins")
                exit()

               else:
                    print("Player Wins")
                    exit()
          return
      else:
           print("Position already taken")
           while True:
             possition = int(input("Enter another position:"))
             if possition > 0 and possition <= 16:
              insertmove(letter, possition-1)
              break
             else:
              print("Enter a valid position between 1 and 16")


     def insertmovePvP(letter, possition):
        if ispositionfree(possition):
          arr[possition] = "-"+letter
          board(arr)
          if checkdraw():
               print("Draw")
               exit() 
               
          if checkwin():
               if letter == '-x':   ##exit not return, since we just want to exit this draw function
                print("Player 2 Wins")
                exit()

               else:
                    print("Player 1 Wins")
                    exit()
          return
        else:
           print("Position already taken")
           while True:
             possition = int(input("Enter another position:"))
             if possition > 0 and possition <= 16:
              insertmove(letter, possition-1)
              break
             else:
              print("Enter a valid position between 1 and 16")


     mode = int(input("Select mode:\n\n\n1. Player vs Player\n2. Player vs Computer\n\n"))
     print("-------------------------------------")


     if mode == 2:
        player = input("Select your letter: (x/o): ")
        if player == 'x':
            bot = 'o'
            player = 'x'

        else:
            bot = 'x'
            player = 'o'
      
        print("\nPlayer vs Computer\n")
        print(f"Player is '{player}' and bot is '{bot}'\n")
        print("Player plays first\n")
        print("Starting the game....\n\n")

        board(arr)

        def botturn():
              print("\n\n")
              print("Bot is making its move...\n")
              bestscore = -1000
              bestmove = 0
              for i in range(16):
                  if ispositionfree(i):
                    og_val = arr[i]
                    arr[i] = bot
                    score = minimax(arr, 0 , False)
                    arr[i] = og_val
                    if score > bestscore:
                        bestscore = score
                        bestmove = i
            
              insertmove(bot, bestmove)
              return
          
        def playerturn():
              while True:
                possition = int(input(f"\n\nEnter position for '{player}': \n"))
                possition -= 1
                if possition >= 0 and possition <= 16:
                  insertmove(player, possition)
                  break
                else:
                    print("Enter a valid position between 1 and 16")

     else:
        print("Player vs Player\n")
        print("Player 1 is 'o' and player 2 is 'x'\n")
        print("Starting the game....\n\n")


        player = 'o'
        bot = 'x'
        board(arr)
        def botturn():
            while True:
              possition = int(input("\n\nEnter position for 'x': \n"))
              possition -= 1
              if possition >= 0 and possition <= 16:
                insertmovePvP(bot, possition)
                break
              else:
                  print("Enter a valid position between 1 and 9")
        
        def playerturn():
            while True:
              possition = int(input(f"\n\nEnter position for 'o': \n"))
              possition -= 1
              if possition >= 0 and possition <= 16:
                insertmovePvP(player, possition)
                break
              else:
                  print("Enter a valid position between 1 and 16")


     def minimax(arr, depth, ismaximizing):
        maxdepth = 6
        if checkwinmark(bot):
            return 100 - depth
        
        elif checkwinmark(player):
            return -100 + depth
        
        elif checkdraw() or depth >= maxdepth:
            return 0
        
        if ismaximizing:
            bestscore = -1000
            for i in range(16):
              if ispositionfree(i):
                  og_val = arr[i]
                  arr[i] = bot
                  score = minimax(arr, depth+1, False)
                  arr[i] = og_val
                  if score > bestscore:
                    bestscore = score
            return bestscore
        
        else:
            bestscore = 1000
            for i in range(16):
              if ispositionfree(i):
                  og_val = arr[i]
                  arr[i] = player
                  score = minimax(arr, depth+1, True)
                  arr[i] = og_val
                  if score < bestscore:
                    bestscore = score
            return bestscore 


     def playgame():
       while not checkdraw():
        playerturn()
        botturn()

     playgame()



elif grid == 3:

     print("You have selected 5x5 grid")

     def board(arr):
          print('        |        |        |        |')

          for i in range(25):
              print(f"___{arr[i]}___", end="")

              if i % 5 != 4:
                  print("|", end="")
              else:
                  print('\n        |        |        |        |')

          print('        |        |        |        |')

     arr = [f"{i:02}" for i in range(1, 26)]
     board(arr)



     def checkwin():
        # Rows
       for i in [0, 5, 10, 15, 20, 25]:
           if arr[i] == arr[i+1] == arr[i+2] == arr[i+3] == arr[i+4] and arr[i] in ('x', 'o'):
               return True

        # Columns
       for i in range(5):
           if arr[i] == arr[i+5] == arr[i+10] == arr[i+15] == arr[i+20] and arr[i] in ('x', 'o'):
               return True

        # Diagonals
       if arr[0] == arr[6] == arr[12] == arr[18] == arr[24] and arr[0] in ('x', 'o'):
           return True
       if arr[4] == arr[8] == arr[12] == arr[16] == arr[20] and arr[3] in ('x', 'o'):
           return True

       return False
     


     def checkdraw():
          for i in range(16):
                if arr[i] != 'x' and arr[i] != 'o':
                    return False
                
          return True

     def ispositionfree(possition):
        if arr[possition] != '-x' and arr[possition] != '-o':
          return True
        else:
          return False

     
     def insertmovePvP(letter, possition):
        if ispositionfree(possition):
          arr[possition] = "-"+letter
          board(arr)
          if checkdraw():
               print("Draw")
               exit() 
               
          if checkwin():
               if letter == 'x':   ##exit not return, since we just want to exit this draw function
                print("Player 2 Wins")
                exit()

               else:
                    print("Player 1 Wins")
                    exit()
          return
        else:
           print("Position already taken")
           while True:
             possition = int(input("Enter another position:"))
             if possition > 0 and possition <= 16:
              insertmove(letter, possition-1)
              break
             else:
              print("Enter a valid position between 1 and 16")


     print("Player vs Player\n")
     print("Player 1 is 'o' and player 2 is 'x'\n")
     print("Starting the game....\n\n")

     player = 'o'
     bot = 'x'
     board(arr)
     def botturn():
        while True:
          possition = int(input("\n\nEnter position for 'x': \n"))
          possition -= 1
          if possition >= 0 and possition <= 25:
            insertmovePvP(bot, possition)
            break
          else:
              print("Enter a valid position between 1 and 25")
    
     def playerturn():
        while True:
          possition = int(input(f"\n\nEnter position for 'o': \n"))
          possition -= 1
          if possition >= 0 and possition <= 25:
            insertmovePvP(player, possition)
            break
          else:
              print("Enter a valid position between 1 and 25")



     def playgame():
       while not checkdraw():
        playerturn()
        botturn()

     playgame()
