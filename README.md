# Daily Algo Forge

Her gün otomatik olarak yeni bir **Algoritma, Veri Yapısı, Sistem Tasarımı veya Python Mühendislik Katası** üreten, `pytest` kalite kapısından geçirip arşive ekleyen otonom depo.

## Nasıl Çalışır?

1. **GitHub Actions** günde 3 kez (TR saatiyle `11:00`, `16:00`, `21:00`) tetiklenir.
2. `scripts/generate_kata.py`, `topics.json` dosyasındaki sıradaki `pending` konuyu seçer. (Liste biterse Gemini API ile daha önce işlenmemiş yeni bir konu otomatik üretir.)
3. Gemini API üzerinden:
   - `solution.py` (sadece Python 3.11 standart kütüphanesi)
   - `test_solution.py` (en az 4 birim testi + uç durumlar)
   - `README.md` (problem tanımı, zaman/bellek karmaşıklığı ve mülakat notları)
   dosyalarını üretir.
4. `pytest` testleri başarısız olursa hatayı modele geri gönderip kendi kendini düzeltir (self-healing, en fazla 3 deneme).
5. Tüm testler geçerse `README.md` ve `topics.json` güncellenir ve `main` dalına commit atılır.

## Kurulum (GitHub Secrets)

Repo ayarlarından **Settings → Secrets and variables → Actions** altına aşağıdakileri ekle:

| Secret Adı | Zorunlu mu? | Açıklama |
| --- | --- | --- |
| `GEMINI_API_KEY` | Evet | Google AI Studio Gemini API anahtarı |
| `COMMIT_EMAIL` | Önerilen | GitHub hesabına bağlı e-posta (contribution grafiğinde yeşil görünmesi için) |
| `COMMIT_NAME` | Opsiyonel | Commit yazarı adı (varsayılan: GitHub kullanıcı adın) |

## Tamamlanan Katalar

<!-- KATA_LIST -->
- **[Trie & Prefix Autocomplete Engine](./katas/002_trie_autocomplete/)** `Data Structures` · `Medium` — Kelime ekleme, arama, önek kontrolü ve frekans sıralı otomatik tamamlama destekleyen Trie yapısı.
- **[LRU Cache (O(1) Get & Put)](./katas/001_lru_cache/)** `Data Structures` · `Medium` — Çift yönlü bağlı liste ve hash map kullanarak O(1) zaman karmaşıklığında çalışan LRU Cache implementasyonu.
