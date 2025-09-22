class HashTable:
    def _init_(self, size):
        self.size = size
        self.table = [[] for _ in range(self.size)]
    def _hash(self, key):
        return sum(ord(char) for char in key) % self.size
    def insert(self, key, value):
        hash_value = self._hash(key)
        for i, (k, v) in enumerate(self.table[hash_value]):
            if k == key:
                self.table[hash_value][i] = (key, value)
                return
            self.table[hash_value].append((key, value))
    def search(self, key):
        hash_value = self._hash(key)
        for k, v in self.table[hash_value]:
            if k == key:
                return v
        return None
    def delete(self, key):
        hash_value = self._hash(key)
        for i, (k, v) in enumerate(self.table[hash_value]):
            if k == key:
               del self.table[hash_value][i]
               return True
        return False



class HashTable:
    def _init_(self, size):
         self.size = size
         self.table = [[] for _ in range(self.size)]
    def _hash(self, key):
         return sum(ord(char) for char in key) % self.size
    def insert(self, key, value):
        hash_value = self._hash(key)
        for i, (k, v) in enumerate(self.table[hash_value]):
             if k == key:
                self.table[hash_value][i] = (key, value)
        return
                self.table[hash_value].append((key, value))
    def search(self, key):
        hash_value = self._hash(key)
        for k, v in self.table[hash_value]:
            if k == key:
                return v
        return None
    def delete(self, key):
         hash_value = self._hash(key)
        for i, (k, v) in enumerate(self.table[hash_value]):
            if k == key:
               del self.table[hash_value]
            return True
        return False
    def resize(self):
old_table = self.table
self.size *= 2
self.table =[[] for _init range(self.size)]
    for bucket in old_table:
        for key, value in bucket:
            self.insert(key, value)


def simple_hash_function(s):
    return sum(ord(char) for char in s)
print(f"Хеш-значения для 'Hello': {simple_hash_function('hello')}")
print(f"Хеш-значение для 'world': {simple_hash_function('world')}")


class CustomDictionary:
    def _init_(self, size):
        self.size = size
        self.table = [[] for _in range(self.size)]
    def _hash(self, key):
        return sum(ord(char) for char in key) % self.size
    def add_element(self,key):
        hash_value_for_storage = sum(ord(char) for char in key)
        bucket_index = self._hash(key)
        for i, (k, v) in enumerate(self.table[bucket_index]):
            if k == key:
                self.table[bucket_index][i] = (key,hash_value_for_storage)
                return
        self.table[bucket_index].append((key, hash_value_for_storage))
    def get_value(self, key):
        bucket_index = self._hash (key)
        for k, v in self.table[bucket_index]:
            if k == key:
                return v
        return None
my_dict = CustomDictionary()
my_dict.add_element("banana")
my_dict.add_element("apple")
my_dict.add_element("cherry")
print(f"apple: {my_dict.get_value('apple')}")
print(f"banana: {my_dict.get_value('banana')}")
print(f"grape: {my_dict.get_value('grape')}")