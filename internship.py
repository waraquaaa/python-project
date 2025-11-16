# Required Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("Dataset.csv", encoding='latin1')

# 1. Display number of rows and columns
print("✅ Dataset Shape:", df.shape)

# 2. Check for missing values
missing_values = df.isnull().sum()
print("\n Missing Values Per Column:\n", missing_values)

# Drop rows with missing target variable
df = df.dropna(subset=['Aggregate rating'])

# Fill missing values in Cuisines, if present
if 'Cuisines' in df.columns:
    df['Cuisines'] = df['Cuisines'].fillna('Unknown')

# 3. Check and fix data types
print("\n🧾 Data Types:\n", df.dtypes)

if 'Price range' in df.columns:
    df['Price range'] = df['Price range'].astype(int)

# 4. Analyze target variable distribution
plt.figure(figsize=(10,6))
sns.countplot(x='Aggregate rating', data=df, order=sorted(df['Aggregate rating'].unique()))
plt.title('📊 Distribution of Aggregate Rating')
plt.xlabel('Aggregate Rating')
plt.ylabel('Number of Restaurants')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Display value counts of Aggregate rating
print("\n📊 Aggregate Rating Distribution:\n", df['Aggregate rating'].value_counts().sort_index())
