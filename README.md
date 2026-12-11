# BankVault - Bank Management System

A beginner-friendly Bank Management System built with **Python (OOP)**,
**JSON storage** and a **Streamlit** web interface.

## Objective
Build a complete banking workflow (create, deposit, withdraw, view,
update, delete) while practising OOP, file handling, input validation
and error handling in Python.

## Features
- Create account with validation (age 18+, 4-digit PIN, valid email)
- Auto-generated random account number
- Deposit (1 to 10000) and Withdraw with balance checks
- View account details (PIN hidden in UI)
- Update name, email and PIN
- Delete account with confirmation
- Persistent storage in data.json
- Two interfaces: terminal menu and Streamlit web app

## Tech Stack
Python 3, JSON, Streamlit

## Project Structure
- hello.py : Backend (Bank class: data, logic, JSON)
- app.py : Streamlit UI
- requirements.txt : Dependencies

## How to Run

**1. Clone the repo**

```bash
git clone https://github.com/kumarvicky90855-lgtm/bank-management-system-python.git
cd bank-management-system-python
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Run the terminal version**

```bash
python hello.py
```

**4. Run the web version**

```bash
streamlit run app.py
```

## Key Learnings / Bugs Fixed
- Fixed wrong-PIN IndexError using `if not user:` with a find_user helper
- Menu wrapped in `if __name__ == "__main__":` so import is safe
- Every method returns (success, message) so UI and logic stay separate
- Added negative-amount check in withdraw

## Limitations and Future Improvements
- PIN is stored as a plain integer (use hashing like bcrypt/hashlib next)
- Add transaction history and statements
- Replace JSON with SQLite/MySQL
- Add Student and Library management modules

## Screenshots
![Create Account](screenshots/bank_management_system.png)

## Author
Vicky Kumar | [GitHub](https://github.com/kumarvicky90855-lgtm) | [LinkedIn](linkedin.com/in/vicky-kumar-23348231b)