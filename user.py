
class User:
    """Manages user profile information."""

    def __init__(self, name="", age=0, email="", phone=""):
        self.name = name
        self.age = age
        self.email = email
        self.phone = phone

    def create_profile(self):
        self.name = input("Enter your name: ").strip()

        if not self.name:
            raise ValueError("Name cannot be empty.")

        self.age = int(input("Enter your age: "))

        if self.age <= 0:
            raise ValueError("Age must be positive.")

        self.email = input("Enter email: ").strip()
        self.phone = input("Enter phone number: ").strip()

        print("User profile created successfully!")

    def display_profile(self):
        print("\n========== USER PROFILE ==========")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Email:", self.email)
        print("Phone:", self.phone)

    def update_profile(self):
        print("1. Update Name")
        print("2. Update Email")
        print("3. Update Phone")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Enter new name: ").strip()
            if name:
                self.name = name

        elif choice == "2":
            self.email = input("Enter new email: ").strip()

        elif choice == "3":
            self.phone = input("Enter new phone: ").strip()

        else:
            print("Invalid choice.")
            return

        print("Profile updated successfully!")
