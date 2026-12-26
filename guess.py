import random

class Guess:
    
    comp = random.randint(1,10)
    

    def __init__(self,num,g = 0,point =0):
        self.num = num
        self.g = g
        self.point = point

    def play(self):
        
        if(self.num == self.comp):
            # self.g += 1
            self.point +=1
            print(f'Correct Guess {self.name} WON !!! \n guess point : {self.g}' )

        elif (self.num < self.comp):
            self.g -= 1
            print(f'Guess Higher no. please {self.name}  \n guess point : {self.g}' )

        elif(self.num > self.comp):
            self.g -= 1
            print(f'Guess Lower no. please {self.name} \n guess point : {self.g}' )


    @property
    def v_num(self):
        return self.num

    @v_num.setter
    def v_num(self,val):
        self.num = val


        
class Player(Guess):

    def __init__(self,name,num=0):

        super().__init__(num)
        self.name = name

    
 
print('Welcome to to the GUESS the No. GAME')
players = [] # list of players 
wins ={} # dict of players name : points 
losses ={} # dict of players name : points 

count = int(input('Enter the no of players : '))

for i in range(1,count+1):

    t = Player(input(f'Enter Player{i} name : '))
    players.append(t)

t = 1
while(t <= count):  # no of rounds are = no. of player * each player 

    for p in players:  #take guess for each player every round 

        r = int(input(f' Enter no {p.name}  :'))
        p.v_num = r

    

    print(f'Rounf  {t} ----------------------------------------')
    for p in players: # play game for each player every round

        p.play()
        wins[p.name] = p.point 
        losses[p.name] = p.g
    
    print(f' Round {t} stats : ') # round stats print every round
    for p in players:

        print(f'name : {p.name}  won : {p.point}  lose :{p.g} \n comp :  {p.comp}   you : {p.num}, ')
        print('----------------------------------------')

    t+=1


w = max(wins.values())
l = max(losses.values())

w1 = [] # list of max points holders
l1 = [] # list of min loss holders

for key,value in wins.items() : # make list of max point holders

    if(value == w):
        w1.append(key)
        # print(f'The winner is {key} with max points {value} ')

for key,value in losses.items() : # make list of min loss holders

    if(value == l):
        l1.append(key)
        # print(f'The winner is {key} with max points {value} ')




if(len(w1) == 1 and len(l1) == 1):

    print(f'the WINNER IS {w1[0]}')

else:

    print(f'We have TIE b/w these : \n {w1}')




# print(w1)
# print(l1)
# p1 = Player('AYU',1)
# p2 = Player('ashu',2)


# p1.play()
# p2.play()
# p1.v_num = 2
# p2.v_num = 2
# print('----------------------------------------')
# print(p1.name , p1.g , p1.comp , p1.num )
# print(p2.name , p2.g , p1.comp , p2.num)
# p1.play()
# p2.play()
# p1.v_num = 1
# p2.v_num = 1
# print('----------------------------------------')
# print(p1.name , p1.g , p1.comp , p1.num )
# print(p2.name , p2.g , p1.comp , p2.num)
# p1.play()
# p2.play()
# p1.v_num = 2
# p2.v_num = 1


# # name = input('Please enter your name : ')
# # num = int(input('Please enter your numbber :'))
# # p1 = Player(name,num)
# # p1.play()


# # mood = input("Enter 'YES' to Guess again and 'NO' to Quit Game :  ")

# # while(mood == 'YES'):

# #     r = int(input('Enter no  :'))
# #     p1.v_num = r
# #     p1.play()
# #     mood = input("Enter 'YES' to Guess again and 'NO' to Quit Game : ")












# # print(p1.__dict__)