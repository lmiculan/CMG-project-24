import pandas as pd
import ast
import matplotlib.pyplot as plt

# Load the CheckM output file
file_path = "bin_stats.analyze.tsv"  # Update with your file path
df = pd.read_csv(file_path, sep="\t")

# Convert the second column (stringified dictionary) into actual dictionaries
df_parsed = pd.json_normalize(df.iloc[:, 1].apply(ast.literal_eval))

# Add the Bin ID as the first column
df_parsed.insert(0, "Bin ID", df.iloc[:, 0])

# Display the cleaned dataframe
print(df_parsed.to_string(index=False))

# Plot the table as an image
fig, ax = plt.subplots(figsize=(12, 6))
ax.axis('tight')
ax.axis('off')
table = ax.table(cellText=df_parsed.head(10).values, colLabels=df_parsed.columns, cellLoc='center', loc='center')

# Save and show the table image
plt.savefig("checkm_output_table.png", bbox_inches='tight', dpi=300)
plt.show()
