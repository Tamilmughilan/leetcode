def houseCap(people,houses):
    assigned = 0

    for person in people:

        assigne_hse = False
        for i,capacity in enumerate(houses):
            if capacity >= person:
                houses[i] -= person
                assigne_hse = True
                assigned += 1
                break
        
        if not assigne_hse:
            continue
    
    return len(people)-assigned

people = [3, 4, 22, 1, 5]
houses = [5, 3, 4, 2, 6]
print(houseCap(people,houses))
