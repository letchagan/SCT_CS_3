
# 🔐 Password Strength Checker – Cybersecurity Internship (Task 3)

This is a simple yet powerful **Password Strength Checker** built using **Python (Flask)** and HTML. Developed as **Task 3** of my **Cybersecurity Internship**, the tool evaluates password strength based on industry-standard rules and gives instant feedback.

---

## ✅ Features

- Evaluates passwords based on:
  - Length (>= 8 characters)
  - Presence of uppercase letters
  - Presence of lowercase letters
  - Inclusion of digits
  - Use of special characters
- Real-time strength result: **Weak**, **Medium**, or **Strong**
- Visual feedback with a color-coded display
- Detailed checklist showing which rules passed/failed
- Simple and clean web interface

---

## 💻 Technologies Used

- Python 3
- Flask
- HTML/CSS (Jinja templating)

---

## 📁 Project Structure

```
password-strength-checker/
├── app.py
└── templates/
    └── index.html
```

---

## ▶️ How to Run the App

1. Install Flask (if not already):
```bash
pip install flask
```

2. Run the Flask app:
```bash
python app.py
```

3. Open your browser and go to:
```
http://127.0.0.1:5000/
```

---

## 🧪 Example Use

Enter any password like:

- `hello123` → Weak
- `Hello123` → Medium
- `Hello@123!` → Strong ✅

You’ll see a checklist and colored strength feedback.

---

## 🙋 Developed By

**Letchagan A**  
Cybersecurity Intern  
[GitHub](https://github.com/letchagan)

---

## 📜 License

This project is open-source under the MIT License.
