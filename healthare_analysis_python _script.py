
# HEALTHCARE DATA ANALYSIS PROJECT

# Import Required Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# LOAD DATASET


df = pd.read_csv(r"C:\Users\hp\Desktop\Healthcare Analysis\healcleaned_healthcare_dataset.csv")


# BASIC DATA EXPLORATION


print("Dataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nUnique Values Count:")
print(df.nunique())

print("\nMissing Values:")
print(df.isnull().sum())


# CLEAN COLUMN NAMES


df.columns = (
    df.columns
    .str.lower()
    .str.strip()
    .str.replace(" ", "_")
)


# DATE CONVERSION


df['date_of_admission'] = pd.to_datetime(df['date_of_admission'])
df['discharge_date'] = pd.to_datetime(df['discharge_date'])




# Length of Stay

df['length_of_stay'] = (
    df['discharge_date'] -
    df['date_of_admission']
).dt.days

# Age Group Segmentation

bins = [0, 18, 40, 60, 100]

labels = [
    'Child',
    'Young Adult',
    'Adult',
    'Senior'
]

df['age_group'] = pd.cut(
    df['age'],
    bins=bins,
    labels=labels
)


# PATIENT AGE DISTRIBUTION


plt.figure(figsize=(10,5))

sns.histplot(
    df['age'],
    bins=20
)

plt.title("Patient Age Distribution")

plt.xlabel("Age")

plt.ylabel("Count")

plt.show()


# GENDER DISTRIBUTION


gender = df['gender'].value_counts()

plt.figure(figsize=(6,6))

plt.pie(
    gender,
    labels=gender.index,
    autopct='%1.1f%%'
)

plt.title("Gender Distribution")

plt.show()


# TOP MEDICAL CONDITIONS


top_conditions = (
    df['medical_condition']
    .value_counts()
    .head(10)
)

plt.figure(figsize=(10,5))

sns.barplot(
    x=top_conditions.values,
    y=top_conditions.index
)

plt.title("Top Medical Conditions")

plt.xlabel("Patient Count")

plt.ylabel("Medical Condition")

plt.show()


# BILLING AMOUNT DISTRIBUTION


plt.figure(figsize=(10,5))

sns.histplot(
    df['billing_amount'],
    bins=30
)

plt.title("Billing Amount Distribution")

plt.xlabel("Billing Amount")

plt.ylabel("Frequency")

plt.show()


# REVENUE BY MEDICAL CONDITION

condition_bill = (
    df.groupby('medical_condition')
    ['billing_amount']
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12,5))

condition_bill.plot(kind='bar')

plt.title("Revenue by Medical Condition")

plt.xlabel("Medical Condition")

plt.ylabel("Total Revenue")

plt.show()


# TOP HOSPITALS BY PATIENT COUNT


hospital_patients = (
    df['hospital']
    .value_counts()
    .head(10)
)

plt.figure(figsize=(12,5))

hospital_patients.plot(kind='bar')

plt.title("Top Hospitals by Patient Count")

plt.xlabel("Hospital")

plt.ylabel("Number of Patients")

plt.show()


# TOP HOSPITALS BY BILLING


hospital_bill = (
    df.groupby('hospital')
    ['billing_amount']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12,5))

hospital_bill.plot(kind='bar')

plt.title("Top Hospitals by Billing")

plt.xlabel("Hospital")

plt.ylabel("Total Billing")

plt.show()


# INSURANCE PROVIDER ANALYSIS


insurance = (
    df['insurance_provider']
    .value_counts()
)

plt.figure(figsize=(10,5))

insurance.plot(kind='bar')

plt.title("Patients by Insurance Provider")

plt.xlabel("Insurance Provider")

plt.ylabel("Patient Count")

plt.show()

# Average Billing by Insurance Provider

insurance_billing = (
    df.groupby('insurance_provider')
    ['billing_amount']
    .mean()
    .sort_values(ascending=False)
)

print("\nAverage Billing by Insurance Provider")

print(insurance_billing)


# LENGTH OF STAY ANALYSIS


print("\nAverage Length of Stay")

print(df['length_of_stay'].mean())

plt.figure(figsize=(10,5))

sns.boxplot(
    x=df['length_of_stay']
)

plt.title("Length of Stay Distribution")

plt.show()


# MONTHLY ADMISSION TREND


df['admission_month'] = (
    df['date_of_admission']
    .dt.to_period('M')
)

monthly_admissions = (
    df.groupby('admission_month')
    .size()
)

plt.figure(figsize=(12,5))

monthly_admissions.plot()

plt.title("Monthly Admissions Trend")

plt.xlabel("Month")

plt.ylabel("Admissions")

plt.show()


# CORRELATION ANALYSIS


numeric_columns = (
    df.select_dtypes(
        include=np.number
    )
)

plt.figure(figsize=(10,6))

sns.heatmap(
    numeric_columns.corr(),
    annot=True,
    cmap='coolwarm'
)

plt.title("Correlation Heatmap")

plt.show()


# AGE VS BILLING ANALYSIS


plt.figure(figsize=(10,5))

sns.scatterplot(
    data=df,
    x='age',
    y='billing_amount'
)

plt.title("Age vs Billing Amount")

plt.xlabel("Age")

plt.ylabel("Billing Amount")

plt.show()


# AGE GROUP BILLING ANALYSIS


age_group_billing = (
    df.groupby('age_group')
    ['billing_amount']
    .mean()
)

plt.figure(figsize=(8,5))

age_group_billing.plot(kind='bar')

plt.title("Average Billing by Age Group")

plt.xlabel("Age Group")

plt.ylabel("Average Billing")

plt.show()


# TOP DOCTORS BY PATIENT COUNT


top_doctors = (
    df['doctor']
    .value_counts()
    .head(10)
)

plt.figure(figsize=(12,5))

top_doctors.plot(kind='bar')

plt.title("Doctors Handling Most Patients")

plt.xlabel("Doctor")

plt.ylabel("Patient Count")

plt.show()


# HIGH COST PATIENT ANALYSIS


high_cost_patients = (
    df.sort_values(
        'billing_amount',
        ascending=False
    )
)

print("\nTop 10 High Cost Patients")

print(
    high_cost_patients[
        [
            'name',
            'medical_condition',
            'billing_amount'
        ]
    ].head(10)
)


# REVENUE BY MEDICAL CONDITION


top_conditions_revenue = (
    df.groupby('medical_condition')
    ['billing_amount']
    .sum()
    .sort_values(ascending=False)
)

print("\nRevenue by Medical Condition")

print(top_conditions_revenue)


# REVENUE BY HOSPITAL


top_hospitals = (
    df.groupby('hospital')
    ['billing_amount']
    .sum()
    .sort_values(ascending=False)
)

print("\nRevenue by Hospital")

print(top_hospitals)


# HEALTHCARE KPI SUMMARY


total_patients = len(df)

total_billing = (
    df['billing_amount']
    .sum()
)

average_billing = (
    df['billing_amount']
    .mean()
)

average_stay = (
    df['length_of_stay']
    .mean()
)

print("\n KPI SUMMARY")

print(
    "Total Patients:",
    total_patients
)

print(
    "Total Billing:",
    round(total_billing,2)
)

print(
    "Average Billing:",
    round(average_billing,2)
)

print(
    "Average Length of Stay:",
    round(average_stay,2)
)


# EXPORT FINAL ANALYZED DATASET


df.to_excel(
    "healthcare_final_analysis.xlsx",
    index=False
)

print(
    "\nAnalysis Completed Successfully"
)
