import re ,random 
from colorama import Fore, init

init(autoreset=True)

destination = {
    "beaches":["Bali","Phuket","Maldives"],
    "mountains":["Swiss Alps","Rocky Mountains","Himalayas"],
    "cities":["Tokyo","Paris","New York"]
    
}

jokes = [
    "Why did the soccer player take so long to eat dinner? Because he thought he couldn't use his hands",
    "Why did the drum go to bed? It was beat.",
    "What do you call a short psychic who escaped from prison? A small medium at large"
]

def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def recommend():
    print(Fore.CYAN+"TravelBot: Beaches , mountains or cities")
    preference = input(Fore.YELLOW +"You:")
    preference = normalize_input(preference)
    
    if preference in destination :
        suggestion = random.choice(destination[preference])
        print(Fore.GREEN + f"TravelBot: How About{suggestion}?")
        print(Fore.CYAN + "TravelBot:Do you like it? (yes/no)")
        answer = input(Fore.YELLOW + "You:").lower()
        
        