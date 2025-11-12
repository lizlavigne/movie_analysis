# IMDB Top 1000 Film Analizi Projesi

Bu proje, `imdb_top_1000.csv` veri setini kullanarak filmlerin başarısını etkileyen faktörleri analiz eder. Analiz, filmlerin türleri, gişe hasılatları ve IMDB puanları arasındaki ilişkileri inceler.

Analiz `main.py` script'i içerisinde Python, Pandas, Matplotlib ve Seaborn kütüphaneleri kullanılarak yapılmıştır.

## 📈 Analiz Soruları ve Görseller

Projede aşağıdaki sorulara (ve veri setinin elverdiği alternatiflere) yanıt aranmıştır:

### 1. Hangi film türleri en yüksek gişe hasılatını yapıyor?

"Adventure" (Macera), "Sci-Fi" (Bilim Kurgu) ve "Action" (Aksiyon) türleri, IMDB Top 1000 listesindeki filmler arasında en yüksek ortalama gişe hasılatına sahip türlerdir.

![Türe Göre Hasılat Grafiği](genre_gross_barchart_mpl.png)

### 2. Gişe Hasılatı ile IMDB Puanı arasında bir ilişki var mı?

Yapılan korelasyon analizi ve aşağıdaki dağılım grafiği, gişe hasılatı ile IMDB puanı arasında istatistiksel olarak anlamlı ve güçlü bir ilişki **olmadığını** göstermektedir (Korelasyon katsayısı ~0.096).

![Hasılat ve IMDB Puanı Dağılımı](gross_imdb_scatterplot_mpl.png)

### 3. IMDB Puanları Yıllara Göre Nasıl Bir Değişim Gösteriyor?

Bu listedeki filmlerin ortalama IMDB puanları, yıllar içinde (1920-2020) görece stabil kalmış ve belirgin bir artış veya azalış trendi göstermemiştir.

![Yıllara Göre Puan Trendi](year_rating_linechart_mpl.png)

## 🛠️ Kullanılan Teknolojiler

* Python
* Pandas (Veri temizleme ve manipülasyon)
* Matplotlib & Seaborn (Veri görselleştirme)
