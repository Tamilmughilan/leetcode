import os

def list_files():
    for file in os.listdir('.'):
        print(file)

def print_working_directory():
    print(os.getcwd())

def read_file(filename):
    try:
        with open(filename, 'r') as file:
            print(file.read())
    except FileNotFoundError:
        print(f"File {filename} not found.")

def main():
    while True:
        command = input("Enter command (ls, pwd, cat <filename>, exit): ")

        if command == 'ls':
            list_files()
        elif command == 'pwd':
            print_working_directory()
        elif command.startswith('cat '):
            _, filename = command.split(maxsplit=1)
            read_file(filename)
        elif command == 'exit':
            break
        else:
            print("Unknown command")

if __name__ == "__main__":
    main()
