# Trie & Prefix Autocomplete Engine

## Problem Özeti
Bu kata, metin tabanlı arama motorlarında ve klavye tahmin sistemlerinde yaygın olarak kullanılan **Trie (Prefix Tree)** veri yapısının sıfırdan uygulanmasını kapsar.

Sistemin desteklemesi gereken temel operasyonlar:
1. **Kelime Ekleme (Insert):** Belirli bir kelimeyi ve isteğe bağlı kullanım frekansını (varsayılan: 1) Trie yapısına ekler. Aynı kelime tekrar eklenirse frekanslar toplanır.
2. **Kelime Arama (Search):** Tam olarak eşleşen kelimenin Trie içinde geçip geçmediğini döner.
3. **Önek Kontrolü (Starts With):** Verilen bir önek ile başlayan herhangi bir kelime olup olmadığını kontrol eder.
4. **Otomatik Tamamlama (Autocomplete):** Verilen öneke sahip kelimeleri bulur. Sonuçları öncelikli olarak **frekansa göre azalan**, frekanslar eşitse **alfabetik olarak artan** düzende sıralar ve belirtilen limit kadarını döndürür.

## Yaklaşım
- **TrieNode Sınıfı:** Her düğüm alt düğümleri tutan bir `children` sözlüğü (`dict`), kelimenin sonu olup olmadığını belirten `is_end_of_word` bayrağı, `frequency` değeri ve kelimenin kendisini (`word`) saklar.
- **Arama ve Ekleme:** O(M) karmaşıklığı ile çalışır (M = kelime uzunluğu).
- **Otomatik Tamamlama:** Önek düğümüne ulaşıldıktan sonra alt ağaçta Derinlik Öncelikli Arama (DFS) yapılarak eşleşen tüm kelimeler toplanır ve Python'ın Timsort algoritmasıyla sıralanır.

## Big-O Zaman ve Bellek Karmaşıklığı
- **Zaman Karmaşıklığı:**
  - `insert(word)`: $O(M)$ (M: Kelime uzunluğu)
  - `search(word)`: $O(M)$
  - `starts_with(prefix)`: $O(P)$ (P: Önek uzunluğu)
  - `autocomplete(prefix, limit)`: $O(P + N \log N)$ (P: Önek uzunluğu, N: Önek ile eşleşen toplam kelime sayısı)
- **Bellek (Space) Karmaşıklığı:** $O(TOTAL\_CHARS \times \Sigma)$ ($\Sigma$: Alfabe boyutu, toplam karakter sayısı).

## Kullanım Örneği
```python
from solution import Trie

trie = Trie()
trie.insert("apple", 5)
trie.insert("app", 10)
trie.insert("application", 15)

print(trie.search("apple"))         # Çıktı: True
print(trie.starts_with("app"))       # Çıktı: True
print(trie.autocomplete("app", 2))  # Çıktı: ['application', 'app']
```
