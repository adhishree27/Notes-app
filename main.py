import hashlib
USERS_FILE = "users.txt"
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
def register_user():
    username = input("Create username: ").strip()
    password = input("Create password: ").strip()
    
    if username == "" or password == "":
        print(" Empty not allowed")
        return
    try:
        file = open(USERS_FILE, "r")
        for line in file:
            if line.split(",")[0] == username:
                print(" Username exists")
                file.close()
                return
        file.close()
    except:
        pass
    file = open(USERS_FILE, "a")
    file.write(username + "," + hash_password(password) + "\n")
    file.close()
    print(" Registered successfully")
def login_user():
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    hashed = hash_password(password)
    try:
        file = open(USERS_FILE, "r")
        for line in file:
            saved_user, saved_hash = line.strip().split(",")
            if saved_user == username and saved_hash == hashed:
                file.close()
                print(" Login successful")
                return username
        file.close()
    except:
        print(" No users found")
    print("Invalid login")
    return None
def get_notes_file(username):
    return f"notes_{username}.txt"
def load_notes(username):
    filename = get_notes_file(username)
    notes = []
    try:
        file = open(filename, "r")
        for line in file:
            notes.append(line.strip())
        file.close()
    except:
        file = open(filename, "w")
        file.close()
    return notes
def add_note(username):
    note = input("Enter note: ").strip()
    if note == "":
        print(" Note cannot be empty")
        return
    filename = get_notes_file(username)
    file = open(filename, "a")   
    file.write(note + "\n")
    file.close()
    print("Note added")
def view_notes(username):
    notes = load_notes(username)
    if len(notes) == 0:
        print("No notes found")
    else:
        print("\nYour Notes:")
        for i in range(len(notes)):
            print(i + 1, notes[i])
def save_notes(username, notes):
    filename = get_notes_file(username)
    file = open(filename, "w")
    for note in notes:
        file.write(note + "\n")
    file.close()
def delete_note(username):
    notes = load_notes(username)
    if len(notes) == 0:
        print("No notes to delete")
        return
    view_notes(username)
    try:
        num = int(input("Enter note number to delete: "))
        if 1 <= num <= len(notes):
            notes.pop(num - 1)
            save_notes(username, notes)
            print(" Deleted")
        else:
            print("Invalid number")
    except:
        print(" Enter valid number")
def edit_note(username):
    notes = load_notes(username)
    if len(notes) == 0:
        print("No notes to edit")
        return
    view_notes(username)
    try:
        num = int(input("Enter note number to edit: "))
        if 1 <= num <= len(notes):
            new_note = input("Enter new note: ").strip()
            if new_note == "":
                print(" Empty note not allowed")
                return
            notes[num - 1] = new_note
            save_notes(username, notes)
            print(" Updated")
        else:
            print(" Invalid number")
    except:
        print(" Enter valid number")
def search_notes(username):
    notes = load_notes(username)
    if len(notes) == 0:
        print("No notes")
        return
    key = input("Enter keyword: ").strip().lower()
    print("\nResults:")
    found = False
    for i in range(len(notes)):
        if key in notes[i].lower():
            print(i + 1, notes[i])
            found = True
    if not found:
        print(" No match")
def notes_dashboard(username):
    while True:
        print("\n--- NOTES MENU ---")
        print("1. Add Note")
        print("2. View Notes")
        print("3. Edit Note")
        print("4. Delete Note")
        print("5. Search Notes")
        print("6. Logout")
        ch = input("Enter your choice: ").strip()
        if ch == "1":
            add_note(username)
        elif ch == "2":
            view_notes(username)
        elif ch == "3":
            edit_note(username)
        elif ch == "4":
            delete_note(username)
        elif ch == "5":
            search_notes(username)
        elif ch == "6":
            break
        else:
            print("Invalid choice")
def main():
    while True:
        print("\n===== SECURE NOTES APP =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            register_user()
        elif choice == "2":
            user = login_user()
            if user:
                notes_dashboard(user)
        elif choice == "3":
            print("Logged Out!")
            print("Thankyou for using Secure Notes App")
            break
        else:
            print("Invalid choice")
main()



