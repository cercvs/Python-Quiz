print ('Hello. Welcome to the Quiz.')

playing = input('Do you wish to participate? ')

if playing.lower() != 'yes': 
    print('See You Next Time.')
    quit() 


print ('Lets Begin.')
score = 0

answer = input('What color is an apple? ')
if answer.lower() == 'red':
    print ('Correct. Next Question')
    score += 1
else:
    print ('Incorrect. Next Question')

answer = input('What writing instument is used in offices ')
if answer.lower() == 'pen':
    print ('Correct. Next Question')
    score += 1
else:
    print ('Incorrect. Next Question')

answer = input('How do plants create food for themselves? ')
if answer.lower() == 'photosynthesis':
    print ('Correct. Next Question')
    score += 1
else:
    print ('Incorrect. Next Question') 

answer = input('What is the main part of a car located under the Bonnet? ')
if answer.lower() == 'engine':
    print ('Correct. Next Question')
    score += 1
else:
    print ('Incorrect. Next Question')     

answer = input('Why do fish have gills? ')
if answer.lower() == 'to breathe':
    print ('Correct. End of Quiz. Look below to view final score')
    score += 1
else:
    print ('Incorrect. Next Question')

print('Final Score = ' + ' ' + str(score) + ' ' +'out of 5 questions')