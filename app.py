import pandas as pd

# Create a simple dataset
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "City": ["Lagos", "Abuja", "Kano"],
    "Specialty": ["Data Science", "Web Development", "Cybersecurity"]
}

# # Convert to DataFrame
df = pd.DataFrame(data)

print("✅ DataFrame created:")
print(df)

# df=pd.read_csv('studentsPerformance. csv')
# print(df.head())

# data = {
#     'Name': ['Alice', 'Bob', 'Nickle', 'John', 'Joy'],
#     'Age': [40, 50, 30, 25, 50],
#     'City': ['Abuja', 'Lagos', 'Port Harcourt', 'Awka', 'Bauch'],
#     'Occupation': ['Programmer', 'IT Support', 'Musician', 'Data Analyst', 'Software Developer' ]
# }
# df=pd.DataFrame(data)
# print(df)
 
#  Loading DataFrame                  
# df = pd.read_csv('data.csv')        #Load from CSV
# df = pd.read_excel('data.xlsx')     #Load from Excel
# df = pd.DataFrame(data)             #Load from DataFrame