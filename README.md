# Smart File Organizer (Python Automation Tool)

## Problem
Downloads folders become messy and unorganized, making it difficult to find files quickly.

## Solution
This Python script automatically organizes files into categories such as Images, Documents, Videos, Audio, and Archives based on file extensions.

## Features
- Automatically scans a folder
- Detects file types using extensions
- Sorts files into categorized folders
- Creates folders automatically if they don’t exist
- Safe Mode to test without moving files
- Error handling for file operations

## Tech Stack
- Python
- OS Module
- Shutil Module

## How It Works
1. Scans the target folder
2. Reads each file extension
3. Matches extension with predefined categories
4. Moves file to correct folder

## How to Run
```bash
python main.py