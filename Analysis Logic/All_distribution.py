import pandas as pd
from matplotlib import pyplot as plt


'''Creates histograms of distributions of Age and Rating of master dataset'''

master = pd.read_csv('../master.csv')

# Filter out the 'Error' age bracket
master = master[master['Age-Bracket'] != 'Error']
#print(master)
plt.hist(master['Book-Rating'])
print(master['Book-Rating'].describe())
plt.title(f'Distribution of All Ratings')
plt.xlabel('Rating')
plt.ylabel('Frequency')
plt.savefig('Descriptive_Figures/Distribution of All Ratings',dpi=650)
age = master['Age'].values
for i in range(len(age)):
   age[i] = int(age[i])
plt.figure()
plt.hist(age, bins=60)
age_series = pd.DataFrame({'age': age})
print(age.std())
plt.title(f'Distribution of All Ages')
plt.xlabel('Ages')
plt.ylabel('Frequency')
plt.savefig('Descriptive_Figures/Distribution of All Ages',dpi=650)
plt.show()