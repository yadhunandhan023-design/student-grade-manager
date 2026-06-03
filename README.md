# 📚 Student Grade Manager

A Python-based file handling project that manages student grades using text files. Built using Python's built-in `os` and `datetime` libraries.

---

## 📋 Table of Contents
- [About](#about)
- [Features](#features)
- [How It Works](#how-it-works)
- [Installation](#installation)
- [Usage](#usage)
- [Example Output](#example-output)
- [Technologies Used](#technologies-used)
- [What I Learned](#what-i-learned)
- [Author](#author)

---

## 📖 About

A command-line Student Grade Manager that stores, retrieves, and manages student records using file handling. All data is saved to a text file so records persist even after the program closes.

This project was built as part of my Python and cybersecurity learning journey, targeting internship roles at companies like CrowdStrike, Palo Alto Networks, and Microsoft Security.

---

## ✨ Features

- Add students with grades and automatic timestamps
- View all student records in a formatted table
- Calculate average grade across all students
- Search for a specific student by name
- Delete a student record
- Input validation — only accepts valid grades (0-100)
- Skips empty lines to prevent crashes
- Data persists in a text file between sessions

---

## ⚙️ How It Works

```
1. User selects an option from the menu
2. Data is read from / written to students.txt
3. Each record is stored as: name,grade,date
4. Program validates input before saving
5. Records persist even after program closes
```

---

## 🛠️ Installation

**Requirements:**
- Python 3.x
- No external libraries needed (uses built-in os, datetime)

**Clone the repository:**
```bash
git clone https://github.com/yadhunandhan023-design/student-grade-manager.git
cd student-grade-manager
```

---

## 🚀 Usage

```bash
python grade_manager.py
```

**Main Menu:**
```
================================
📚 Student Grade Manager
================================
1. Add Student
2. View All Students
3. Average Grade
4. Search Student
5. Delete Student
6. Exit
================================
```

---

## 📊 Example Output

```
Enter choice: 1
Enter student name: Yadhunandhan
Enter grade (0-100): 85
✅ Added: Yadhunandhan with grade 85

Enter choice: 2

📋 All Students:
-----------------------------------
👤 Yadhunandhan   Grade: 85    Date: 2026-06-03
👤 Arjun          Grade: 92    Date: 2026-06-03
👤 Priya          Grade: 78    Date: 2026-06-03
👤 Karthik        Grade: 95    Date: 2026-06-03
👤 Divya          Grade: 88    Date: 2026-06-03
-----------------------------------

Enter choice: 3
📊 Average Grade: 87.60
📊 Total Students: 5

Enter choice: 4
Enter name to search: Priya
✅ Found!
👤 Name  : Priya
📝 Grade : 78
📅 Date  : 2026-06-03

Enter choice: 5
Enter name to delete: Karthik
🗑️ Deleted: Karthik

Enter choice: 6
👋 Goodbye!
```

---

## 📁 Project Structure

```
student-grade-manager/
├── grade_manager.py    ← main program
├── students.txt        ← auto-generated data file
└── README.md           ← documentation
```

---

## 💻 Technologies Used

- **Language:** Python 3
- **Libraries:** os, datetime
- **Concepts:** File handling, functions, loops, dictionaries, input validation, error handling

---

## 📚 What I Learned

- Reading and writing to text files using Python
- Persisting data between program sessions
- Input validation to prevent crashes
- Parsing structured data from text files
- Building interactive command-line menus
- Handling edge cases like empty lines and invalid input

---

## 👨‍💻 Author

**Yadhunandhan**
- GitHub: [@yadhunandhan023-design](https://github.com/yadhunandhan023-design)
- Learning cybersecurity to pursue internships at top security companies like CrowdStrike, Palo Alto Networks, and Microsoft Security

---

⭐ Star this repo if you found it useful!
