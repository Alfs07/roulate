print('before you can continue, please put your name and age')
name = input('What is your name? ')
age = input('How old are you? ')

def greet():
    if int(age) < 18:
        print(f'Sorry {name}, you are not old enough to use this app.')
        return False
    else:
        print(f'Hello {name}, welcome to the incorection world!')
        return True

if not greet():
    exit()

coin = 100

def roulate(coin, bet):
    import random
    x = random.randint(1, 6)
    y = random.randint(1, 6)
    print(f'Roulate numbers: {x}, {y}')
    if x == y:
        print('You are dead! You lose your bet.')
        coin -= bet
    else:
        print('You are alive! You win your bet.')
        coin += bet
    print(f'You now have {coin} coins')
    return coin

while coin > 0:
    print(f'You have {coin} coins')
    bet = int(input('How many coins do you want to bet? '))
    if bet > coin or bet <= 0:
        print('Invalid bet amount!')
        continue
    coin = roulate(coin, bet)
    if coin <= 0:
        print('You have run out of coins! Game over.')
        break
    play_again = input('Do you want to play again? (y/n): ')
    if play_again.lower() != 'y':
        print('Thanks for playing!')
        break