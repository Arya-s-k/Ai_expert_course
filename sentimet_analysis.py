import colorama
from colorama import Fore,Style
from textblob import TextBlob

colorama.init()

print(f"{Fore.CYAN}Welcome to sentiment spy {Style.RESET_ALL}")

user_name = input(f"Please enter your name:").strip()

if not user_name:
    user_name = "Mystery agent"
    
converstaion_history = []

print("hello agent ",user_name)
print("type a sentence and i will analyse the sentiment")


print(

f"Type {Fore.YELLOW}'reset'{Fore.CYAN}, {Fore.YELLOW}'history'{Fore.CYAN}, "

f"or {Fore.YELLOW}'exit'{Fore.CYAN} to quit.{Style.RESET_ALL}\n"

)

while True:
    user_input = input(f"{Fore.GREEN}>>{Style.RESET_ALL}").strip()
    
    if not user_input:
        print("enter valid statement,command")
    
    if user_input.lower() == "exit":
        print("Farewell Agent")
        
    if user_input.lower() == "reset":
        converstaion_history.clear()
        print("history cleared")
        
    elif user_input.lower() == "history":
        if not converstaion_history:
            print("No conversation history yet")
        else:
            print("Conversation history",converstaion_history)
            for text,polarity,sentiment in converstaion_history:
                print(f"- \"{text}\" → {sentiment} ({polarity})")
        continue
    
    blob = TextBlob(user_input)
    polarity = blob
            