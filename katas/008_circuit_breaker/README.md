# Circuit Breaker Dayanıklılık Deseni (System Design)

## Problem Özeti
Mikroservis mimarilerinde dış servis bağımlılıklarının kesintiye uğraması durumunda sistemin çökmesini engellemek için **Circuit Breaker (Devre Kesici)** deseni kullanılır. Bu desen 3 temel durumda çalışır:
- **CLOSED (Kapalı):** İstekler normal bir şekilde servise iletilir. Belirlenen eşik değerinde hata alınırsa durum **OPEN** olur.
- **OPEN (Açık):** Servise istek gönderilmeden doğrudan hata fırlatılır. Zaman aşımı (`recovery_timeout`) süresi dolunca durum **HALF_OPEN** olur.
- **HALF_OPEN (Yarı Açık):** Servisin iyileşip iyileşmediğini test etmek için sınırlı sayıda isteğe izin verilir. Başarılı olursa **CLOSED**, başarısız olursa tekrar **OPEN** olur.

## Yaklaşım
- Durum ve zaman yönetimi `time_fn` enjeksiyonu ile test edilebilir hale getirilmiştir.
- `CircuitState` enum yapısı ile durumlar netleştirilmiştir.
- Standart Python `Exception` mekanizmaları kullanılarak sıfır dış bağımlılıkla implementasyon sağlanmıştır.

## Big-O Karmaşıklığı
- **Zaman Karmaşıklığı:** O(1) - Durum kontrolü ve çağrı yönlendirme sabit zamanda çalışır.
- **Alan / Bellek Karmaşıklığı:** O(1) - Sadece sayaçlar ve durum değişkenleri tutulur.

## Kullanım Örneği
```python
from solution import CircuitBreaker

cb = CircuitBreaker(failure_threshold=3, recovery_timeout=5.0)

try:
    result = cb.call(external_service_call, arg1, arg2)
except Exception as e:
    print(f"Hata yakalandı: {e}")
```
