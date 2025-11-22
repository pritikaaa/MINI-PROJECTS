print('Welcome to the Quiz Game!')

playing = input('Do you want to play? (yes/no): ')
playing = playing.lower()
if playing == 'yes':
    print('Great! Let\'s get started.')
else:
    print('Okay, maybe next time!')
    quit()
score = 0
answer = input('What is the capital of France? ')
answer = answer.lower()
if answer == 'paris':
    print('Correct!')
    score += 1
else:
    print('Incorrect! The capital of France is Paris.')
answer = input('What is 5 + 7? ')
if answer == '12':
    print('Correct!')
    score += 1      
else:
    print('Incorrect! 5 + 7 is 12.')    
answer = input('What is the largest planet in our solar system? ')
answer = answer.lower()
if answer == 'jupiter':
    print('Correct!')
    score += 1
else:
    print('Incorrect! The largest planet is Jupiter.')
print('You got ' + str(score) + ' questions correct!')
print('You got ' + str((score / 3) * 100) + '% correct!')
