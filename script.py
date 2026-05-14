#Import the pandas library
import pandas as pd

#print project title
print("INTERNSHIP PROJECT: EMPLOYEE PAYROLL DATA CLEANING AND ANALYSIS")

print("PART 1: LOAD & EXPLORE THE DATASET")
#Load the csv file into a DataFrame using absolute path
# df = pd.read_csv (r'C:\Users\HOD\python_for_data_analysis\dataset\raw\employees_payroll.csv')

#using relative path 
# r' ' raw string helps handle backslashes in the file path without needing to escape them
df = pd.read_csv(r'dataset\raw\employees_payroll.csv')
print("1. DATASET LOADED SUCCESSFULLY")

#Display the first five rows of the DataFrame
print("\n 2. \n FIRST FIVE ROWS")
print(df.head())

#Display the last five rows of the DataFrame
print("\n LAST FIVE ROWS")
print(df.tail())

#Display the dataframe info. Info contains count of all columns and rows, 
# non-null values in each column and data type of each column. 
print("\n DATAFRAME INFO")
print (df.info()) 

#Identfying missing values in the dataset
print("\n3. \n MISSING VALUES IN EACH COLUMN")
print(df.isnull().sum())

#Identifying duplicate records in the dataset
print("\n DUPLICATE RECORDS IN THE DATASET")
print(df.duplicated().sum())

print("No duplicate records found in the dataset")

print("PART 2: DATA CLEANING")
print("1. \n No duplicate records found in the dataset, so no records were removed for duplicates")

#Replace missing values in basic_salary column with the mean of the column
print("\n2. \n REPLACING MISSING VALUES IN basic_salary, employee_code, AND department COLUMNS")
mean_salary = df['basic_salary'].mean() #find the mean of the basic_salary column
print("\n MEAN VALUE OF basic_salary COLUMN: ", mean_salary)
df['basic_salary'] = df['basic_salary'].fillna(mean_salary) #replace missing values in basic_salary column with the mean value and update the DataFrame

print("\n NULL VALUES IN basic_salary COLUMN:")
print(df['basic_salary'].isnull().sum()) #check for missing values again to confirm that they have been replaced
print("SUCCESSFULLY REPLACED MISSING VALUES IN basic_salary COLUMN WITH MEAN")      

# Extract the max number from existing employee codes
max_employee_code_number = df['employee_code'].dropna().str.extract(r'EMP(\d+)')[0].dropna().astype(int).max()

# Count the number of null values in employee_code column
null_count = df['employee_code'].isnull().sum()

# Generate new employee codes maintaining the leading zeros format
new_codes = [f'EMP{str(max_employee_code_number + i + 1).zfill(6)}' for i in range(null_count)]

df.loc[df['employee_code'].isnull(), 'employee_code'] = new_codes

print("\n NULL VALUES IN employee_code COLUMN:")
print(df['employee_code'].isnull().sum()) #check for missing values again to confirm that they have been replaced
print("\n REPLACED VALUES IN employee_code COLUMN: ") 
print(new_codes) #display the values the null values were replaced with in employee_code column to confirm the changes
print("SUCCESSFULLY REPLACED MISSING VALUES IN employee_code COLUMN WITH NEXT HIGHEST NUMBER IN EMPLOYEE CODE SEQUENCE")        

#Replace missing values in department column with "Unknown"
df['department'] = df['department'].fillna("Unknown") #replace missing values in department column with "Unknown" and update the DataFrame
print("\n NULL VALUES IN department COLUMN:")
print(df['department'].isnull().sum()) #check for missing values again to confirm that they have been replaced
print("SUCCESSFULLY REPLACED MISSING VALUES IN department COLUMN WITH 'Unknown'")

#Trim leading and trailing whitespace from firstname, middlename, and lastname columns
print("\n3.")
df['firstname'] = df['firstname'].str.strip()
df['middlename'] = df['middlename'].str.strip()
df['lastname'] = df['lastname'].str.strip()   
print("SUCCESSFULLY TRIMMED LEADING AND TRAILING WHITESPACE FROM firstname, middlename, AND lastname COLUMNS")

#Convert employee names to uppercase in firstname, middlename, and lastname columns
print("\n4. CONVERTING EMPLOYEE NAMES TO UPPERCASE")
df['firstname'] = df['firstname'].str.upper()
df['middlename'] = df['middlename'].str.upper()
df['lastname'] = df['lastname'].str.upper()
print("SUCCESSFULLY CONVERTED EMPLOYEE NAMES TO UPPERCASE IN firstname, middlename, AND lastname COLUMNS")

#Validate email format
print("\n5. VALIDATING FORMATS")
print("EMAIL FORMAT VALIDATION:")
# Define a regex pattern for validating email addresses
email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
# Check which email addresses do not match the pattern
invalid_emails = df[~df['email'].str.match(email_pattern, na=False)]['email']
print("INVALID EMAIL ADDRESSES:")
print(invalid_emails)
print("SUCCESSFULLY VALIDATED EMAIL FORMAT IN email COLUMN")

#Validate Ghana card number format


#validate missing bank_name details
print("\n BANK NAME VALIDATION:")
missing_bank_names = df[df['bank_name'].isnull()]   
print("MISSING BANK NAMES:")
print(missing_bank_names)
print("SUCCESSFULLY VALIDATED BANK NAME DETAILS IN bank_name COLUMN")   

#Create a new column "full_name" by concatenating firstname, middlename, and lastname columns
print("\n6. CREATE full_name COLUMN")
df['full_name'] = df['firstname'] + ' ' + df['middlename'] + ' ' + df['lastname']
print("SUCCESSFULLY CREATED full_name COLUMN BY CONCATENATING firstname, middlename, AND lastname COLUMNS")

#Calculate total salary by summing basic_salary and bonus columns and create a new column "total_salary" to store the result
print("\n7. CALCULATE total_salary COLUMN") 
df['total_salary']= df['basic_salary'] + df['Bonus']
print("SUCCESSFULLY CALCULATED total_salary COLUMN BY SUMMING basic_salary AND bonus COLUMNS")
print("\n FIRST FIVE ROWS OF THE UPDATED DATAFRAME WITH full_name AND total_salary COLUMNS:")
print(df.head(n=5)[['full_name', 'total_salary']]) #display the first five rows of the updated DataFrame to confirm that the new columns have been added successfully

#Display the updated DataFrame info to confirm that the new columns have been added successfully and to check the data types of all columns
print("\n UPDATED DATAFRAME INFO:") 
print(df.info())

#Rearrange the columns in the DataFrame to a specified order
print("\n8. REARRANGE COLUMNS IN THE DATAFRAME")    
df = df[['employee_code', 'full_name', 'department', 'job_title', 'job_grade', 'category', 'basic_salary', 'Bonus', 
         'total_salary', 'pay_method', 'bank_name', 'bank_branch', 'branch_code', 'date_of_engagement', 'email', 'ghana_card_no']]
print("SUCCESSFULLY REARRANGED COLUMNS IN THE DATAFRAME TO THE SPECIFIED ORDER")

#Print all columns in the DataFrame to confirm that they have been rearranged successfully
print("\n COLUMNS IN THE DATAFRAME:")   
print(df.columns)

print("PART 6: PAYROLL ANALYSIS")
