import secrets
import string

def validate_password_messages(pwd: str) -> list[str]:
    symbols = set("!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~")
    msgs = []
    if len(pwd) < 8:
        msgs.append("Must be at least 8 characters long.")
    if not any(c.islower() for c in pwd):
        msgs.append("Must include a lowercase letter.")
    if not any(c.isupper() for c in pwd):
        msgs.append("Must include an uppercase letter.")
    if not any(c.isdigit() for c in pwd):
        msgs.append("Must include a digit.")
    if not any(c in symbols for c in pwd):
        msgs.append("Must include a symbol.")
    return msgs

def passwordchecker(password):
    msgs = validate_password_messages(password)
    if not msgs:
        print("Password meets complexity needs. Great job!")
        return True
    else:
        print("\n".join(msgs))
        return False

alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+[]{};:',.<>/?\\|`~"
def gen_password(length=16):
    return "".join(secrets.choice(alphabet) for _ in range(length))

def main():
    print("Thanks for using this password creation tool Please wait as we generate a valid password")
    status = False
    while status != True:
        p = gen_password()
        if passwordchecker(p):
            print(p)
            break


if __name__ == "__main__":
    main()
