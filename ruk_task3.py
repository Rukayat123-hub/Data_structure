# name = input("Enter your name: ")
# print(name.upper())

# word = "python"
# print(word[0])
# print(word[5])




# name =input("Enter user name:")
# print(f"Hello!,where is {name}")

# text = "programme"
# print(text.index("programme"))

# text ="Hello world"
# print(text.replace("world","python"))


# text = "python is a  programming language"
# print("python" in text)  # true


# word ="python"
# print(word[::-1]) # nohtyp


# text = "python  "
# print(text.rstrip())  
# # Output: python



# # Ask the user to enter a sentence
# sentence = input("Enter a sentence: ")

# # Define vowels
# vowels = "aeiou"

# # Count the vowels
# vowel_count = 0
# for char in sentence:
#     if char in vowels:
#         vowel_count += 1

# # Print the number of vowels
# print("Number of vowels in the sentence:", vowel_count)


# num = int("1234")  # Convert string to integer
# result = num * 2   # Multiply by 2
# print(result)      # Output: 2468
# fruits = "apple,banana,orange".split(",")
# print(fruits)
# sentence = input("Enter a sentence: ")

# for word in sentence.split():
#     print(word)

text = "Hello world example"
new_text = text.replace(" ", "_")
print(new_text)  # Output: Hello world


word = "Banana"
count_a = word.lower().count("a")
print(count_a)  # Output: 3

url = "https://example.com"

if url.startswith("https://"):
    print("The string starts with https://")
else:
    print("The string does not start with https://")