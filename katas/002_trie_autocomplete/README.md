# Trie & Prefix Autocomplete Engine

## Problem Özeti
Bu kata, metin arama motorlarında ve klavye öneri sistemlerinde yaygın olarak kullanılan **Trie (Önek Ağacı)** veri yapısının Python ile gerçekleştirilmesini kapsar. Sistem; kelime ekleme, tam arama, önek kontrolü ve frekans ağırlıklı otomatik tamamlama (autocomplete) işlemlerini desteklemelidir.

## Yaklaşım
- Her düğüm (`TrieNode`) çocuk düğümleri tutan bir sözlük (`children`), kelime bitiş bayrağı (`is_end_of_word`), kelimenin frekansı (`frequency`) ve kelimenin kendisini (`word`) barındırır.
- Aynı kelime tekrar eklendiğinde frekans değerleri toplanır.
- Otomatik tamamlama için verilen önek düğümüne ulaşıldıktan sonra Derinlemesine Arama (DFS) ile alt ağaçtaki tüm geçerli kelimeler toplanır.
- Sonuçlar önce yüksek frekansa göre azalan, frekansların eşit olması durumunda ise alfabetik (artan) sıraya göre sıralanır.

## Big-O Zaman ve Bellek Karmaşıklığı
- **Ekleme (`insert`)**: $O(m)$ - $m$: Kelimenin uzunluğu.
- **Arama / Önek Kontrolü (`search` / `starts_with`)**: $O(m)$ - $m$: Aranan metnin uzunluğu.
- **Otomatik Tamamlama (`autocomplete`)**: $O(p + k \log k)$ - $p$: Önek uzunluğu, $k$: Eşleşen kelime sayısı.
- **Bellek (Space)**: $O(N \times M \times \Sigma)$ - $N$ kelime sayısı, $M$ ortalama kelime uzunluğu, $\Sigma$ alfabenin boyutu.

## Kullanım Örneği
```python
from solution import TrieAutocomplete

trie = TrieAutocomplete()
trie.insert("elma", 10)
trie.insert("elmas", 5)
trie.insert("ekmek", 8)

print(trie.autocomplete("el", limit=2))
# Çıktı: ['elma', 'elmas']
```
