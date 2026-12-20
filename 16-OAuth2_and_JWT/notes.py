"""
OAuth2 + jwt + password hasing => we will build production level security wise Authentication.

Authentication + jwt => thoda kam secure hote hai but OAuth2 + jwt + password hasing ye fully secure hote hai.

- OAuth2: An authorization framework used to provide secure access to protected resources.

- we need three lib to install
uv add "python-jose[cryptography]" "passlib[bcrypt]" python-multipart

Their purpose:
1. python-jose → Create and verify JWT tokens.
2. passlib[bcrypt] → Hash and verify passwords.
3. python-multipart → Handle form data (used by OAuth2PasswordRequestForm).

""" 