def light_state(n,lights,days):

    curr = list(lights)

    for day in range(days):

        temp = ['0']*n

        for i in range(n):

            left = curr[i-1] if i > 0 else 0
            right = curr[i+1] if i < n-1 else 0

            if left == right:
                temp[i] = '1'
            else:
                temp[i] = '0'
        
        curr = temp
    
    return ''.join(curr)
    


n = 8
lights = '11101111'
days = 2

print(light_state(n,lights,days))
