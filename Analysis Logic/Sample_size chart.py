import pandas as pd
import matplotlib.pyplot as plt
'''Creates a stacked bar chart for sample size'''
# Data
data = {
    'Age Group': ['Child', 'Teen', 'Young Adult', 'Middle Aged', 'Senior'],
    'Mystery, Thriller': [38, 260, 6260, 8455, 630],
    'True Crime': [2, 2, 264, 259, 13],
    'Non Fiction': [16, 61, 1750, 1666, 83],
    'Biography': [12, 80, 2194, 2102, 86],
    'Romance': [19, 185, 4472, 4112, 190],
    'Classics': [45, 403, 6471, 4573, 230],
    'Horror': [8, 100, 2177, 1253, 42],
    'Self-Help': [12, 77, 1865, 1699, 74],
    'Children\'s': [134, 406, 1693, 1164, 33],
    'Comedy': [7, 46, 641, 395, 18],
    'Young Adult': [0, 10, 402, 77, 0],
    'Science Fiction': [9, 84, 1776, 1227, 49],
    'Fantasy': [29, 404, 5025, 2731, 88]
}

# Creating DataFrame
df = pd.DataFrame(data)

# Plotting
fig, ax = plt.subplots(figsize=(10, 6))

bar_width = 0.5
index = range(len(df))

# Stacked bars
for i, col in enumerate(df.columns[1:]):
    base = df.iloc[:, 1:i+1].sum(axis=1) if i > 0 else None
    ax.bar(df['Age Group'], df[col], bar_width, label=col, bottom=base)

ax.set_xlabel('Age Group')
ax.set_ylabel('Count')
ax.set_title('Rating Sample Size by Age Group and Genre')
ax.legend()

plt.tight_layout()
plt.show()
