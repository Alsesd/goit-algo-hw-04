def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."

def change_contact(args, contacts):
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return "Contact updated."
    else:
        return "Contact not found."
    
def name_contact(args, contacts):
    name = args[0]
    if name in contacts:
        return f'{name}: {contacts[name]}'
    else:
        return "Contact not found."
    
def list_contacts(contacts):
    if contacts:
        return '\n'.join(f'{name}: {phone}' for name, phone in contacts.items())
    else:
        return "No contacts found."
    
def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        match command:
            case "close" | "exit":
                print("Good bye!")
                break
            case "hello":
                print("How can I help you?")
            case "add":
                print(add_contact(args, contacts))
            case 'all':
                print(list_contacts(contacts))
            case "change":
                print(change_contact(args, contacts))
            case "phone":
                print(name_contact(args, contacts))
            case _:
                print("Invalid command.")

if __name__ == "__main__":
    main()
