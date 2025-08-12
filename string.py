    
name ="Ada Balogun"
print(name.upper())
# ADA BALOGUN

sentence ="Python is Amazing" 
print(sentence.title())
 # python is Amazing
text = "  Abuja  "
print(text.strip())
#  Abuja
text = "  this my book  "
print(text.strip())
#  this my book
message = "I love java"
print(message.replace("java" ,"python"))

text ="Hello ABEOKUTA"
print(text.swapcase())
# hello abeokuta

text = "   Nigeria"
print(text.lstrip())  
# Nigeria

text = "Nigeria   "
print(text.rstrip())  
#  Nigeria

fruits = "mango orange banana"
print(fruits.split())  
# ['mango', 'orange', 'banana']

text = "one,two,three,four,five,six"
print(text.rsplit(" ,", 2))  
# ['one,two', 'three', 'four']


lines = "Line 1\nLine 2\nLine 3"
print(lines.splitlines())  
#  ['Line 1', 'Line 2', 'Line 3']


words = ["I", "love", "Python"]
print(" ".join(words))  
# I love Python


text = "Python"
print(text.center(50, "-"))  
# -------Python-------



text = "Python"
print(text.ljust(20, "*"))  
# Python****


num = "42"
print(num.zfill(10))  
# 00042
print("Lagos".isalpha())  # True
print("Lagos123".isalpha())  # False+

print("12345".isdigit())  # True
print("123a".isdigit())   # False
print("Python3".isalnum())  # True
print("Python 3".isalnum()) # False


