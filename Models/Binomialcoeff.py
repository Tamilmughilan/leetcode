def binomialCoeffDP(n, k):
   memset = [-1 for x in range(n+1)]
   memset[0] = 1
   memset[1] = 1

   for i in range(2,n+1):
       memset[i] = i*memset[i-1]
  
   return (memset[n]/(memset[k]*memset[n-k]))

if __name__ == "__main__":
   n = int(input("Enter n: "))
   k = int(input("Enter k: "))

   answer = binomialCoeffDP(n, k)
   print(answer)
