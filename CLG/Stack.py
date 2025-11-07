
class TextEditor:
    def __init__(self):
        self.document = ""
        self.undo_stack = []
        self.redo_stack = []

    def mke_chng(self, change):
        self.undo_stack.append(self.document)
        self.document += change
        self.redo_stack.clear()   # Clear redo history after new change
        print("\nChange is Done!!!")
        self.display_state()

    def undo_action(self):
        if self.undo_stack:
            self.redo_stack.append(self.document)
            self.document = self.undo_stack.pop()
            print("\nUndo Performed!!!")
        else:
            print("\nNo More Action TO Do!*!") 
        self.display_state()

    def redo_action(self):
        if self.redo_stack:
            self.undo_stack.append(self.document)
            self.document = self.redo_stack.pop()
            print("\nRedo Performed!!!")
        else:
            print("\nNo More Action TO Do!*!") 
        self.display_state()

    def display_state(self):
        print("Current Document is:- '" + self.document + "'")

    def menu(self):
        while True:
            print("\n----------MENU---------")
            print("1. Make a change")
            print("2. Undo")
            print("3. Redo")
            print("4. Display Document")
            print("5. EXIT!!!")

            choice = int(input("Enter your Choice:- "))

            if choice == 1:
                change = input("Enter the Text to edit:- ")
                self.mke_chng(change)
            elif choice == 2:
                self.undo_action()
            elif choice == 3:
                self.redo_action()
            elif choice == 4:
                self.display_state()
            elif choice == 5:
                print("!!!EXIT!!!")
                break


# Run the program
obj = TextEditor()
obj.menu()

