print("hello! Nice to meet you , May i know your name :")
name = input()
print("hello how are you ",name)
print("How are you feeling today")
mood = input().lower()

if mood == "good":
    print("Nice to know you are having a good day")
elif mood == "bad":
    print("Yeah sometimes life gives harsh days")
else:
    print("It is hard to put words into feelings")

print("It was nice having a conversation with you",name)