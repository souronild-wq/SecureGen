# SecureGen 2.0
### Smart Password Generator & Digital Security Toolkit

SecureGen is a Python-based desktop application designed to help users create strong passwords and improve their digital security.

## Features

- **Password Generator:** Generate secure random passwords using uppercase letters, lowercase letters, numbers, and symbols.
- **Password Strength Analyzer:** Evaluate password strength and provide improvement suggestions.
- **Password Breach Checker:** Check whether a password appears in known data breaches using the Have I Been Pwned Pwned Passwords API.
- **Security Advisor:** Provide rule-based security recommendations.
- **Phishing URL Detector:** Identify suspicious URL patterns and estimate phishing risk.
- **Desktop GUI:** Simple and user-friendly interface built with Tkinter.
- **Windows EXE:** Run the application without manually launching Python.

## Technologies Used

- Python
- Tkinter
- Requests
- PyInstaller
- Have I Been Pwned API

## Project Structure

```text
SecureGen/
├── app.py
├── strength_analyzer.py
├── breach_checker.py
├── ai_advisor.py
├── phishing_detector.py
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd SecureGen
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

## Running the Windows EXE

Download `SecureGen.exe` from the project's Releases section and double-click it to launch the application.

## Security and Privacy

- Password generation uses Python's secure random number generation.
- The breach checker uses the Pwned Passwords range API.
- The breach checker sends only the first five characters of the password's SHA-1 hash to the API, not the original password.
- The application does not store passwords in a password vault.
- The security advisor uses predefined rules and is not a machine-learning AI system.
- The phishing detector uses basic URL heuristics. A low-risk result does not guarantee that a website is safe.

## Future Enhancements

- More advanced password analysis.
- Improved phishing detection using domain reputation services.
- Password expiration reminders.
- Multi-factor authentication education.
- Improved user interface and accessibility.
- Secure password storage using a proper password manager architecture.

## Author

Souronil Das

## Disclaimer

SecureGen is an educational cybersecurity project. It provides basic security checks and should not replace professional security tools or a trusted password manager.
