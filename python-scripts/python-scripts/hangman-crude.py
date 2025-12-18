print 'time to play hangman'
secret = 'crocodile'
guesses = 'aeiou'
turns = 5

while turns > 0:
  for letter in secret:
    if letter in guesses:
      print letter,
    else:
      print '_',

  print
  guess = raw_input('guess a letter: ')
  guesses += guess
  turns -= 1

