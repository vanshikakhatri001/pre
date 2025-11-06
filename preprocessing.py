import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

#load dataset
df= pd.read_csv("sales_data.csv")
print("Original dataset:\n",df)

#Handle missing value
df['Age'] = df['Age'].fillna(df['Age'].median())
df['Salary'] = df['Salary'].fillna(df['Salary'].mean())

#remove duplicate data
df.drop_duplicates(inplace=True)


#label categorical values
label_enc = LabelEncoder()
df['Country']=label_enc.fit_transform(df['Country'])
df['Purchased']=label_enc.fit_transform(df['Purchased'])

#fix data types
df['Age']=df['Age'].astype(int)
df['Salary']=df['Salary'].astype(float)

#Handle outliers
median_age=df['Age'].median()
df.loc[df['Age']>100, 'Age']=median_age

print('Cleaned dataset:\n',df)
df.to_csv('Cleaned_Sales_data.csv',index= False)
