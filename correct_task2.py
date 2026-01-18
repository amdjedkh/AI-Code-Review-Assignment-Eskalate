# Write your corrected implementation for Task 2 here.
# Do not modify `task2.py`.

def count_valid_emails(emails):
    count = 0

    for email in emails:
        # FIX: skip non-string values to avoid TypeError
        if not isinstance(email, str):
            continue

        # FIX: ignore leading/trailing spaces
        email = email.strip()

        # FIX: must contain exactly one '@'
        if email.count("@") != 1:
            continue

        local, domain = email.split("@")

        # FIX: must have non-empty local and domain parts
        if not local or not domain:
            continue

        # FIX: no spaces inside the email
        if " " in email:
            continue

        # FIX: domain should look like "def.ghi" (must contain a dot, not at start/end)
        if "." not in domain or domain.startswith(".") or domain.endswith("."):
            continue

        count += 1

    return count

