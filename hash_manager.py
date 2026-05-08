from hash_algorithm import HashAlgorithm


class HashManager:
    def __init__(self):
        self.algorithm = None

    def set_algorithm(self, algorithm: HashAlgorithm):
        self.algorithm = algorithm

    def generate_hash(self, text: str) -> str:
        if self.algorithm is None:
            return "Algoritma hash belum dipilih!"

        return self.algorithm.hash(text)