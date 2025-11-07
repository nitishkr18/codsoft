# Secure Password Generator (CLI)

import secrets
import string

def generate_password(length=12, use_upper=True, use_lower=True, use_digits=True, use_symbols=True):
    if length < 1:
        raise ValueError("Length must be at least 1")

    pools = []
    if use_upper:
        pools.append(string.ascii_uppercase)
    if use_lower:
        pools.append(string.ascii_lowercase)
    if use_digits:
        pools.append(string.digits)
    if use_symbols:
        # common printable symbols (you can modify to suit allowed characters)
        pools.append("!@#$%^&*()-_=+[]{};:,.<>?/|\\`~")

    if not pools:
        raise ValueError("At least one character type must be selected")

    # Ensure at least one character from each selected pool
    password_chars = [secrets.choice(pool) for pool in pools]

    # If length is less than the number of selected pools, trim the guaranteed chars
    if length < len(password_chars):
        password_chars = password_chars[:length]

    # Fill the remaining length with random choices from the combined pool
    combined = "".join(pools)
    remaining = length - len(password_chars)
    password_chars += [secrets.choice(combined) for _ in range(remaining)]

    # Shuffle the result to avoid predictable positions
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def prompt_bool(prompt, default=True):
    ans = input(f"{prompt} [{'Y' if default else 'y'}/{'n' if default else 'N'}]: ").strip().lower()
    if ans == "":
        return default
    return ans[0] == 'y'

def main():
    print("Secure Password Generator")
    try:
        length = int(input("Enter password length (e.g., 12): ").strip())
    except ValueError:
        print("Invalid length. Using default 12.")
        length = 12

    use_upper = prompt_bool("Include UPPERCASE letters?", True)
    use_lower = prompt_bool("Include lowercase letters?", True)
    use_digits = prompt_bool("Include digits?", True)
    use_symbols = prompt_bool("Include symbols (e.g., @,#,$)?", True)

    try:
        pwd = generate_password(length, use_upper, use_lower, use_digits, use_symbols)
        print("\nGenerated password:\n" + pwd)
    except ValueError as e:
        print("Error:", e)


if __name__== "_main_":
    main()