# Daily Algo Forge

Her gün otomatik olarak yeni bir **Algoritma, Veri Yapısı, Sistem Tasarımı veya Python Mühendislik Katası** üreten, `pytest` kalite kapısından geçirip arşive ekleyen otonom depo.

## Nasıl Çalışır?

1. **GitHub Actions** TR saatiyle `08:00–23:00` arasında saatlik kontrol yapar; script her gün **8–12 arasında değişken bir hedef** seçerek commit'leri gün içine doğal olarak yayar (ve 0–2 dk rastgele gecikme ekler).
2. `scripts/generate_kata.py`, `topics.json` dosyasındaki sıradaki `pending` konuyu seçer. (Liste biterse Gemini API ile daha önce işlenmemiş yeni bir konu otomatik üretir.) Birincil model (`gemini-2.5-flash-lite`) `429`/`503` verirse otomatik olarak yedek modele (`gemini-2.5-flash`) geçer; tüm modellerde kota dolarsa hata vermeden temiz biçimde durur.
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
- **[Merkle Tree & Veri Bütünlüğü Kanıtı](./katas/014_merkle_tree/)** `Cryptography & Systems` · `Hard` — SHA-256 tabanlı Merkle kökü oluşturma, üyelik kanıtı (audit proof) üretme ve doğrulama.
- **[LFU Cache (O(1) Frekans Tabanlı Önbellek)](./katas/013_lfu_cache/)** `Data Structures` · `Hard` — En az sıklıkta kullanılan öğeyi O(1) sürede tahliye eden LFU Cache implementasyonu.
- **[Levenshtein Edit Distance (DP)](./katas/012_levenshtein_edit_distance/)** `Dynamic Programming` · `Medium` — İki metin arasındaki minimum ekleme, silme ve değiştirme mesafesini bellek optimize DP ile hesaplama.
- **[Sıfırdan Binary Min-Heap](./katas/011_min_heap_priority_queue/)** `Data Structures` · `Medium` — heapq kullanmadan dizi tabanlı sift-up/sift-down operasyonlarıyla ikili yığın implementasyonu.
- **[Sliding Window Log Rate Limiter](./katas/010_sliding_window_log_limiter/)** `System Design` · `Medium` — Kayan pencere mantığıyla kullanıcı bazlı istek sınırlama ve kalan kota raporlama.
- **[Disjoint Set Union (Path Compression + Union by Rank)](./katas/009_union_find_dsu/)** `Data Structures` · `Medium` — Bağlı bileşen analizi ve döngü tespiti için optimize edilmiş Birleştir-Bul veri yapısı.
- **[Circuit Breaker Dayanıklılık Deseni](./katas/008_circuit_breaker/)** `System Design` · `Medium` — CLOSED, OPEN ve HALF_OPEN durum geçişlerine sahip mikroservis devre kesici implementasyonu.
- **[Kahn Algoritması ile Topolojik Sıralama](./katas/007_topological_sort_dag/)** `Graphs` · `Medium` — Bağımlılık çözümleme ve döngü (cycle) tespiti yapan DAG topolojik sıralayıcı.
- **[Bloom Filter Olasılıksal Küme](./katas/006_bloom_filter/)** `Data Structures` · `Medium` — Çoklu hash fonksiyonları ve bit dizisi ile düşük bellekli üyelik testi yapan Bloom Filter.
- **[Dijkstra En Kısa Yol Algoritması](./katas/005_dijkstra_shortest_path/)** `Graphs` · `Medium` — Min-heap (heapq) kullanarak ağırlıklı yönlü graflarda en kısa yol ve rota rekonstrüksiyonu.
- **[Consistent Hashing Ring](./katas/004_consistent_hashing_ring/)** `Distributed Systems` · `Hard` — Sanal düğümler (virtual nodes) ile dengeli yük dağılımı yapan tutarlı özetleme halkası.
- **[Token Bucket Rate Limiter](./katas/003_token_bucket_rate_limiter/)** `System Design` · `Medium` — API trafiğini sınırlamak için deterministik zaman enjeksiyonlu Token Bucket hız sınırlayıcı.
- **[Trie & Prefix Autocomplete Engine](./katas/002_trie_autocomplete/)** `Data Structures` · `Medium` — Kelime ekleme, arama, önek kontrolü ve frekans sıralı otomatik tamamlama destekleyen Trie yapısı.
- **[LRU Cache (O(1) Get & Put)](./katas/001_lru_cache/)** `Data Structures` · `Medium` — Çift yönlü bağlı liste ve hash map kullanarak O(1) zaman karmaşıklığında çalışan LRU Cache implementasyonu.
