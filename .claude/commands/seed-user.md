---
description: Create and insert one realistic dummy Indian user into the database
allowed-tools: Read, Bash(python :*)
---

### Task: Create a Single Dummy User

First, read `database/db.py` carefully to understand:

- The `users` table schema, including column names, data types and constraints.
- The `get_db()` helper function and how database connections are managed.
- The existing database insertion and transaction patterns.

Do not assume column names or modify the existing database schema.

### Requirements

Write and execute a Python script using the existing database configuration and `get_db()` helper.

The script must perform the following steps:

**1. Generate a Realistic Indian User**

Generate one random Indian user using realistic first and last names from different Indian regions.

- **Name:** A realistic Indian first name and surname.
- **Email:** Generate an email based on the user's name, followed by a random 2-3 digit number.

  Example: `rahul.sharma91@gmail.com`

- **Password:** Use `password123` as the plain-text password, but store only its hash using Werkzeug's `generate_password_hash()`.
- **Created At:** Use the current datetime in the format expected by the database schema.

**2. Ensure Email Uniqueness**

Before insertion:

- Check whether the generated email already exists in the `users` table.
- If it exists, generate a new random numeric suffix and check again.
- Repeat until a unique email address is generated.
- Do not create duplicate users or overwrite existing records.

**3. Insert the User**

- Use the existing `get_db()` helper from `database/db.py`.
- Follow the same database connection and cursor conventions used in the project.
- Insert values using parameterized SQL queries.
- Include only columns supported by the actual database schema.
- Commit the transaction after successful insertion.
- Handle database errors appropriately and roll back if insertion fails.
- Close database resources according to the existing connection-management pattern.

**4. Verify the Insertion**

After insertion, retrieve the newly created user from the database and verify that the record exists.

Print the following confirmation:

```text
Dummy user created successfully!

ID: <user_id>
Name: <full_name>
Email: <email>
```

Do not print the password or password hash.

### Important Constraints

- Do not modify `database/db.py` or any existing application files.
- Do not change the database schema.
- Do not delete or modify existing users.
- Do not hardcode the user ID.
- Do not store plain-text passwords.
- Create exactly one new user.
- Keep the script simple, self-contained and consistent with the existing project structure.

### Final Output

After execution, report:
1. Whether the insertion succeeded.
2. The generated user's ID, name and email.
3. Whether the database verification passed.

If any required schema detail or database helper behavior is unclear, inspect the existing implementation before proceeding rather than making assumptions.