import hashlib
import csv


def get_greeting():
    return "Hello, World!"


def hash_string(text):
    return hashlib.sha256(text.encode()).hexdigest()


def greet_users(filename):
    with open(filename, mode='r', newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(f"{get_greeting()} {row['Name']}")


def main():
    greet_users('users.csv')


if __name__ == "__main__":
    main()
