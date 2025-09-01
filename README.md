# Flask RCE Demo

This is a simple demonstration app that contrasts **insecure vs. secure command execution** in a Flask web application.  
It’s designed as an educational proof-of-concept to highlight the risks of Remote Code Execution (RCE) and the importance of secure coding practices.

---

## 🔴 Red Team (Insecure)
The `/run` route directly concatenates user input into an OS command via `os.system`.  
This is **intentionally unsafe** and demonstrates how attackers can inject arbitrary commands.

Example:
```
/run?cmd=hello
```

---

## 🔵 Blue Team (Secure)
The `/safe` route uses `subprocess.run` with argument lists, preventing command injection.  
This is the recommended secure approach.

Example:
```
/safe?cmd=hello
```

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/ClumsyLulz/Flask_RCE_Demo.git
cd Flask_RCE_Demo
```

### 2. Install Dependencies
Make sure you’re using Python 3.8+.

```bash
pip install -r requirements.txt
```

### 3. Run the App
```bash
python app.py
```

By default, it runs on:
```
http://0.0.0.0:5000
```

---

## 📂 Project Structure
```
Flask_RCE_Demo/
│
├── app.py            # Main Flask application
├── requirements.txt  # Dependencies
└── README.md         # Project overview
```

---

## ⚠️ Disclaimer
This project is for **educational and demonstration purposes only**.  
Do **not** deploy this application to production environments.  
The insecure `/run` endpoint is intentionally vulnerable to highlight poor coding practices.

---

## ✨ Credits
Created by **ClumsyLulz** for security awareness and Red Team vs. Blue Team training.
