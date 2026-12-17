# Experiment - 2
# Implement the BFS - DFS for Route solving problem

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': ['G'],
    'E': ['H'],
    'F': ['I'],
    'G': [],
    'H': ['J'],
    'I': [],
    'J': []
}


from collections import deque

def bfs(graph, start, goal):
    
    queue = deque([[start]])     
    visited = set()            
    nodes_explored = 0          

    while queue:                       
        path = queue.popleft()        
        current = path[-1]               

        if current in visited:        
            continue
        
        visited.add(current)         
        nodes_explored += 1              
        print("Explored:", current)

        if current == goal:             
            return path, nodes_explored
        
        for childrens in graph[current]:          
            if childrens not in visited:            
                queue.append(path + [childrens])      
        
    return None, nodes_explored  




def dfs(graph, start, goal):
    stack = [[start]]                 
    visited = set()                  
    nodes_explored = 0                

    while stack:                    
        path = stack.pop()            
        current = path[-1]            

        if current in visited:       
            continue

        visited.add(current)        
        nodes_explored += 1          
        print("Explored:", current)

        if current == goal:                  
            return path, nodes_explored
        
        for childrens in graph[current]:             
            if childrens not in visited:            
                stack.append(path + [childrens])     
        
    return None, nodes_explored                   



#===========================================

import time


print("----- BFS -----")  

t = time.perf_counter()

path1, nodes_explored1 = bfs(graph, 'A', 'J')

bfs_time = time.perf_counter() - t

print("Path:", path1)
print("Nodes explored:", nodes_explored1)
print("Time taken by bfs:", bfs_time, "sec")



print("\n----- DFS -----")   

t = time.perf_counter()

path2, nodes_explored2 = dfs(graph, 'A', 'J')

dfs_time = time.perf_counter() - t

print("Path:", path2)
print("Nodes explored:", nodes_explored2)
print("Time taken by dfs:", dfs_time, "sec")

