leet_dict = {
    'A': '4', 'B': '8', 'C': '<', 'D': '|)',
    'E': '3', 'F': '|=', 'G': '(+', 'H': '|-|',
    'I': '1', 'J': ']', 'K': '|<', 'L': '|_',
    'M': r'|\/|', 'N': r'|\|', 'O': '0', 'P': '|>',
    'Q': '0_', 'R': '|2', 'S': '5', 'T': '7',
    'U': r'|_|', 'V': r'\/', 'W': r'\/\/', 'X': '><',
    'Y': '`/', 'Z': '2',
    ' ': '/', '0': '0', '1': '1', '2': '2',
    '3': '3', '4': '4', '5': '5', '6': '6', '7': '7', '8': '8', '9': '9'
}

reverse_leet_dict = {v: k for k, v in leet_dict.items()}

def text_to_leet(text):
    result = ''
    for char in text.upper():  # convert input to uppercase
        if char in leet_dict:
            result += leet_dict[char] + ' '
    return result

def leet_to_text(leet):
    result = ''
    words = leet.split(' ')
    for code in words:
        if code in reverse_leet_dict:
            result += reverse_leet_dict[code]
        else:
            result += '?'  # unknown character
    return result

while True:
    print("Choose an option:")
    print("1. ABC to leet")
    print("2. leet to ABC")
    print("3. Exit")

    choice = input("Enter choice (1/2/3): ")

    if choice == '1':
        text = input("Enter text: ")
        print("Leet Speak:", text_to_leet(text))

    elif choice == '2':
        leet = input("Enter Leet Speak (space between letters): ")
        print("Text:", leet_to_text(leet))

    elif choice == '3':
        print("Exiting program... ")
        break

    else:
        print("Invalid choice, try again")