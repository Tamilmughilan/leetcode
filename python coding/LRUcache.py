from collections import OrderedDict

class LRUCache:

    def __init__(self,capacity):

        self.capacity = capacity
        self.cache = OrderedDict()

    
    def get(self, key):

        if key in self.cache:

            self.cache.move_to_end(key)
            return self.cache[key]
        
        return -1
    
    def put(self, key, value):

        if key in self.cache:

            self.cache.move_to_end(key)
        
        self.cache[key] = value

        if len(self.cache) > self.capacity:

            self.cache.popitem(last=False)

lru_cache = LRUCache(3)

lru_cache.put(1,1)
lru_cache.put(2,2)
lru_cache.put(3,3)

print(lru_cache.get(1))