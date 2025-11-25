import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- Sample dataset simulating Washington Post Police Deaths database ---
data = {
    'Name': ['John Doe', 'Jane Smith', 'Mike Brown', 'Alice Jones', 'Robert Lee', 'Emily Davis', 'James White'],
    'Age': [34, 28, 45, 22, 37, 31, 40],
    'Gender': ['Male', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male'],
    'Race': ['Black', 'White', 'Black', 'Hispanic', 'White', 'Asian', 'Black'],
    'State': ['CA', 'TX', 'NY', 'FL', 'TX', 'CA', 'NY'],
    'Year': [2015, 2016, 2015, 2017, 2016, 2018, 2015],
    'Cause': ['Shooting', 'Shooting', 'Shooting', 'Taser', 'Shooting', 'Shooting', 'Shooting']
}

df = pd.DataFrame(data)

# --- Basic insights ---
print("Total deaths involving police:", len(df))
print("\nDeaths by Race:\n", df['Race'].value_counts())
print("\nDeaths by Gender:\n", df['Gender'].value_counts())
print("\nDeaths by State:\n", df['State'].value_counts())

# --- Visualization setup ---
sns.set(style="whitegrid")

# 1. Deaths per Year
plt.figure(figsize=(8,5))
sns.countplot(data=df, x='Year', palette="magma")
plt.title("Deaths involving Police per Year")
plt.xlabel("Year")
plt.ylabel("Number of Deaths")
plt.show()

# 2. Deaths by Race
plt.figure(figsize=(8,5))
sns.countplot(data=df, x='Race', palette="Set2")
plt.title("Deaths involving Police by Race")
plt.xlabel("Race")
plt.ylabel("Number of Deaths")
plt.show()

# 3. Deaths by Gender
plt.figure(figsize=(6,4))
sns.countplot(data=df, x='Gender', palette="Set1")
plt.title("Deaths involving Police by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Deaths")
plt.show()

# 4. Deaths by State
plt.figure(figsize=(8,5))
sns.countplot(data=df, x='State', palette="cool")
plt.title("Deaths involving Police by State")
plt.xlabel("State")
plt.ylabel("Number of Deaths")
plt.show()