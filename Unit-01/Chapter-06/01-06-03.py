sentence = input()
word = input()
index = int(input())

new_sentence = sentence[:index] + " " + word + sentence[index:]

print(new_sentence)
