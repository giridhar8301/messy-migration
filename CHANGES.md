# CHANGES.md

## Major Issues Identified

1. **Poor Code Organization**
   - All routes, DB models, and logic were bundled in `app.py`.
   - No separation of concerns or reusable structure.

2. **No Input Validation**
   - User input (name, email, password) was not validated.
   - Invalid emails or empty fields were accepted.

3. **Security Flaws**
   - Passwords were stored and compared in plain text.
   - No email uniqueness checks or hash-based verification.
   - Configs (like DB URI) were hardcoded.

4. **No Error Handling**
   - SQLAlchemy exceptions were not managed.
   - App crashed or returned raw exception messages.

5. **No Test Coverage**
   - No tests existed to verify user creation, login, or API stability.

---

## Refactoring Summary

### Code Structure
- Split into proper modules:
  - `app.py`: Entry point
  - `routes/`: Flask Blueprints
  - `models/`: SQLAlchemy models
  - `services/`: Business logic (DB queries)
  - `utils/`: Validators and security functions
  - `tests/`: Functional tests

### Input Validation
- Added reusable validation via `utils/validators.py`:
  - Name, email, password requirements
  - Regex email format checks

### Password Security
- Integrated `bcrypt` for hashing and verification
  - `utils/security.py` handles hashing logic
  - Passwords never stored in plaintext

### Exception Handling
- Used `try/except` and `db.session.rollback()` to prevent crashes
- All error responses return consistent JSON format

### Testing
- Setup lightweight `pytest` framework
- Added tests for:
  - Health check
  - User creation (success and duplicate email)
  - Login (success and failure)

---

## Tech & Tools Used

- **Language**: Python 3.8+
- **Framework**: Flask
- **ORM**: SQLAlchemy
- **Security**: bcrypt
- **Testing**: Pytest
- **Validation**: Regex-based + custom checks
- **Others**: SQLite (for demo), Blueprints

---

## AI Usage Disclosure

- Used **ChatGPT** to:
  - Plan refactoring steps
  - Draft validation and bcrypt logic
  - Guide test structure
  - Review architectural best practices
- Modified all AI-generated code to fit context, and added manual improvements.

---

## Trade-offs and Assumptions

- Password reset, email verification, and JWT auth were out of scope.
- Used SQLite for quick setup, but recommend PostgreSQL in production.
- Email uniqueness was not strictly enforced via model constraints (can be added).
- No pagination or filtering for `/users`.

---

## If I Had More Time...

- Add full JWT-based authentication for login
- Add Swagger/OpenAPI docs for all endpoints
- Implement pagination for `/users` and `/search`
- Add automated testing in CI/CD pipeline (e.g., GitHub Actions)
- Use environment variables with `.env` and `python-dotenv`
- Add logging and better error messages

---

## How to Run

```bash
# Install dependencies
pip install -r requirements.txt

# Initialize DB
python init_db.py

# Start server
python app.py
