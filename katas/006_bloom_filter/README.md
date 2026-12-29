# Bloom Filter Olasılıksal Küme

## Problem Özeti
Bloom Filter, bir elemanın bir kümenin üyesi olup olmadığını test etmek için kullanılan, bellek açısından çok verimli bir olasılıksal veri yapısıdır. "False negative" (yanlış negatif) asla üretmez (yani bir eleman kümedeyse kesinlikle orada olduğunu söyler), ancak küçük bir ihtimalle "false positive" (yanlış pozitif) üretebilir (bir eleman kümede olmadığı halde varmış gibi gösterebilir).

## Yaklaşım
- Belirtilen boyutta sıfırlardan oluşan bir bit dizisi (liste) tutulur.
- Kullanıcı tarafından sağlanan çoklu hash fonksiyonları yardımıyla her eleman için birden fazla indeks hesaplanır.
- Ekleme (`add`) işleminde ilgili indekslerdeki bitler 1 yapılır.
- Üyelik testinde (`__contains__`) ilgili indekslerin tümünün 1 olup olmadığı kontrol edilir. Eğer herhangi biri 0 ise eleman kesinlikle yoktur.

## Big-O Zaman ve Bellek Karmaşıklığı
- **Zaman Karmaşıklığı:** Ekleme ve sorgulama işlemleri kullanılan hash fonksiyonu sayısına ($k$) bağlı olarak $O(k)$ sürede çalışır.
- **Bellek (Uzay) Karmaşıklığı:** $O(m)$ (burada $m$ bit dizisinin boyutudur). Sabit bellek tüketimi sağlar.

## Kullanım Örneği
```python
from solution import BloomFilter

# Örnek hash fonksiyonları
h1 = lambda x: hash(x)
h2 = lambda x: hash(x) ^ 0x5bf03635

bf = BloomFilter(size=1024, hash_functions=[h1, h2])
bf.add("veri_bilimi")

print("veri_bilimi" in bf) # True
print("yapay_zeka" in bf)  # False (ya da düşük ihtimalle True)
```
