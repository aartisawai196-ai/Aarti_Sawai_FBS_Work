from Add import load_dataset
from Validate import *
from Analyse import generate_report, display_report


def menu():
    print("\n========== DATA VAULT ==========")
    print("1. Upload Dataset")
    print("2. Analyse Dataset")
    print("3. Generate Quality Report")
    print("4. Clean Dataset")
    print("5. Save Cleaned Dataset")
    print("6. Exit")


def main():

    data = None

    while True:

        menu()

        choice = input("\nEnter your choice: ")

        if choice == "1":

            file_path = input("Enter CSV file path: ")

            data = load_dataset(file_path)

        elif choice == "2":

            if data is not None:

                report = generate_report(data)
                display_report(report)

            else:
                print("Please upload dataset first!")
                
        elif choice == "3":
            print("Quality Report module coming soon!")

        elif choice == "4":
            print("Data Cleaning module coming soon!")

        elif choice == "5":
            print("Save module coming soon!")

        elif choice == "6":
            print("Thank you for using Data Vault!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()