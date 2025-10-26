"""
============================================
LIBRARY MANAGEMENT SYSTEM - MAIN PROGRAM
Class 12 Computer Science Project
============================================
A complete library management system with:
- Book management (Add, View, Search, Delete)
- Issue and Return books
- Activity logging
- MySQL database integration
============================================
"""

import os
import sys
from functions import (
    add_book,
    view_books,
    search_book,
    issue_book,
    return_book,
    delete_book,
    view_issued_books,
    view_logs,
    log_action
)
from db_connect import test_connection


def clear_screen():
    """
    Clears the console screen for better UI presentation.
    Works on both Windows and Unix-based systems.
    """
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header():
    """
    Displays the main header/banner of the application.
    """
    print("\n" + "=" * 60)
    print(" " * 15 + "📚 LIBRARY MANAGEMENT SYSTEM 📚")
    print(" " * 12 + "Class 12 Computer Science Project")
    print("=" * 60)


def print_menu():
    """
    Displays the main menu with all available options.
    """
    print("\n┌─────────────────── MAIN MENU ───────────────────┐")
    print("│                                                  │")
    print("│  1. 📚 Add New Book                              │")
    print("│  2. 📖 View All Books                            │")
    print("│  3. 🔍 Search Book                               │")
    print("│  4. 📤 Issue Book                                │")
    print("│  5. 📥 Return Book                               │")
    print("│  6. 🗑️  Delete Book                              │")
    print("│  7. 📋 View Issued Books                         │")
    print("│  8. 📜 View Activity Log                         │")
    print("│  9. 🔧 Test Database Connection                  │")
    print("│  0. 🚪 Exit                                       │")
    print("│                                                  │")
    print("└──────────────────────────────────────────────────┘")


def get_user_choice():
    """
    Gets and validates user's menu choice.

    Returns:
        str: User's choice (0-9)
    """
    while True:
        choice = input("\n👉 Enter your choice (0-9): ").strip()

        if choice in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']:
            return choice
        else:
            print("❌ Invalid choice! Please enter a number between 0 and 9.")


def pause():
    """
    Pauses execution until user presses Enter.
    Useful for keeping results visible before clearing screen.
    """
    input("\nPress Enter to continue...")


def run_library_system():
    """
    Main function that runs the library management system.
    Displays menu, handles user input, and calls appropriate functions.
    """
    # Clear screen and show welcome message
    clear_screen()
    print_header()
    print("\n✨ Welcome to the Library Management System!")
    print("   Managing books made easy...\n")

    # Test database connection on startup
    print("🔄 Testing database connection...")
    if not test_connection():
        print("\n⚠️  Warning: Database connection failed!")
        print("   The system may not work properly.")
        print("   Please check your database settings in db_connect.py\n")
        pause()

    # Log system start
    log_action("System started")

    # Main program loop
    while True:
        try:
            # Display menu
            print_header()
            print_menu()

            # Get user choice
            choice = get_user_choice()

            # Process user choice
            if choice == '1':
                add_book()
                pause()

            elif choice == '2':
                view_books()
                pause()

            elif choice == '3':
                search_book()
                pause()

            elif choice == '4':
                issue_book()
                pause()

            elif choice == '5':
                return_book()
                pause()

            elif choice == '6':
                delete_book()
                pause()

            elif choice == '7':
                view_issued_books()
                pause()

            elif choice == '8':
                view_logs()
                pause()

            elif choice == '9':
                test_connection()
                pause()

            elif choice == '0':
                # Exit the system
                print("\n" + "=" * 60)
                print("👋 Thank you for using Library Management System!")
                print("   Goodbye!")
                print("=" * 60 + "\n")

                # Log system exit
                log_action("System exited")
                sys.exit(0)

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n\n⚠️  Program interrupted by user.")
            print("👋 Goodbye!\n")
            log_action("System interrupted by user")
            sys.exit(0)

        except Exception as e:
            # Handle any unexpected errors
            print(f"\n❌ An unexpected error occurred: {e}")
            print("   Please try again or contact support.\n")
            pause()


# ============================================
# PROGRAM ENTRY POINT
# ============================================

if __name__ == "__main__":
    """
    This block runs only when the script is executed directly
    (not when imported as a module).
    """
    try:
        run_library_system()
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        print("   The program will now exit.\n")
        sys.exit(1)
