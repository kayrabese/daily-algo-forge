# Levenshtein Edit Distance (DP)

## Problem Özeti
İki metin (string) arasındaki Levenshtein mesafesi, bir metni diğerine dönüştürmek için gereken minimum tek karakterlik operasyon (ekleme, silme veya değiştirme) sayısıdır.

## Yaklaşım
Bu problem dinamik programlama (Dynamic Programming) kullanılarak çözülmüştür. Standart yaklaşım $O(m \times n)$ bellek kullanırken, bu çözüm algoritması yalnızca iki satırlık bir dizi tutarak bellek karmaşıklığını $O(\min(m, n))$ seviyesine indirger.

## Big-O Karmaşıklığı
- **Zaman Karmaşıklığı:** $O(m \times n)$, burada $m$ ve $n$ iki metnin uzunluğudur.
- **Bellek Karmaşıklığı:** $O(\min(m, n))$, optimize edilmiş satır kaydırma tekniği sayesinde.

## Kullanım Örneği
```python
from solution import levenshtein_distance

distance = levenshtein_distance("kitten", "sitting")
print(distance)  # Çıktı: 3
```
