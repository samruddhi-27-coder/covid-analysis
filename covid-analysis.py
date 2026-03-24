import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# STEP 1: LOAD DATASET (LOCAL FILE)
# ==============================

df = pd.read_csv("covid_vaccine_statewise.csv")

# ==============================
# STEP 2: DESCRIBE DATASET
# ==============================

print("\n===== DATASET INFO =====")
print(df.info())

print("\n===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== STATISTICAL SUMMARY =====")
print(df.describe())

# ==============================
# STEP 3: FIRST DOSE (STATE-WISE)
# ==============================

print("\n===== FIRST DOSE STATE-WISE =====")
first_dose = df.groupby("State")["First Dose Administered"].max()
print(first_dose)

# ==============================
# STEP 4: SECOND DOSE (STATE-WISE)
# ==============================

print("\n===== SECOND DOSE STATE-WISE =====")
second_dose = df.groupby("State")["Second Dose Administered"].max()
print(second_dose)

# ==============================
# STEP 5: MALE VACCINATED
# ==============================

print("\n===== TOTAL MALES VACCINATED =====")
male_vaccinated = df["Male(Individuals Vaccinated)"].max()
print(male_vaccinated)

# ==============================
# STEP 6: FEMALE VACCINATED
# ==============================

print("\n===== TOTAL FEMALES VACCINATED =====")
female_vaccinated = df["Female(Individuals Vaccinated)"].max()
print(female_vaccinated)

# ==============================
# STEP 7: MISSING VALUES CHECK (BONUS)
# ==============================

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# ==============================
# STEP 8: GRAPH (FIRST DOSE)
# ==============================

first_dose.plot(kind="bar", figsize=(12,6))
plt.title("State-wise First Dose Vaccination")
plt.xlabel("State")
plt.ylabel("Number of People")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()