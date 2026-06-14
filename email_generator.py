import pandas as pd

df = pd.read_excel("data.xlsx")

def create_email(name):
    name = name.strip().lower()
    parts = name.split()

    if len(parts) >= 2:
        first_initial = parts[0][0]
        last_name = parts[1]
        email = f"{first_initial}.{last_name}@topmanager.org"
    else:
        email = f"{name[0]}.{name}@topmanager.org"

    return email

df["Email"] = df["Name"].apply(create_email)

df.to_excel("data_with_emails.xlsx", index=False)

print("Done: Emails generated successfully!")
