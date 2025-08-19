def are_isomorphic(s1,s2):

    if len(s1) != len(s2):
        return False
    
    s1_s2 = {}
    s2_s1 = {}

    for c1,c2 in zip(s1,s2):
        if (c1 in s1_s2 and s1_s2[c1] != c2) or (c2 in s2_s1 and s2_s1[c2] != c1):
            return False
        s1_s2[c1] = c2
        s2_s1[c2] = c1

    return True


print(are_isomorphic("egg", "add"))  
print(are_isomorphic("foo", "bar"))  
print(are_isomorphic("paper", "title"))