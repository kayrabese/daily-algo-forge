# Sliding Window Log Rate Limiter

## Problem Özeti
Dağıtık sistemlerde veya API Gateway'lerde aşırı yüklenmeyi önlemek için istek sınırlaması (Rate Limiting) hayati önem taşır. Bu kata, **Kayan Pencere Loglama (Sliding Window Log)** algoritmasını kullanarak kullanıcı bazlı istekleri sınrlayan ve anlık kalan kotalarını raporlayan thread-safe olmasa da bellek açısından optimize edilmiş bir Python sınıfı tasarlamanızı bekler.

## Yaklaşım
- Her istemci (`client_id`) için zaman damgalarının (`timestamps`) tutulduğu bir liste saklanır.
- Yeni bir istek geldiğinde, mevcut zamandan pencere boyutu (`window_size`) çıkarılarak pencere başlangıcı bulunur.
- Pencere başlangıcından daha eski olan loglar listeden temizlenir.
- Kalan log sayısı izin verilen sınırdan (`limit`) azsa, istek onaylanır ve mevcut zaman damgası listeye eklenir; aksi halde reddedilir.
- Test edilebilirlik adına gerçek zaman (`time.sleep`) yerine enjekte edilebilir bir saat fonksiyonu (`time_func`) kullanılır.

## Big-O Zaman ve Bellek Karmaşıklığı
- **Zaman Karmaşıklığı:** Her istek için $O(N)$, burada $N$ pencere içerisindeki geçerli log sayısıdır. Eski loglar silindikçe liste boyutu limit ile sınırlı kalır, bu nedenle pratikte $O(1)$ kabul edilebilir.
- **Bellek Karmaşıklığı:** $O(U \times L)$ - $U$ aktif kullanıcı sayısı, $L$ ise kullanıcı başına tutulan maksimum limit sayısıdır.

## Kullanım Örneği
```python
from solution import SlidingWindowRateLimiter

# Dakikada (60 sn) en fazla 5 istek
limiter = SlidingWindowRateLimiter(limit=5, window_size=60.0)

allowed, remaining = limiter.is_allowed("user_123")
print(f"İzin: {allowed}, Kalan Kota: {remaining}")
```
