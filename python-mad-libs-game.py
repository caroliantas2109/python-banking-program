# MAD LIBS GAME

'''
Mad Libs = A word game where the user fills in blanks
with different words to create a funny story.
'''

# GET USER INPUT

adjective1 = input("Enter an adjective (description): ")
noun1 = input("Enter a noun (person, place, or thing): ")
adjective2 = input("Enter another adjective (description): ")
verb1 = input("Enter a verb ending in 'ing': ")
adjective3 = input("Enter one more adjective (description): ")

# DISPLAY THE STORY

print("\n----- YOUR STORY -----\n")

print(f"Today I went to a {adjective1} zoo.")
print(f"At the zoo, I saw a {noun1}.")
print(f"The {noun1} was {adjective2} and was {verb1}.")
print(f"I was feeling {adjective3}.") 