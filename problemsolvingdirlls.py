
# new start of khan academy turor ME AUGUST 2025


# can you write out your plain-word steps now for finding the largest number in [3, 7, 2, 9, 5]?

# numbers = [3, 7, 2, 9, 5]
# largest_tracker = 3
#
# for i in numbers[1:]:
#     if largest_tracker<i:
#         largest_tracker = i
#
# print(largest_tracker)
#
# words = ["cat", "elephant", "dog", "giraffe"]
#
# longest_word = "cat"
#
# for word in words[1:]:
#     if len(longest_word)< len(word):
#         longest_word = word
#
# print(longest_word)








# numbers = [4, 7, 2, 9]
# sum = 0
#
# for number in numbers:
#     sum = number +sum
#     sum +=1
#
# print(sum)


# numbers = [4, 7, 2, 9, 6, 3]
#
# sum = 0
#
# for number in numbers:
#     if number %2 ==0:
#         sum = number + sum
#
#
# print(sum)


# numbers = [4, 7, 2, 9, 6, 3]
# count = 0
#
# for number in numbers:
#     if number %2 !=0:
#         count = count +1
#
# print(count)


# numbers = [4, 7, 2, 9, 6, 3]
# new_list = []
#
# for numb in numbers:
#     if numb %2 !=0:
#         new_list.append(numb)
#
# print(new_list)

# words = ["cat", "elephant", "dog", "giraffe", "ant", "hippopotamus"]
#
# longest_word = "cat"
#
#
# same_length = []
# for word in words[1:]:
#
#     if len(longest_word)< len(word):
#         longest_word = word
#
#
#
# print(longest_word)
#
#
# for word in words:
#     if len(longest_word) == len(word):
#         same_length.append(word)
#
# print(same_length)


# numbers = [12, 5, 8, 21, 3, 17]
# smallest_num = 12
#
# for numb in numbers[1:]:
#     if numb<smallest_num:
#         smallest_num = numb
#
# print(smallest_num)

# words = ["banana", "apple", "kiwi", "strawberry", "pear"]
#
# shortest_word = "banana"
#
# for word in words[1:]:
#     if len(shortest_word)>len(word):
#         shortest_word = word
#
# print(shortest_word)

# words = ["cat", "elephant", "giraffe", "hippopotamus", "owl"]
#
# vowels = ["a", "e", "i", "o", "u"]
#
# most_vowels = "cat"
# most_vowels_count= 0
#
# for j in most_vowels:
#     if j in vowels:
#         most_vowels_count = most_vowels_count + 1
#
# for word in words[1:]:
#     word_vowel_count = 0
#     for i in word:
#         if i in vowels:
#             word_vowel_count = word_vowel_count + 1
#
#     if most_vowels_count<word_vowel_count:
#         most_vowels = word
#         most_vowels_count= word_vowel_count
#
#
# print(most_vowels)








# print("each word vowel count:", word_vowel_count)

# print("most vowel word vowel count", most_vowels_count)




# numbers = [4, 7, 4, 2, 7, 4, 9, 7, 7, 2, 4]
#
#
# most_appear = set()
# appear_count = 0
#
# for numb in numbers:
#     count = numbers.count(numb)
#     if count>appear_count:
#         appear_count = count
#         most_appear = {numb}
#
#     elif count == appear_count:
#         most_appear.add(numb)







#
# print(list(most_appear))
# print(appear_count)


# words = ["cat", "elephant", "dog", "giraffe"]
#
# most_letters = "cat"
# len_of_most_letters = len(most_letters)
#
# for word in words[1:]:
#     if len(most_letters)<len(word):
#         most_letters = word
#         len_of_most_letters = len(word)
#
#
#
#
#
#
# print(most_letters)
# print(len_of_most_letters)



#
# words = ["apple", "hi", "banana", "to", "grape"]
#
# shortest_word = []
#
# shortest_word_len = len(words[0])
#
#
# for word in words:
#     if shortest_word_len>len(word):
#         shortest_word_len = len(word)
#         shortest_word.clear()
#         shortest_word.append(word)
#
#
#
#     elif shortest_word_len == len(word):
#
#         shortest_word.append(word)
#
#
#
#
#
#
#
#
# print(shortest_word)
# print(shortest_word_len)



# words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
#
# dict ={}
#
#
# for word in words:
#     if word in dict:
#         dict[word] = dict[word] +1
#
#     else:
#         dict.update({word:1})
#
#
#
# print(dict)
#
# words = ["cat", "elephant", "octopus", "iguana", "dog"]
#
# vowels = ("a", "e", "i", "o", "u")
#
# most_vowels_words = []
#
# max_vowel_count = 0
#
# for word in words:
#
#     vowel_count_word = 0
#     for i in word:
#
#
#         if i in vowels:
#             vowel_count_word = vowel_count_word +1
#
#     if vowel_count_word>max_vowel_count:
#         most_vowels_words.clear()
#         max_vowel_count = vowel_count_word
#         most_vowels_words.append(word)
#
#     elif vowel_count_word == max_vowel_count:
#         most_vowels_words.append(word)
#
#
#
#
# print(most_vowels_words)
# print(max_vowel_count)






# text = input("Enter text: ").split()
#
# vowels = ("a", "e", "i", "o", "u")
#
# max_word = ""
# max_count = 0
#
# for word in text:
#     consonant_count = 0
#     for i in word:
#         if i not in vowels:
#             consonant_count = consonant_count +1
#
#
#     if consonant_count>max_count:
#         max_count = consonant_count
#         max_word = word
#
#
#
#
# print("Highest word wiht consonat: ", max_word)
# print("Number of consonant for the word: ", max_count)

