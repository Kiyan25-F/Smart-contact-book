📇 Smart Contact Book (CLI)

A robust, lightweight Command-Line Interface (CLI) application built with Python to manage personal contacts efficiently. This project focuses on data persistence using JSON and implementing rigorous input validation to ensure data integrity.
✨ Features

    📂 Persistent Storage: All contact data is securely saved and loaded from a contacts.json file, ensuring your information is never lost.
    ➕ Add Contacts: Easily add new contacts with details including Name, Last Name, Phone Number, Email, and City.
    🔍 Advanced Search:
    Search by Name: Find contacts using partial name matches (case-insensitive).
    Search by Phone: Quickly locate contacts using their phone numbers.
    📋 View All: Display all stored contacts in a clean, organized format.
    🗑️ Smart Removal: Remove contacts safely with a confirmation prompt to prevent accidental deletions.
    🛡️ Robust Input Validation: Implements strict validation for phone numbers (handling + and - symbols) and email formats to maintain a clean database.
    ⏳ User-Centric UX: Features intentional pacing (delays) to ensure the user has enough time to read messages and interact with the menu.

🛠️ Tech Stack

    Language: Python 3.x
    Libraries used:
    json: For data serialization and storage.
    os: For file system management.
    datetime: For tracking contact creation dates.
    time: For managing CLI interaction pacing.

🚀 Installation & Setup
Prerequisites

Make sure you have Python 3.x installed on your system. You can check your version by running:

python --version


📥 Download & Installation

    Clone the repository: git clone https://github.com/Kiyan25-F/smart-contact-book.git
    Navigate to the project directory:
    cd smart-contact-book

🏃 How to Run

Simply run the main Python script using the following command:

python Smart contact book.py


📝 Project Implementation Details

This project was developed as part of my journey to master Python fundamentals. Key concepts implemented include:

    Data structures (Lists & Dictionaries).
    File I/O operations.
    Exception handling and input sanitization.
    Complexity management in CLI loops.


