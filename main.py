# Stone Paper Sissor Game

import random  #imported module to genrate random for computer side

select = ['stone','paper','scissors'] # game content

comp = random.choice(select)    #comp input 
user = input("Enter : 'stone' , 'paper' or 'scissors' \n----> ").strip().lower() # user input

print(f'You chose : {user}\nComputer chose: {comp}') # display to user 

#game rules
# among three cases user can chose and same computer can chose 
# so total 3 * 3 = 9 cases 
# but we need to draw if user and comp chose same

if(user==comp):
    print('Its a Draw !!!\n TRY AGAIN')          #case for (stone-stone),(paper-paper),(scissors-scissors)
else :
    #stone - paper,scissors 
    if(user == 'paper' and comp == 'stone') :
        print(f'Paper covered the stone !!! \n YOU WON ')
    elif(user == 'scissors' and comp == 'stone') :
        print(f'Stone crushed the scissors !!! \n YOU LOSE') 
    #paper - stone,scissors
    elif(user == 'scissors' and comp == 'paper') :
        print(f'scissors cut the paper !!! \n YOU WON')
    elif(user == 'stone' and comp == 'paper') :
        print(f'Paper covered the stone !!! \n YOU LOSE')
    #scissors - paper,stone
    elif(user == 'paper' and comp == 'scissors') :
        print(f'scissors cut the paper !!! \n YOU LOSE')
    elif(user == 'stone' and comp == 'scissors') :
        print(f'Stone crushed the scissors !!! \n YOU WON')
    else:
        print(" INVALID INPUT !\n Please enter among : 'stone','paper','scissors' ")