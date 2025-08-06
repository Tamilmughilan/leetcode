def sortGraph(graph):
  '''
  input: graph
  output: sorted graph
  '''
  sortedGraph = sorted(graph,key = lambda x:x[2])
  return sortedGraph

parent = {}

def setParent(x):
  '''
  input: range
  output: modifies the parent
  '''
  global parent

  for i in range(x+1):
    parent[i]=i

def printParent():
  global parent

  for key in parent:
    print(key,parent[key])

def find(node):
  '''
  input: node
  output: parent of node
  '''
  global parent
  if parent[node] != node:
    find(parent[node])

  else: return node

def union(node1,node2):
  '''
  makes node2 the parent of node1
  '''

  global parent
  parent[find(node1)]=find(node2)

def kruskals(graph):
  ''''
  input: graph
  output: mst nodes and the distance
  '''



  distance = 0
  
  #sort the graph
  sortedGraph = sortGraph(graph)

  #set the parent
  node0list = [node[0] for node in graph]
  max_node0 = max(node0list)

  node1list = [node[1] for node in graph]
  max_node1 = max(node1list)

  max_node = max(max_node1,max_node0)
  print(max_node)

  setParent(max_node)
  
  counter = 0

  while counter<max_node:

    

    node1 = sortedGraph[counter][0]
    node2 = sortedGraph[counter][1]
    distance_ = sortedGraph[counter][2]

    #find the parents
    parent1 = find(node1)
    parent2 = find(node2)

    #joining the nodes if they have differnt parents
    if parent1 != parent2:
      counter+=1

      print(node1,node2,'---->',distance_)
      distance+=distance_

      union(node1,node2)
    
  print(f'total distance is {distance}')

if __name__ == '__main__':

  graph = [
      [0, 1, 4],  # Edge from node 0 to node 1 with weight 4
      [0, 2, 8],  # Edge from node 0 to node 2 with weight 8
      [1, 2, 7],  # Edge from node 1 to node 2 with weight 7
      [1, 3, 9],  # Edge from node 1 to node 3 with weight 9
      [2, 3, 2]   # Edge from node 2 to node 3 with weight 2
  ]


  kruskals(graph)

  
  

