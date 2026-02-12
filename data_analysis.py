import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the dataset

file_path = 'All_Diets.csv'
df = pd.read_csv(file_path)

print("Dataset loaded successfully!\n")
print(df.head())
print("\nDataset info:")
print(df.info())

# Handle missing data (fill missing values with mean)
df['Protein(g)'] = df['Protein(g)'].fillna(df['Protein(g)'].mean())
df['Carbs(g)'] = df['Carbs(g)'].fillna(df['Carbs(g)'].mean())
df['Fat(g)'] = df['Fat(g)'].fillna(df['Fat(g)'].mean())

print("\nMissing values handled (filled with mean).")

# Calculate the average macronutrient content for each diet type
avg_macros = df.groupby('Diet_type')[['Protein(g)', 'Carbs(g)', 'Fat(g)']].mean()

print("\nAverage macronutrients by diet type:")
print(avg_macros)

# Find the top 5 protein-rich recipes for each diet type
top_protein = df.sort_values('Protein(g)', ascending=False).groupby('Diet_type').head(5)

print("\nTop 5 protein-rich recipes per diet:")
print(top_protein[['Diet_type', 'Recipe_name', 'Protein(g)']])

# Diet type with highest average protein
highest_protein_diet = avg_macros['Protein(g)'].idxmax()

print(f"\nDiet type with highest average protein: {highest_protein_diet}")

# Most common cuisines per diet
most_common_cuisine = df.groupby('Diet_type')['Cuisine_type'].agg(lambda x: x.value_counts().index[0])

print("\nMost common cuisine per diet type:")
print(most_common_cuisine)

# Add new metrics (Protein-to-Carbs ratio and Carbs-to-Fat ratio)

df['Protein_to_Carbs_ratio'] = df['Protein(g)'] / df['Carbs(g)']
df['Carbs_to_Fat_ratio'] = df['Carbs(g)'] / df['Fat(g)']

print("\nNew metrics added: Protein-to-Carbs ratio and Carbs-to-Fat ratio.")


# Bar chart for average macronutrients
plt.figure(figsize=(10,6))
sns.barplot(
    x=avg_macros.index,
    y=avg_macros['Protein(g)'],
    hue=avg_macros.index,
    legend=False,
    palette='viridis'
)
plt.title('Average Protein by Diet Type', fontsize=16)
plt.ylabel('Protein (g)')
plt.xlabel('Diet Type')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('avg_protein_bar.png')
plt.show()

# Heatmap: Average Macronutrients by Diet Type
plt.figure(figsize=(10,6))
sns.heatmap(avg_macros, annot=True, fmt=".1f", cmap='coolwarm')
plt.title('Average Macronutrients by Diet Type', fontsize=16)
plt.tight_layout()
plt.savefig('avg_macros_heatmap.png')
plt.show()

# Scatter plot: Top 5 protein-rich recipes per diet
plt.figure(figsize=(10,6))
sns.scatterplot(
    data=top_protein,
    x='Carbs(g)',
    y='Protein(g)',
    hue='Diet_type',
    style='Cuisine_type',
    s=100
)

plt.title('Top 5 Protein-Rich Recipes per Diet', fontsize=16)
plt.xlabel('Carbs (g)')
plt.ylabel('Protein (g)')
plt.legend(bbox_to_anchor=(1.05, 1), loc=2)
plt.tight_layout()
plt.savefig('top_protein_scatter.png')
plt.show()

print("\nVisualizations saved as PNG files.")