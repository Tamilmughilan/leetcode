
from collections import Counter

def findAnagrams(s: str, p: str) -> list[int]:
    if len(p) > len(s): return []
    res = []
    p_count = Counter(p)
    window = Counter(s[:len(p)])
    if window == p_count:
        res.append(0)
    for i in range(len(p), len(s)):
        window[s[i]] += 1
        window[s[i - len(p)]] -= 1
        if window[s[i - len(p)]] == 0:
            del window[s[i - len(p)]]
        if window == p_count:
            res.append(i - len(p) + 1)
    return res
