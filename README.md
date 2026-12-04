# Automating with Python

## Project: Update a File Through a Python Algorithm

### Project Overview
This project was completed as part of the **Google Cybersecurity Professional Certificate**.

The objective was to use Python to automate the process of updating an organization's IP address allow list by removing IP addresses that are no longer authorized to access the network.

### Project Objectives
- Read IP addresses from a text file.
- Identify IP addresses that are no longer authorized.
- Remove unauthorized IP addresses from the allow list.
- Update the original file with the modified list.

### Tools and Technologies
- Python 3
- Visual Studio Code (VS Code)
- GitHub

### How It Works
The Python algorithm performs the following operations:

1. Specifies the file containing the allowed IP addresses.
2. Creates a list of IP addresses that should be removed.
3. Opens and reads the file using Python's `with` statement.
4. Uses `split()` to convert the file contents into a list.
5. Uses a `for` loop and conditional statement to identify and remove unwanted IP addresses.
6. Uses `join()` to convert the updated list back into a string.
7. Opens the file in write mode and saves the updated contents.

### Python Concepts Applied
- Variables and lists
- File handling
- `with` statements
- `for` loops
- Conditional statements (`if`)
- List methods (`remove()`)
- String methods (`split()` and `join()`)

### Key Learning Outcomes
Through this project, I gained practical experience in:

- Using Python to automate repetitive tasks.
- Reading and modifying files with Python.
- Working with lists and strings.
- Understanding how automation supports cybersecurity operations.
- Applying Python to access control management.

### Conclusion
This project demonstrates how Python can be used to automate security-related tasks and help organizations maintain accurate access control lists.

**Learning Path:** Google Cybersecurity Professional Certificate

**Project Category:** Python Automation | Cybersecurity
