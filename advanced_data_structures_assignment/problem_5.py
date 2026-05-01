from collections import OrderedDict


class LRUCache:
    def __init__(self, size):
        self.size = size
        self.cache = OrderedDict()

    def access(self, key):
        if key in self.cache:
            self.cache.move_to_end(key)
        else:
            self.cache[key] = True
            if len(self.cache) > self.size:
                self.cache.popitem(last=False)

    def current_cache(self):
        return list(self.cache.keys())

