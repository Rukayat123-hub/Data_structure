# # method1: using square brackets
# empty_list =[]
# print(empty_list)  # output:[]

# method2: using the list() constructor
# empty_list2 = list()
# print(empty_list2) #output: []


# # list of integers
# numbers =[1,2,3,4,5]
# print(numbers)  # output:[1,2,3,4,5]


# # list of strings
# fruits = ["apple","banana","cherry"]
# print(fruits) # output : ['apple', 'banana', 'cherry']

# # Mixed data types
# mixed_list =["Alice", 25,5.8,True]
# print(mixed_list) # Output: ['Alice', 25, 5.8, True]

# # From a string (each character becomes an element)
# chars =list("hello")
# print(chars) # Output: ['h', 'e', 'l', 'l', 'o']

# my_tuple =(10,20,30)
# list_from_tuple =list(my_tuple)
# print(list_from_tuple) # Output:[10,20,30]


# # Squares of numbers 0–4
# squares =[x**2 for x in range(5)]
# print(squares)
# # Output: [0, 1, 4, 9, 16]

# # cubes of numbers 0–6
# cubes =[x**3 for x in range(6)]
# print(cubes)
# # Output: [0, 1, 8,27,64,125]


# # Even numbers between 0–10
# evens = [x for x in range(11) if x % 2 == 0]
# print(evens)  # Output: [0, 2, 4, 6, 8, 10]

# # Matrix-like list
# matrix = [[1, 2], [3, 4], [5, 6]]
# print(matrix)  # Output: [[1, 2], [3, 4], [5, 6]]

# # Accessing elements in a nested list
# print(matrix[0])     # Output: [1, 2]
# print(matrix[0][1])  # Output: 2


# # Accessing elements in a nested list
# print(matrix[1])     # Output: [3, 4]
# print(matrix[2][0])  # Output: 5



# fruits = ["mango", "orange", "banana"]
# print(fruits)       # ['mango', 'orange', 'banana']
# print(fruits[0])    # mango (first element)
# print(fruits[2])    # banana (third element)


items = ["rice", "beans", "yam", "rice"]
print(items)  # ['rice', 'beans', 'yam', 'rice']


numbers = [1, 2, 3]
numbers[1] = 20  # Changing element at index 1
print(numbers)   # [1, 20, 3]

numbers = [1, 2, 3, 4, 5, ]
numbers[3] = 30
print(numbers)
mixed = [10, "Nigeria", 3.14, True]
print(mixed)  # [10, 'Nigeria', 3.14, True]



nested_list = [[1, 2], ["a", "b"]]
print(nested_list)       # [[1, 2], ['a', 'b']]
print(nested_list[0][1]) # 2


names = ["Ada"]
names.append("Bola")
names.append("Chidi")
print(names)  # ['Ada', 'Bola', 'Chidi']












