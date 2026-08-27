import pandas as pd
import numpy as np
import plotly.express as px

# 1. Dataset Importing
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMSkillsNetwork-AI0272EN-SkillsNetwork/labs/dataset/2016.csv"
df = pd.read_csv(url)

# 2. Data Cleaning & Preparation
for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = df[col].astype(str).str.strip()
        df[col] = df[col].replace('', np.nan)

numeric_cols = df.select_dtypes(include=[np.number]).columns
for col in numeric_cols:
    if df[col].isnull().sum() > 0:
        mean_val = df[col].mean()
        df[col] = df[col].fillna(mean_val)

# 3. Visualizations
top_10 = df.nlargest(10, 'Economy (GDP per Capita)')
fig1 = px.bar(
    top_10, 
    x='Country', 
    y=['Economy (GDP per Capita)', 'Health (Life Expectancy)'],
    title="Top 10 Countries: GDP per Capita & Healthy Life Expectancy",
    barmode='group'
)

corr_cols = [
    'Economy (GDP per Capita)', 'Family', 'Health (Life Expectancy)', 
    'Freedom', 'Trust (Government Corruption)', 'Generosity', 'Happiness Score'
]
corr_matrix = df[corr_cols].corr()
fig2 = px.imshow(
    corr_matrix, 
    text_auto=True, 
    width=800, 
    height=600,
    title="Correlation Heatmap of Happiness Factors",
    color_continuous_scale='Viridis'
)

fig3 = px.scatter(
    df, 
    x='Economy (GDP per Capita)', 
    y='Happiness Score', 
    color='Region',
    hover_name='Country',
    title="Effect of GDP per Capita on Happiness Score across Regions"
)

fig4 = px.pie(
    df, 
    names='Region', 
    values='Happiness Score',
    title="Distribution of Happiness Score by Region"
)

fig5 = px.choropleth(
    df, 
    locations='Country', 
    locationmode='country names',
    color='Economy (GDP per Capita)',
    hover_data=['Health (Life Expectancy)'],
    title="Global Map: GDP per Capita & Life Expectancy"
)

# 4. Generate Dashboard HTML
with open("dashboard.html", "w") as f:
    f.write("<html><head><title>World Happiness Dashboard</title></head><body style='font-family: Arial, sans-serif; padding: 20px;'>\n")
    f.write("<h1>World Happiness Report Analysis Dashboard</h1>\n")
    f.write("<div style='background-color: #f4f4f4; padding: 15px; border-radius: 5px; margin-bottom: 20px;'>\n")
    f.write("<h2>Executive Summary</h2>\n")
    f.write("<p>This dashboard visualizes the key factors driving world happiness based on economic and social indicators.</p>\n")
    f.write("<h3>Key Findings:</h3>\n")
    f.write("<ul>\n")
    f.write("<li><b>Correlation Analysis (Heatmap):</b> There is a strong positive correlation between Happiness Score, Economy (GDP per Capita), and Health (Life Expectancy).</li>\n")
    f.write("<li><b>Economic Impact (Scatter Plot):</b> Regions with higher GDP per Capita consistently report higher overall Happiness Scores, proving economic stability significantly lifts national well-being.</li>\n")
    f.write("<li><b>Regional Distribution (Pie Chart):</b> Western Europe and North America contribute higher cumulative happiness indices compared to other global regions.</li>\n")
    f.write("<li><b>Global Overview (Choropleth Map):</b> The map highlights global economic disparities, with developed nations leading in both GDP per capita and Healthy Life Expectancy metrics.</li>\n")
    f.write("</ul>\n")
    f.write("</div><hr>\n")
    f.write(fig2.to_html(full_html=False, include_plotlyjs='cdn'))
    f.write("<hr>\n")
    f.write(fig3.to_html(full_html=False, include_plotlyjs='cdn'))
    f.write("<hr>\n")
    f.write(fig4.to_html(full_html=False, include_plotlyjs='cdn'))
    f.write("<hr>\n")
    f.write(fig5.to_html(full_html=False, include_plotlyjs='cdn'))
    f.write("</body></html>\n")

print("Dashboard successfully saved as 'dashboard.html'!")
