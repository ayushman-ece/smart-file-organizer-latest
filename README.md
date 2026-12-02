# 📁 Smart File Organizer

## 📌 Project Overview
A Python command-line tool that automatically organizes files into categorized folders based on their file extensions.

## 🎯 Objectives
- Automate file organization.
- Reduce manual file sorting.
- Categorize files by type.
- Prevent accidental filename overwrites.

## ✨ Features
- Automatic file categorization
- Recursive-free folder organization
- Custom file categories
- Duplicate filename handling
- Dry-run preview mode
- Organization summary

## ⚙️ Workflow
1. Select a folder.
2. Scan its files.
3. Identify file extensions.
4. Determine the appropriate category.
5. Create category folders.
6. Move files safely.
7. Display the summary.

## 🛠️ Technologies Used
- Python
- pathlib
- shutil
- argparse
- collections

## 📂 Project Structure

```text
smart-file-organizer/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation

```bash
git clone https://github.com/ayushman-ece/smart-file-organizer.git
cd smart-file-organizer
```

No external dependencies required.

## ▶️ Usage

Preview organization:

```bash
python main.py test_files --dry-run
```

Organize files:

```bash
python main.py test_files
```

## 🧠 Key Concepts Learned
- File handling
- File extensions
- Directory management
- File movement using shutil
- Command-line arguments
- Dictionaries and lists
- Exception handling
- Duplicate filename management

## ⚠️ Limitations
- Only organizes files in the selected folder's top level.
- Categories are predefined.
- Does not automatically restore moved files.

## 🔮 Future Improvements
- Add custom categories.
- Add file restoration.
- Support recursive organization.
- Add graphical interface.
- Add scheduled automatic organization.

## 👨‍💻 Author
**Ayushman Tiwari**

GitHub: [ayushman-ece](https://github.com/ayushman-ece)