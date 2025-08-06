def women_pref(w,m1,m,w_pref):
    m1_rank = w_pref[w].index(m1+1)
    m_rank = w_pref[w].index(m+1)
    return m1_rank < m_rank

def stableMarriage(m_pref,w_pref,n):
    w_pair = [-1 for i in range(n)]
    m_free = [False for i in range(n)]
    free = n
    while free > 0:
        m = 0
        while m < n:
            if m_free[m] is False:
                break
            m+=1
        
        i=0
        while i < n and m_free[m] is False:
            w = m_pref[m][i]-1

            if  w_pair[w] == -1:
                w_pair[w] = m
                m_free[m] = True
                free -=1
                break
            else:
                m1 = w_pair[w]

                if women_pref(w,m1,m,w_pref):
                    i+=1
                else:
                    w_pair[w] = m
                    m_free[m] = True
                    m_free[m1] = False
                    i+=i
        
        continue
    return m_free,w_pair

def print_pairs(m_free,w_pair):
    print("women \t\t men")
    for i in range(len(m_free)):
        print(i+1,'\t\t',w_pair[i]+1)

if __name__=='__main__':
    w_pref = [[1,3,2],[3,2,1],[2,1,3]]
    m_pref = [[3,2,1],[3,2,1],[3,2,1]]
    m_free,w_pair = stableMarriage(m_pref,w_pref,3)
    print_pairs(m_free,w_pair)

