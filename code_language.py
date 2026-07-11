# #secrate code language
import random
import string
import re

def generate_random_chars(n=3):
    """Generate n random lowercase letters."""
    return ''.join(random.choices(string.ascii_lowercase, k=n))

def encode_word(word):
    """Encode a single word according to the rules."""
    if len(word) >= 3:
        word = word[1:] + word[0]
        prefix = generate_random_chars(3)
        suffix = generate_random_chars(3)
        return prefix + word + suffix
    else:
        return word[::-1]

def decode_word(word):
    """Decode a single word according to the rules."""
    if len(word) < 3:
        return word[::-1]
    else:
        core = word[3:-3]
        return core[-1] + core[:-1]

def process_message(message, mode):
    """Encode or decode while preserving punctuation."""
    result = []
    # Split message into words and punctuation
    tokens = re.findall(r"[A-Za-z]+|[^A-Za-z\s]", message)

    for token in tokens:
        if token.isalpha():
            if mode == 'code':
                result.append(encode_word(token))
            elif mode == 'decode':
                result.append(decode_word(token))
        else:
            # Preserve punctuation or spaces
            result.append(token)

    return ''.join(result)

def main():
    choice = input("Do you want to 'code' or 'decode'? ").strip().lower()
    message = input("Enter your message: ")

    if choice not in ['code', 'decode']:
        print("Invalid choice! Please type 'code' or 'decode'.")
        return

    translated = process_message(message, choice)
    print(f"{choice.capitalize()}d message: {translated}")

if __name__ == "__main__":
    main()
