def emoji_converter(message):
    words=message.split(" ")
    emojis ={
        "happy":"😄",
        "sad":"😔",
        "love":"❤️",
        "angry":"😡",
        "wow":"😳",
        "ok":"👌",
        "yes":"👍",
        "no":"👎",
        "python":"🐍"
    }
    output="" 
    for word in words:
        output+=emojis.get(word.lower(),word) + " "
    return output

#taking user input
message = input("enter your message:")
print(emoji_converter(message))
