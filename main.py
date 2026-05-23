import pandas as pd
import matplotlib.pyplot as plt
import re

# Load dataset
df = pd.read_csv("sample_data.csv")

print("\nOriginal Dataset:\n")
print(df)

# Clean column names
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# Store report data
original_rows = len(df)
duplicates_removed = df.duplicated().sum()
missing_values = df.isnull().sum()

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df = df.fillna("Unknown")

# Convert date column
if "join_date" in df.columns:
    df["join_date"] = pd.to_datetime(
        df["join_date"],
        errors="coerce"
    )

# Convert numeric columns
if "age" in df.columns:
    df["age"] = pd.to_numeric(
        df["age"],
        errors="coerce"
    )

if "salary" in df.columns:
    df["salary"] = pd.to_numeric(
        df["salary"],
        errors="coerce"
    )

# Detect invalid emails
invalid_emails = []

if "email" in df.columns:

    for email in df["email"]:

        email = str(email)

        if email != "Unknown":

            pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

            if not re.match(pattern, email):
                invalid_emails.append(email)

# Save cleaned dataset
df.to_csv("cleaned_data.csv", index=False)

# Generate report
with open("report.txt", "w") as file:

    file.write("DATA CLEANING REPORT\n\n")

    file.write(f"Original Rows: {original_rows}\n")
    file.write(f"Rows After Cleaning: {len(df)}\n")
    file.write(f"Duplicates Removed: {duplicates_removed}\n\n")

    file.write("Missing Values:\n")
    file.write(str(missing_values))
    file.write("\n\n")

    file.write("Invalid Emails:\n")

    if len(invalid_emails) == 0:
        file.write("No invalid emails found.\n")

    else:
        for email in invalid_emails:
            file.write(f"{email}\n")

# Create graph
missing_values.plot(kind="bar")

plt.title("Missing Values Per Column")
plt.xlabel("Columns")
plt.ylabel("Count")

plt.tight_layout()

plt.savefig("missing_values_chart.png")

# Final output
print("\nCleaned Dataset:\n")
print(df)

print("\nFiles Generated:")
print("- cleaned_data.csv")
print("- report.txt")
print("- missing_values_chart.png")