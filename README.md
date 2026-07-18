# PyBank ATM

A command-line banking system simulation built in Python. PyBank ATM lets users register an account, log in with a PIN, and perform core banking operations (deposit, withdraw, transfer, statement view) — all while applying basic cybersecurity practices around credential storage and event logging.

## Features

- **Account registration** — phone number + PIN, with input validation (10-digit phone, 4-5 digit PIN, PIN confirmation)
- **Secure login** — PIN authentication with a 3-attempt lockout per session
- **Transactions** — withdraw, deposit, and EFT transfers between accounts, with balance checks and insufficient-funds handling
- **Transaction statements** — per-account transaction history (`transactions.txt`)
- **Event logging** — every login attempt, registration, withdrawal, deposit, and transfer is timestamped and logged (`log.txt`) for auditability
- **Unique account number generation** — random 8-digit account numbers, checked against existing accounts to avoid collisions

## Security Implementation

- **PIN hashing (SHA-256):** PINs are never stored in plaintext. Every PIN is hashed with SHA-256 (`hashlib.sha256`) before being written to the accounts file, and login compares hash-to-hash rather than storing or comparing raw PINs.
- **Standalone hashing utility (`cryptonash.py`):** a reusable `calculate_sha256()` function, kept separate from the core banking logic so hashing can be tested or reused independently.
- **Audit logging:** the `Logger` class timestamps and records security-relevant events (successful/failed logins, registrations, transfers) separately from transaction data, which supports incident review and traceability.
- **Failed login handling:** login attempts are capped at 3 per session, with each failure logged and the session terminated after repeated failures — a basic control against brute-force PIN guessing.

### Known limitations (and what I'd improve next)

This project was built to practice secure coding fundamentals, not for production use. A few deliberate trade-offs worth calling out (and things I'm working toward fixing):

- **No salting:** SHA-256 alone is fast and unsalted, which makes it vulnerable to rainbow table attacks. A production system should use a salted, slow hashing algorithm designed for passwords (e.g. `bcrypt`, `scrypt`, or `Argon2`).
- **Plaintext file storage:** account and transaction data are stored in flat `.txt` files with balances in plaintext. A real system would use an encrypted database with proper access controls.
- **No rate limiting beyond a single session:** the 3-attempt lockout resets each session rather than persisting, so it doesn't fully prevent distributed brute-force attempts.
- **No input sanitization against malformed file data:** the colon-delimited file format assumes well-formed data and could break if a phone number or PIN ever contained a `:`.

## Project Structure

```
├── main.py            # Entry point — CLI menu, registration/login flow, transaction menu
├── banksystem.py       # BankSystem class — registration, login, transfers, account file I/O
├── user.py             # User class — balance, PIN verification, withdrawals
├── transactions.py     # Transaction logging and statement viewing
├── logger.py           # Logger class — timestamped event logging
├── cryptonash.py        # Standalone SHA-256 hashing utility
```

## How to Run

```bash
python main.py
```

You'll be prompted to register a new account or log in to an existing one, then can withdraw, deposit, transfer funds, or view your statement from the main menu.

## Author

Built by Lesedi Nkhethoa as part of ongoing Python and cybersecurity fundamentals practice.
