class BitFlags:
    def __init__(self, n):
        if n <= 0:
            raise ValueError("n должно быть положительным")
        self.n = n
        self.data = [0] * ((n + 31) // 32)

    def _check_index(self, index):
        if index < 0 or index >= self.n:
            raise IndexError("Index вышел за пределы")

    def add(self, index):
        self._check_index(index)
        block = index // 32
        bit = index % 32
        self.data[block] |= (1 << bit)

    def remove(self, index):
        self._check_index(index)
        block = index // 32
        bit = index % 32
        self.data[block] &= ~(1 << bit)

    def contains(self, index):
        self._check_index(index)
        block = index // 32
        bit = index % 32
        return (self.data[block] & (1 << bit)) != 0

    def count(self):
        total = 0
        for block in self.data:
            b = block
            while b:
                total += b & 1
                b >>= 1
        return total

    def clear(self):
        for i in range(len(self.data)):
            self.data[i] = 0

    def union(self, other):
        if self.n != other.n:
            raise ValueError("Разные размеры")

        result = BitFlags(self.n)

        for i in range(len(self.data)):
            result.data[i] = self.data[i] | other.data[i]

        return result

    def intersection(self, other):
        if self.n != other.n:
            raise ValueError("Разные размеры")

        result = BitFlags(self.n)

        for i in range(len(self.data)):
            result.data[i] = self.data[i] & other.data[i]

        return result