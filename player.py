import random

class Player:
      def __init__(self, name, sign, board=None):
            self.name = name 
            self.sign = sign  
      def get_sign(self):
            return self.sign
      def get_name(self):
            return self.name
      def choose(self, board):

            valid_choices = ['A1', 'B1', 'C1', 'A2', 'B2', 'C2', 'A3', 'B3', 'C3']
            while True: 
                  cell = input(f'{self.name}, {self.sign}: Enter a cell [A-C][1-3]:\n').upper()
                  if cell in valid_choices :
                        if board.isempty(cell):
                              board.set(cell, self.sign)
                              break
                        else:
                              print('You did not choose correctly.')
                  else:
                        print('You did not choose correctly.')
                        
class AI(Player):
      def __init__(self, name, sign, board):
            super().__init__(name, sign)
            self.board = board

      def choose(self, board):
            valid_choices = ['A1', 'B1', 'C1', 'A2', 'B2', 'C2', 'A3', 'B3', 'C3']
            temp = list(valid_choices)
            for i in valid_choices:
                  if(board.isempty(i) == False):
                        temp.remove(i)
            valid_choices = temp
            tile = random.choice(valid_choices)
            board.set(tile, self.sign)



class MiniMax(AI):
      def __init__(self, name, sign, board):
            super().__init__(name, sign, board)
            self.opponentSign = ''
            if self.sign == 'X':
                  self.opponentSign = 'O'
            else: 
                  self.opponentSign = 'X'
      def choose(self, board):
            cell = MiniMax.minimax(self, board, True, True)
            board.set(cell, self.sign)
            return cell  

      def minimax(self, board, self_player,start):
            if board.isdone():
                  if board.get_winner() == self.sign:
                        return 1
                  elif board.get_winner() == self.opponentSign:
                        return -1
                  else:
                        return 0
            valid_choices = ['A1', 'B1', 'C1', 'A2', 'B2', 'C2', 'A3', 'B3', 'C3']
            maxscore = -10
            minscore = 10
            move = ''
            for cell in valid_choices:
                  if board.isempty(cell):

                        if self_player == True:
                              board.set(cell, self.sign)
                              score = MiniMax.minimax(self,board, False, False)
                              if score> maxscore:
                                    maxscore = score
                                    move = cell
                        else:
                              board.set(cell, self.opponentSign)
                              score = MiniMax.minimax(self,board, True, False)
                              if score < minscore:
                                    minscore = score
                                    move = cell
                        board.set(cell,' ')
            if start:
                  return move
            elif self_player:
                  return maxscore
            else:
                  return minscore






      