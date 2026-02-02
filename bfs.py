

from collections import defaultdict


class Graph:


    def __init__(self):


        self.graph = defaultdict(list)

    def addEdge(self, u, v):
        self.graph[u].append(v)

    def BFS(self, s):

        visited = [False] * (max(self.graph) + 1)

      
        queue = []

       
        queue.append(s)
        visited[s] = True

        while queue:

           
            s = queue.pop(0)
            print(s, end=" ")

            
            for i in self.graph[s]:
                if not visited[i]:
                    queue.append(i)
                    visited[i] = True


if __name__ == '__main__':

   
    g = Graph()
    a=int(input("Number of edges"))
    for i in range(a):
        h=int(input("Enter start node"))
        d=int(input("Enter end node"))
        g.addEdge(h,d)
    
    f=int(input("enter goal node"))
    g.BFS(5)

