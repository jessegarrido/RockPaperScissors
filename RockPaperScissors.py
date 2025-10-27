import random
print("Welcome to Paper, Rock, Scissors\nChoose your throw")
user_sel=input()
user_sel=user_sel.lower()
validthrows = ['rock', 'paper', 'scissors']
if user_sel not in validthrows:
    print(f"Invalid selection: {user_sel}. Please choose rock, paper, or scissors.")
computer_sel=random.choice(validthrows)
print(f"Computer throws: {computer_sel}")
if user_sel == 'rock':
    if computer_sel == 'rock':
        print('Tie! Both selected Rock')
    elif computer_sel == 'paper':
        print('You lose! Paper covers Rock')
    else:
        print('You win! Rock crushes Scissors')
elif user_sel == 'paper':
    if computer_sel == 'rock':
        print('You win! Paper covers Rock')
    elif computer_sel == 'paper':
        print('Tie! Both selected Paper')
    else:
        print('You lose! Scissors cut Paper')
elif user_sel == 'scissors':
    if computer_sel == 'rock':
        print('You lose! Rock crushes Scissors')
    elif computer_sel == 'paper':
        print('You win! Scissors cut Paper')
    else:
        print('Tie! Both selected Scissors')    