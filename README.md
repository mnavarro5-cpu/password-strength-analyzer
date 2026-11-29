# Password Strength Analyzer

A short, beginner-friendly Python program that checks how strong a password is and suggests ways to make it stronger.

> Course project for National University. Author: Marcos Navarro.

## Project objectives

- Show what a simple Python program can do.
- Check a password against a few basic rules.
- Give a clear rating (Weak, Medium, or Strong) and a tip for each missing item.

## Features

The program asks you to type a password, then checks:

- Is it at least 8 characters long? (a bonus point if it is 12 or more)
- Does it have a lowercase letter, an uppercase letter, a number, and a symbol?
- Is it on a short list of common passwords, like `password` or `123456`?

It then prints a score out of 6, a rating, and a suggestion for each missing item.

## Prerequisites and dependencies

- **Python 3** is the only thing you need.
- There are no extra packages to install.

## Setup and how to run

Download or copy the project folder, then open a terminal in that folder and run:

```bash
python3 password_analyzer.py
```

Type a password and press Enter. On Windows, use `python` instead of `python3`.

### Running in VS Code

1. **File > Open Folder...** and choose the `Password Strength Analyzer` folder (or `password-strength-analyzer` if you cloned it from GitHub).
2. Open `password_analyzer.py`.
3. Click the **Run Python File** button (the triangle at the top right).
4. Type a password in the terminal at the bottom and press Enter.

### Running in PyCharm

1. **File > Open...** and choose the project folder.
2. Right-click `password_analyzer.py` and choose **Run 'password_analyzer'**.
3. Type a password in the Run window and press Enter.

## Additional information

- This is a beginner project, so the program is one short file with basic `if` statements and `for` loops. There is no test file; you can try it by typing a few passwords yourself.
- The common-password list is short and written right in the code, so it is easy to read and change.
- The program does not save your password or send it anywhere.
- The public GitHub repository (once published) is: https://github.com/mnavarro5-cpu/password-strength-analyzer

## License

This project uses the [MIT License](LICENSE).