# TRACKER END HERE ROUND 1

# ACCUMULATOR STARTED HERE ROUND 1


# user_input = input("Write the sentence for vowel check : ").split()
#
# vowels = ("a", "e", "i", "o", "u")
#
# total_vowel = 0
# for char in user_input:
#
#     for i in char:
#         if i in vowels:
#             total_vowel = total_vowel + 1
#
#
# print(f"Hey moron, you got total of {total_vowel} in your sentence, come back again JErkkkk!")

# text = input("Enter the text here: ").split()
#
# vowels = ("a", "e", "i", "o", "u")
#
# total_consonant = 0
#
#
# for char in text:
#     for i in char:
#         if i not in vowels:
#             total_consonant = total_consonant +1
#
#
# print(total_consonant)


# text = input("Enter the text here: ").split()
#
# vowels = ("a", "e", "i", "o", "u")
#
# vowel_counter = 0
# for word in text:
#     if word[0].lower() in vowels:
#         vowel_counter = vowel_counter +1
#
#
# print(vowel_counter)


# text = input("Enter the text here: ").split()
# vowels = ("a", "e", "i", "o", "u")
#
# total_vowel_words = 0
#
# for word in text:
#     word_vowel = 0
#     for i in word:
#         if i.lower() in vowels:
#             total_vowel_words = total_vowel_words +1
#             break
#
#
#
#
#
# print(total_vowel_words)

# Write a program that takes a line of text and counts the total number of words that end with a vowel.


# text = input("Enter the text here: ").split()
# vowels = ("a", "e", "i", "o", "u")
# words_with_vowels = 0
#
# for word in text:
#     if word[-1].lower() in vowels:
#         words_with_vowels = words_with_vowels +1
#
#
#
# print(words_with_vowels)


# text = input("Enter the text here: ").split()
#
# for word in text:
#     print(word[::-1], end=" ")


# text = input("Enter the text here: ").split()
#
# vowels = ("a", "e", "i", "o", "u")
#
# new_word = ""
#
# for word in text:
#     new_word = ""
#     for i in word:
#         if i not in vowels:
#
#             new_word  = new_word +i
#
#
#     print(new_word, end=" ")


# text = input("Enter the text here: ").split()
#
# vowels = ("a", "e", "i", "o", "u")
#
#
# for word in text:
#     new_word = ""
#     for i in word:
#         if i not in vowels:
#             new_word = new_word + i
#         elif i in vowels:
#             new_word = new_word + "*"
#
#     print(new_word, end=" ")



# text = input("Enter the text here: ").split()
#
# vowels = ("a", "e", "i", "o", "u")
#
#
# for word in text:
#     double_consonant= ""
#     for i in word:
#         if i.lower() not in vowels:
#             double_consonant = double_consonant + i*2
#
#         if i.lower() in vowels:
#             double_consonant = double_consonant + i
#
#
#     print(double_consonant, end=" ")



# SEARCERH PROBELM

# text = input("Enter the text here: ").lower()
#
#
# count = text.count("python")
#
# print(count)


# SEARCHER PROBLEM ===

# text = "I love python. PYTHON is great. python!".lower()
#
#
# index = text.find("python")
#
# while index !=-1:
#     print(index)
#
#     index = text.find("python", index+len("python"))
#
#
# print(text)


# text = "python is powerful"
#
# if text.find("python")== 0:
#     print("python is cool")
#
# else:
#     print("I love python")



# text = "I love python".lower()
#
# if text[-6:] == "python":
#     print("Ends with python")
#
# else:
#     print("Does not end with python")

# text = "I love python but java is good".lower()
#
# if text.find("java") != -1:
#     print('java foudn')
#
# else:
#     print('not found')


# text = "I love python".lower()
#
# if text.find("python") != -1 and text.find("java") != -1:
#     print("We found both")
#
#
# elif text.find("python") !=- 1 or text.find("java") != -1:
#     print("found one")
#
# else:
#     print("we do not found both")


# text = "I like python, java, and c++"
#
# words_to_search = ["python", "java", "ruby"]
#
# for word in words_to_search:
#     if word in text:
#         print(word)




# ROUND 2 OF 44 PATTERNS

# You have a list of numbers: [5, 1, 8, 3, 8, 2, 7, 8, 4].
# fFind the position (index) of the last time the largest number appears.

# Example: if the largest number is 8, we want the index of the final 8.
#
# numbers= [5, 1, 8, 3, 8, 2, 7, 8, 4]
#
# largest_number = 5
# position = 0
#
#
#
#
#
# for index, number in enumerate(numbers):
#     if largest_number<number:
#         largest_number = number
#
#
#     if number == largest_number:
#         position = index
#
#
#
# print(largest_number)
# print(position)


# numbers = [4, 2, 9, 1, 9, 5, 3, 9, 0]
#
# smallest_number = 4
# position = 0
#
#
# for index, number in enumerate(numbers, ):
#     if smallest_numbe r >number:
#         smallest_number = number

#accounts = [[1200, 300, 5000], [2000, 1000, 7000]]
accounts = [[1200, 300, 5000],[2000, 1000, 7000]]
totals = []
for account in accounts:
    total = 0

    for i in account:
        total = total + i



    totals.append(total)

if totals[0]<totals[1]:
    print('second customer is rich')
else:
    print("first customer is rich")


print(totals)


