# Token Bucket Rate Limiter

## Problem Özeti
Bu kata, dağıtık sistemlerde ve API ağ geçitlerinde yaygın olarak kullanılan **Token Bucket (Jeton Kovası)** algoritmasının Python ile gerçekleştirilmesini amaçlar. Sınırlayıcı, belirlenen kapasiteye kadar jeton depolar ve belirli bir dolum hızında (refill rate) jetonları yeniler.

## Yaklaşım
- **Deterministik Zaman Enjeksiyonu:** Test edilebilirliği artırmak ve `time.sleep` bağımlılığından kaçınmak için sınıf yapıcısına bir `time_func` (zaman fonksiyonu) enjekte edilir.
- **Lazy Refill (Tembel Dolum):** Jetonlar arkaplanda sürekli bir thread ile doldurulmak yerine, her `consume` veya `get_token_count` çağrısında geçen süre hesaplanarak anlık olarak güncellenir.

## Big-O Karmaşıklığı
- **Zaman Karmaşıklığı:** $O(1)$ - Her istek sabit sayıda aritmetik işlem içerir.
- **Bellek Karmaşıklığı:** $O(1)$ - Sadece durum değişkenlerini tutar.

## Kullanım Örneği
```python
from solution import TokenBucketRateLimiter

# Kapasite: 10 jeton, Saniyede 2 jeton dolum hızı
limiter = TokenBucketRateLimiter(capacity=10, refill_rate=2.0)

if limiter.consume(5):
    print("İstek başarılı!")
else:
    print("Hız sınırı aşıldı (Rate limit exceeded)!")
```
