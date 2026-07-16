"""
# Task 04: Basic Keylogger Program
Developed as part of the SkillCraft Technology Cybersecurity Internship.

## Description
This program runs in the background, monitors keystrokes from the keyboard, and records them into a local log file named log.txt. 

The primary focus of this task is to understand input-logging mechanics, string cleaning (formatting spaces and enters), and safe file handling in Python.

## Features
* Global Input Listening: Captures keystrokes even when the window is minimized.
* Smart Data Cleaning: Converts raw key objects into human-readable text. It replaces space keys with blank spaces, enter keys with line breaks, and strips away quotation marks.
* Safe Resource Handling: Uses Python's with open() structure to prevent memory leaks or file corruption.

## Prerequisites & Installation
This project requires Python 3 and the pynput library. Install it using your terminal:

pip install pynput

## How to Run the Project
1. Open your terminal and navigate to your project folder.
2. Run the script: python keylogger.py
3. Open any other app (like a web browser) and type a sentence.
4. Check your project folder; a new file named log.txt will appear.
5. To stop the program, press Ctrl + C in your terminal.

