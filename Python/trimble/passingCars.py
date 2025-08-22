def passingCars(cars):
    
    going = 0
    coming = 0
    for car in cars:
        if car == 0:
            going += 1
        else:
            coming += going
    
    return coming

cars  = [1,0,1,0,1,1,0,1]
print(passingCars(cars))