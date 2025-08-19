def street_state(n,m,lights):

    seen_states = {}
    day = 0

    
    while day < m:
        state_tup = tuple(lights)

        if state_tup in seen_states:

            cycle = day - seen_states[state_tup]
            remaining = (m-day)%cycle
            return street_state(n,remaining,lights)

        seen_states[state_tup] = day

        temp = lights[:]

        for i in range(n) :

            left = temp[i-1] if i > 0 else 0
            right = temp[i+1] if i < n-1 else 0

            lights[i] = 1 if left == right else 0
        
        day += 1

    return lights

    

n = 8
lights = '11101111'
days = 2

print(street_state(n,days,list(lights)))