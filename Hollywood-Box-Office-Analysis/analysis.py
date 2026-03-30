import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================
# 1. LOAD AND CLEAN THE DATA
# ==========================================
print("Loading Hollywood dataset...")
dataset_url = "https://raw.githubusercontent.com/reisanar/datasets/master/HollywoodMovies.csv"
df = pd.read_csv(dataset_url)

# Clean data: Drop missing values for the columns we need to avoid calculation errors
df_clean = df.dropna(subset=['Budget', 'WorldGross', 'RottenTomatoes', 'AudienceScore', 'Genre'])

# ==========================================
# 2. VISUALIZATION 1: CORRELATION MATRIX
# ==========================================
print("Generating Correlation Matrix...")
numerical_features = ['Budget', 'WorldGross', 'RottenTomatoes', 'AudienceScore']
df_numeric = df_clean[numerical_features]

# Calculate correlation (Pearson method)
correlation_matrix = df_numeric.corr(method='pearson')

# Setup Dark Theme
plt.style.use('dark_background')
fig1, ax1 = plt.subplots(figsize=(10, 8))

# Draw Heatmap
sns.heatmap(correlation_matrix, annot=True, cmap='mako', linewidths=0.5, 
            fmt=".2f", ax=ax1, cbar_kws={'label': 'Correlation Strength'})

# Branding & Titles
plt.title('Cinematic Success: Correlation Matrix', fontsize=18, fontweight='bold', pad=20)
fig1.text(0.15, 0.02, "@Amine | Data Analysis", color='white', fontsize=10, fontstyle='italic', alpha=0.7)

# Export and Show
plt.savefig('correlation_matrix_pro.png', dpi=300, transparent=True, bbox_inches='tight')
plt.show() 

# ==========================================
# 3. VISUALIZATION 2: TOP GROSSING GENRES
# ==========================================
print("Generating Top Genres Bar Chart...")

# Group by Genre and calculate total WorldGross, then get the top 10
genre_revenue = df_clean.groupby('Genre')['WorldGross'].sum().sort_values(ascending=False).head(10)
genre_df = genre_revenue.reset_index()

# Setup new figure
fig2, ax2 = plt.subplots(figsize=(12, 7))

# Draw Bar Chart
sns.barplot(x='WorldGross', y='Genre', data=genre_df, palette='magma', ax=ax2, edgecolor='white')

# Branding & Titles
plt.title('Top 10 Most Profitable Movie Genres (Hollywood)', fontsize=18, fontweight='bold', pad=20)
plt.xlabel('Total Box Office Revenue (in Millions USD)', fontsize=14)
plt.ylabel('Movie Genre', fontsize=14)
fig2.text(0.15, 0.02, "@Amine | Data Analysis", color='white', fontsize=10, fontstyle='italic', alpha=0.7)

# Export and Show
plt.savefig('top_genres_barchart.png', dpi=300, transparent=True, bbox_inches='tight')
plt.show()

print("All visualizations exported successfully!")
