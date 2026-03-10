import string
import secrets
import re
import time


print("""
░█▀█░█▀█░█▀▀░█▀▀░░░░░█▀▀░█░█░█▀█░█▀▄░█▀▄░▀█▀░█▀█░█▀█
░█▀▀░█▀█░▀▀█░▀▀█░░░░░█░█░█░█░█▀█░█▀▄░█░█░░█░░█▀█░█░█
░▀░░░▀░▀░▀▀▀░▀▀▀░▀▀▀░▀▀▀░▀▀▀░▀░▀░▀░▀░▀▀░░▀▀▀░▀░▀░▀░▀
                                                    
                                                    
                                                    """)

print("           PASS GUARDIAN v1.0")
print(" Generate • Analyze • Strengthen Passwords")
print("--------------------------------------------------\n")

print("\n=====================================")
print("   CYBER PASSWORD SECURITY TOOL")
print("=====================================")

print("\n[1] Generate Secure Password")
print("[2] Check Password Strength")

choice = input("\n[INPUT] Select option: ")

# -------------------------------
# PASSWORD GENERATOR
# -------------------------------
if choice == "1":

    print("\n[+] Initializing Secure Password Generator...\n")

    while True:
        try:
            pwd_length = int(input("[INPUT] Enter password length: "))
            if pwd_length < 4:
                print("[WARN] Password must be at least 4 characters.")
            else:
                break
        except ValueError:
            print("[ERROR] Enter a valid number.")

    print("\n[CONFIG] Select character sets")

    wants_upper = input("[?] Include Uppercase (A-Z)? [y/n]: ").lower() == 'y'
    wants_lower = input("[?] Include Lowercase (a-z)? [y/n]: ").lower() == 'y'
    wants_numbers = input("[?] Include Numbers (0-9)? [y/n]: ").lower() == 'y'
    wants_symbols = input("[?] Include Symbols (!@#$)? [y/n]: ").lower() == 'y'

    bucket_of_chars = ""
    guaranteed_chars = []

    if wants_upper:
        bucket_of_chars += string.ascii_uppercase
        guaranteed_chars.append(secrets.choice(string.ascii_uppercase))

    if wants_lower:
        bucket_of_chars += string.ascii_lowercase
        guaranteed_chars.append(secrets.choice(string.ascii_lowercase))

    if wants_numbers:
        bucket_of_chars += string.digits
        guaranteed_chars.append(secrets.choice(string.digits))

    if wants_symbols:
        bucket_of_chars += string.punctuation
        guaranteed_chars.append(secrets.choice(string.punctuation))

    if bucket_of_chars == "":
        print("\n[FAIL] No character sets selected. Exiting.")
        exit()

    print("\n[+] Generating secure password...")
    time.sleep(1)

    remaining = pwd_length - len(guaranteed_chars)

    random_chars = []
    for _ in range(remaining):
        random_chars.append(secrets.choice(bucket_of_chars))

    final_password_list = guaranteed_chars + random_chars
    secrets.SystemRandom().shuffle(final_password_list)

    final_password = "".join(final_password_list)

    print("\n==============================")
    print("[SUCCESS] Password Generated")
    print("==============================")
    print(f"[PASSWORD] {final_password}")
    print("==============================")

# -------------------------------
# PASSWORD STRENGTH CHECKER
# -------------------------------
elif choice == "2":

    password = input("\n[INPUT] Enter password to analyze: ")

    score = 0

    if len(password) >= 12:
        score += 1

    if re.search("[A-Z]", password):
        score += 1

    if re.search("[a-z]", password):
        score += 1

    if re.search("[0-9]", password):
        score += 1

    if re.search("[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    print("\n[+] Analyzing password strength...\n")
    time.sleep(1)

    if score <= 2:
        print("[RESULT] Password Strength: WEAK ")

        print("\n[!] Password is insecure.")
        print("[+] Generating a stronger password recommendation...\n")

    elif score == 3 or score == 4:
        print("[RESULT] Password Strength: MEDIUM ")

        print("\n[!] Password could be stronger.")
        print("[+] Recommended stronger password:\n")

    else:
        print("[RESULT] Password Strength: STRONG ")
        print("[INFO] This password meets strong security standards.")
        exit()

    # Only runs for WEAK or MEDIUM
    strong_chars = (
        string.ascii_uppercase +
        string.ascii_lowercase +
        string.digits +
        string.punctuation
    )

    suggested_password = ''.join(secrets.choice(strong_chars) for _ in range(16))

    print("==============================")
    print("[SUGGESTED PASSWORD]")
    print(suggested_password)
    print("==============================")