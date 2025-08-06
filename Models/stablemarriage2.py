def women_pref_check(w,om,nm,w_pref):
    om_rank = w_pref[w].index(om+1)
    nm_rank = w_pref[w].index(nm+1)
    return om_rank<nm_rank

def stableMarriage(m_pref,w_pref,n):
    free = n
    m_free = [False for i in range(n)]
    w_pair = [-1 for i in range(n)]

    while free > 0:
        om = 0
        while om < n:
            if m_free[om] is False:
                break
            om+=1
        
        i = 0
        while i<n and m_free[om] is False:
            w = m_pref[om][i]-1

            if w_pair[w] == -1:
                w_pair[w] = om
                m_free[om] = True
                free-=1
                break
            else:
                nm = w_pair[w]
                if women_pref_check(w,om,nm,w_pref):
                    i+=1
                else:
                    w_pair[w] = om
                    m_free[om] = True
                    m_free[nm] = False
                    i+=1
        continue
    return m_free,w_pair



if __name__ == "__main__":
    w_pref = [[1,3,2],[3,2,1],[2,1,3]]
    m_pref = [[3,2,1],[3,2,1],[3,2,1]]
    m_free,w_pair = stableMarriage(w_pref,m_pref,3)

