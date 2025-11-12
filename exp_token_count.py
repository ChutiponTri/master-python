import pandas as pd
import matplotlib.pyplot as plt
from pythaisyllable.pythaisyllable import segment, segment_sentence
import numpy as np

df = pd.read_excel("written/written_without_rubric.xlsx")
df["Syllable"] = [len(segment(i)) for i in df["Answer"]]

# Assuming your DataFrame df with 'Score' and 'Syllable' columns is ready.

# 1. Group the data and calculate mean and max syllable counts
plot_data = df.groupby('Score')['Syllable'].agg(['mean', 'max']).reset_index()
plot_data.columns = ['Score Level', 'Mean Syllable Count', 'Maximum Syllable Count']

# 2. Prepare for plotting
score_levels = plot_data['Score Level']
mean_counts = plot_data['Mean Syllable Count']
max_counts = plot_data['Maximum Syllable Count']

# 3. Plotting
fig, ax = plt.subplots(figsize=(10, 6))

# Set the width of the bars
bar_width = 0.35
# Set the position of the bars on the x-axis
r1 = np.arange(len(score_levels))
r2 = [x + bar_width for x in r1]

# Make the plot
ax.bar(r1, mean_counts, color='green', width=bar_width, edgecolor='grey', label='Mean Syllable Count')
ax.bar(r2, max_counts, color='red', width=bar_width, edgecolor='grey', label='Maximum Syllable Count')

# Add labels and title
ax.set_xlabel('Score Level', fontweight='bold')
ax.set_ylabel('Syllable Count', fontweight='bold')
ax.set_xticks([r + bar_width/2 for r in r1])
ax.set_xticklabels(score_levels)
ax.set_title('Mean and Maximum Syllable Counts by Score Level', fontweight='bold')

# Create legend & Save graphic
ax.legend()
plt.tight_layout()
plt.savefig('mean_max_syllable_count_plot.png')
plt.close()
