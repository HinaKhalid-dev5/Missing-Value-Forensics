# Missing Value Forensics

A real world data cleaning audit built on a genuinely messy healthcare dataset. This project 
does not use a pre cleaned dataset. It takes raw hospital records with real, unmodified 
missing values, duplicates, and type issues, and cleans them with reasoning behind every 
decision, not default rules.

## Dataset

Diabetes 130 US Hospitals for Years 1999 to 2008, from the UCI Machine Learning Repository.
Source: https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008

This dataset comes from 130 US hospitals between 1999 and 2008. The findings here describe 
missing data patterns from that time period, not current hospital data practices.

## What this project does

Most cleaning tutorials use datasets that are already tidy, or fix missing values with one 
blanket method like filling everything with the mean. This project does neither. It works 
with a dataset containing 101766 rows and 50 columns, nine of which have real missing values 
ranging from 0.02 percent up to 96.86 percent of a column.

Each column with missing data is first classified into one of three categories before any 
fix is applied.

**MCAR, Missing Completely At Random**: the missing values have no connection to any other 
column.

**MAR, Missing At Random**: the missing values can be explained by looking at another column.

**MNAR, Missing Not At Random**: the missing values are tied to the value itself, and cannot 
be explained by other columns.

The classification is done using evidence, by checking whether the rate of missing values 
changes across groups like age, gender, or admission type, rather than assuming a label.

## Why manual imputation instead of SimpleImputer or fancyimpute

Standard tools like scikit-learn's SimpleImputer or fancyimpute are built to fill values 
automatically, usually with the mean, median, or a nearest neighbor estimate. These tools 
work well when missingness is random. They are the wrong choice when missingness carries a 
real pattern, since filling in a guessed number or category would hide the actual reason 
the data is missing.

In this dataset, three columns, weight, max_glu_serum, and A1Cresult, are missing for a 
clear reason: the measurement or lab test was simply not performed for most patients. There 
is no reliable number or category a statistical imputer could guess here, since the true 
value was never recorded anywhere, not even indirectly. Filling these with a predicted value 
would create false precision, data that looks real but is not.

For this reason, columns were grouped by their missingness type first, and each group was 
treated in a way that matched the actual reason behind the gap, rather than applying one 
imputation tool across the whole dataset. MCAR columns were filled with a simple placeholder. 
MAR columns were filled with a label reflecting the pattern found, since the true value could 
not be reliably predicted from the available columns either. MNAR columns kept their missing 
status visible as meaningful information, since not being tested is itself a data point worth 
keeping, not one to erase with a guessed number.

## Project structure

- `notebook.ipynb`: full analysis, from raw data to cleaned data, phase by phase
- `app.py`: Streamlit report presenting the audit findings
- `cleaned_diabetic_data.csv`: the dataset after cleaning
- `missingness_audit.csv`: summary of missing columns, their classification, and treatment
- `requirements.txt`: packages needed to run this project

## Summary of findings

Nine columns had missing values before cleaning. Four were classified as MCAR (race, diag_1, 
diag_2, diag_3), two as MAR (medical_specialty, payer_code), and three as MNAR (weight, 
max_glu_serum, A1Cresult). No duplicate rows were found. Three columns storing coded 
categories as numbers (admission_type_id, discharge_disposition_id, admission_source_id) 
were corrected to proper category type.