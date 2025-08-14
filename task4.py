# quote = input("Enter your favorite quote: ")

# # Convert to title case
# quote_title = quote.title()

# # Print with quotation marks using escape sequences
# print("\"" + quote_title + "\"")



# #2.   # Create an empty list
# shopping_list = []

# # Ask for 3 shopping items
# for i in range(3):
#     item = input(f"Enter shopping item {i+1}: ")
#     shopping_list.append(item)

# # Display as a single string separated by commas
# print(", ".join(shopping_list))

# #3  # Ask the user for a sentence
# sentence = input("Enter a sentence: ")

# # Split the sentence into words
# words = sentence.split()

# # Count the number of words
# word_count = len(words)

# # Display the result
# print("Number of words in the sentence:", word_count)      
# BAYO

names = []
scores = []

# Ask the user for 3 students' names and scores
for i in range(3):
    name = input(f"Enter name of student {i+1}: ")
    score = input(f"Enter score of {name}: ")
    
    names.append(name)
    scores.append(score)

# Print formatted output
print("\nStudent Scores")
print("-----------------")
for i in range(len(names)):
    print(f"{names[i]:<15} — {scores[i]}")
