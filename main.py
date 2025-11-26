import hashlib


def get_greeting():
    return "Hello, World!"


def hash_string(text):
    return hashlib.sha256(text.encode()).hexdigest()


def main():
    print(hash_string(get_greeting()))


if __name__ == "__main__":
    main()
