

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter 
import numpy as np

sns.set_theme(style="whitegrid")


try:
    
    df = pd.read_csv("imdb_top_1000.csv")
    print("Veri seti başarıyla yüklendi.")

    df_gross = df.dropna(subset=['Gross']).copy()
    
    df_gross['Gross_Clean'] = df_gross['Gross'].str.replace(',', '', regex=False).astype(float)

    
    df_year = df.copy()
    
    df_year['Released_Year_Clean'] = pd.to_numeric(df_year['Released_Year'], errors='coerce')
    
    df_year = df_year.dropna(subset=['Released_Year_Clean'])
    
    df_year['Released_Year_Clean'] = df_year['Released_Year_Clean'].astype(int)

    
    df_genre_gross = df_gross[['Genre', 'Gross_Clean']].copy()
    
    df_genre_gross['Genre'] = df_genre_gross['Genre'].str.split(', ')
    
    df_genre_gross_exploded = df_genre_gross.explode('Genre')

    print("Veri hazırlığı (Temizleme ve Dönüştürme) tamamlandı.")


    
    genre_avg_gross = df_genre_gross_exploded.groupby('Genre')['Gross_Clean'].mean().sort_values(ascending=False)
    
    top_10_genres_df = genre_avg_gross.head(10).reset_index()
    top_10_genres_df.columns = ['Genre', 'Average_Gross']
    
    
    top_10_genres_df['Average_Gross_Millions'] = top_10_genres_df['Average_Gross'] / 1_000_000

    
    plt.figure(figsize=(12, 7))
    
    barplot = sns.barplot(
        data=top_10_genres_df, 
        x='Genre', 
        y='Average_Gross_Millions'
    )
    plt.title('Türe Göre Ortalama Gişe Hasılatı (Top 10)', fontsize=16)
    plt.xlabel('Film Türü', fontsize=12)
    plt.ylabel('Ortalama Gişe Hasılatı (Milyon Dolar)', fontsize=12)
    
    plt.xticks(rotation=45, ha='right') 
    
    plt.tight_layout() 
    
    plt.savefig('genre_gross_barchart_mpl.png')
    print("Grafik 1 (Çubuk Grafik) 'genre_gross_barchart_mpl.png' olarak kaydedildi.")


    
    def millions_formatter(x, pos):
        return f'{x/1e6:.0f}M'

    plt.figure(figsize=(10, 6))
    
    ax_scatter = sns.scatterplot(
        data=df_gross, 
        x='Gross_Clean', 
        y='IMDB_Rating', 
        alpha=0.6 
    )
    plt.title('Gişe Hasılatı vs. IMDB Puanı Dağılım Grafiği', fontsize=16)
    plt.xlabel('Gişe Hasılatı', fontsize=12)
    plt.ylabel('IMDB Puanı', fontsize=12)
    
    ax_scatter.xaxis.set_major_formatter(FuncFormatter(millions_formatter))
    plt.tight_layout()
    plt.savefig('gross_imdb_scatterplot_mpl.png')
    print("Grafik 2 (Dağılım Grafiği) 'gross_imdb_scatterplot_mpl.png' olarak kaydedildi.")


    
    year_avg_rating = df_year.groupby('Released_Year_Clean')['IMDB_Rating'].mean().reset_index()

    plt.figure(figsize=(14, 7)) 
    sns.lineplot(
        data=year_avg_rating, 
        x='Released_Year_Clean', 
        y='IMDB_Rating', 
        marker='o' 
    )
    plt.title('Yıllara Göre Ortalama IMDB Puanı Trendi (IMDB Top 1000)', fontsize=16)
    plt.xlabel('Yayın Yılı', fontsize=12)
    plt.ylabel('Ortalama IMDB Puanı', fontsize=12)
    
    plt.ylim(7.8, 8.4) 
    plt.tight_layout()
    plt.savefig('year_rating_linechart_mpl.png')
    print("Grafik 3 (Çizgi Grafik) 'year_rating_linechart_mpl.png' olarak kaydedildi.")

except FileNotFoundError:
    print("Hata: 'imdb_top_1000.csv' dosyası bulunamadı.")