
def count_bits(bin):
    count = 0
    while bin:
        bin &= bin - 1
        count += 1
    print(count)
        


bin = 23999
count_bits(bin)