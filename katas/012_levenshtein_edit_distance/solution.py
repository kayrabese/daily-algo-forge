"""
Levenshtein Edit Distance (DP) Çözümü
"""

from typing import List


def levenshtein_distance(str1: str, str2: str) -> int:
    """
    İki metin arasındaki Levenshtein (düzenleme) mesafesini hesaplar.
    Bellek optimizasyonu için tüm matris yerine sadece iki satır (önceki ve güncel) tutar.
    
    Zaman Karmaşıklığı: O(m * n)
    Bellek Karmaşıklığı: O(min(m, n))
    """
    # Bellek optimizasyonu için str1 her zaman daha kısa olan seçilebilir
    if len(str1) > len(str2):
        str1, str2 = str2, str1

    m = len(str1)
    n = len(str2)

    # Sadece iki satır tutmak için listeyi başlat
    previous_row: List[int] = list(range(m + 1))
    current_row: List[int] = [0] * (m + 1)

    for j in range(1, n + 1):
        current_row[0] = j
        for i in range(1, m + 1):
            cost = 0 if str1[i - 1] == str2[j - 1] else 1
            current_row[i] = min(
                previous_row[i] + 1,      # Silme
                current_row[i - 1] + 1,     # Ekleme
                previous_row[i - 1] + cost  # Değiştirme
            )
        # Satırları güncelle
        previous_row, current_row = current_row, previous_row

    return previous_row[m]
