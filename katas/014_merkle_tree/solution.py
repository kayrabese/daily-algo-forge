import hashlib
from typing import List, Tuple, Optional


def sha256_hash(data: bytes) -> bytes:
    """SHA-256 hash fonksiyonu."""
    return hashlib.sha256(data).digest()


class MerkleTree:
    def __init__(self, transactions: List[bytes]):
        if not transactions:
            raise ValueError("Transactions list cannot be empty")
        self.transactions = [sha256_hash(tx) for tx in transactions]
        self.tree: List[List[bytes]] = []
        self._build_tree()

    def _build_tree(self) -> None:
        current_level = self.transactions
        self.tree.append(current_level)

        while len(current_level) > 1:
            next_level = []
            for i in range(0, len(current_level), 2):
                left = current_level[i]
                # Eğer tek sayıdaysa, son eleman kendisiyle birleştirilir (Bitcoin standardı)
                right = current_level[i + 1] if i + 1 < len(current_level) else left
                combined = sha256_hash(left + right)
                next_level.append(combined)
            self.tree.append(next_level)
            current_level = next_level

    def get_root(self) -> bytes:
        """Merkle kökünü (root) döndürür."""
        return self.tree[-1][0]

    def get_proof(self, index: int) -> List[Tuple[str, bytes]]:
        """
        Belirli bir indexteki veri için üyelik kanıtı (audit proof) üretir.
        Her adımda (konum, kardeş_hash) ikilisi döner. Konum: 'left' veya 'right'.
        """
        if index < 0 or index >= len(self.transactions):
            raise IndexError("Transaction index out of range")

        proof = []
        current_index = index

        for level_idx in range(len(self.tree) - 1):
            level = self.tree[level_idx]
            is_right_node = current_index % 2 == 1
            peer_index = current_index - 1 if is_right_node else current_index + 1

            if peer_index < len(level):
                peer_hash = level[peer_index]
            else:
                # Tek sayıda eleman varsa kendisini eş olarak alır
                peer_hash = level[current_index]

            position = "left" if is_right_node else "right"
            proof.append((position, peer_hash))

            current_index //= 2

        return proof

    @staticmethod
    def verify_proof(tx_data: bytes, proof: List[Tuple[str, bytes]], root: bytes) -> bool:
        """Bir Merkle kanıtının doğruluğunu kontrol eder."""
        current_hash = sha256_hash(tx_data)

        for position, peer_hash in proof:
            if position == "left":
                # Kardeş solda, mevcut hash sağda
                current_hash = sha256_hash(peer_hash + current_hash)
            elif position == "right":
                # Mevcut hash solda, kardeş sağda
                current_hash = sha256_hash(current_hash + peer_hash)
            else:
                return False

        return current_hash == root
