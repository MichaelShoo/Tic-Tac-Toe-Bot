class Board:
      def __init__(self):
            self.sign = " "
            self.size = 3
            self.board = list(self.sign * self.size**2)
            self.winner = ""
      def get_size(self): 
             return self.size
      def get_winner(self):
            return self.winner   
      def set(self, cell, sign):
            valid_choices = ['A1', 'B1', 'C1', 'A2', 'B2', 'C2', 'A3', 'B3', 'C3']
            index = valid_choices.index(cell)
            self.board[index] = sign
            
      def isempty(self, cell):
            valid_choices = ['A1', 'B1', 'C1', 'A2', 'B2', 'C2', 'A3', 'B3', 'C3']
            index = valid_choices.index(cell)
            if(self.board[index] == ' '):
                  return True
            else:
                  return False
            # return True if the cell is empty (not marked with X or O)
            
      def isdone(self):
            done = False
            self.winner = ''
            testList = [test1, test2, test3, test4, test5, test6] = self.board[0]+self.board[1]+self.board[2], self.board[3]+self.board[4]+self.board[5], self.board[6]+self.board[7]+self.board[8], self.board[0]+self.board[3]+self.board[6], self.board[1]+self.board[4]+self.board[7], self.board[2]+self.board[5]+self.board[8]
            for i in testList:
                  if(i == 'XXX'):
                        done = True
                        self.winner = "X"
                  elif(i == 'OOO'):
                        done = True
                        self.winner = 'O'
            if(self.board[2]+self.board[4]+self.board[6] == 'XXX'):
                  done = True
                  self.winner = 'X'
            elif(self.board[0]+self.board[4]+self.board[8] == 'XXX'):
                  done = True
                  self.winner = 'X'
            elif(self.board[2]+self.board[4]+self.board[6] == 'OOO'):
                  done = True
                  self.winner = 'O'
            elif(self.board[0]+self.board[4]+self.board[8] == 'OOO'):
                  done = True
                  self.winner = 'O'
            else:
                  for i in self.board:
                        if i == ' ':
                              break
                  else:
                        done = True
            return done
            
      def show(self):
            print('   A   B   C') 
            print(' +---+---+---+')
            print('1| {} | {} | {} |'.format(self.board[0], self.board[1], self.board[2]))
            print(' +---+---+---+')
            print('2| {} | {} | {} |'.format(self.board[3], self.board[4], self.board[5]))
            print(' +---+---+---+')
            print('3| {} | {} | {} |'.format(self.board[6], self.board[7], self.board[8]))
            print(' +---+---+---+')

               
