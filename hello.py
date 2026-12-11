# hello.py - a small practice program for the GitHub repository

def greet(name):
    """Return a greeting for the given name."""
    return "Namaste, " + name + "! Welcome to my GitHub practice."


def main():
    name = input("What is your name? ")
    print(greet(name))


main()
