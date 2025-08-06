#AUTHOR : Tanushree Panneer Selvam
#Greedy Method as approximation for 0/1 Knapsack problem 

class Knapsack:
    def __init__(self,value,weights,max_weight):
        self.v = value
        self.weight= weights
        self.max = max_weight
        self._ratio()
        self.table = []
        for i in range(len(self.v)):
            self.table.append((self.v[i],self.weight[i],self.ratio[i]))

    
    def _ratio(self):
        self.ratio = []
        for i in range(len(self.v)):
            self.ratio.append(self.v[i]/self.weight[i])
        return

    def greedy_approx(self):
        self.table.sort(key = lambda x : x[2],reverse = True)
        self.knapsack = []
        curr_weight = self.max
        for i in range(len(self.table)):
            curr_weight -= self.table[i][1]
            if curr_weight >= 0:
                self.knapsack.append(self.table[i])
        sum = 0
        for i in self.knapsack:
            sum += i[0]
        print("Knapsack value is", sum)

if __name__ == '__main__':
    values = [24,28,25,18]
    weights = [12,10,15,9]
    max_weight = 38
    kp = Knapsack(values,weights,max_weight)
    kp.greedy_approx()




