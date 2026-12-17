

graph = {
        'A':['B','C'],
        'B':['D' , 'E'],
        'C':[],
        'D':[],
        'E':[]
}


from collections import deque


def bfs( graph , start , goal):
    
    queue = deque([[start]])
    visited = set()
    nodes_explored = 0
    
    while(queue):
        
        path = queue.popleft()
        curr = path[-1]
        
        if curr in visited:
            continue
        
        visited.add(curr)
        nodes_explored +=1
        
        if curr == goal:
            return path , nodes_explored
        
        for child in graph[curr]:
            if child not in visited:
                queue.append( path + [child] )
    
    return None , nodes_explored
        
        
def dfs( graph , start , goal):
    
    stack = [[start]]
    node_explored = 0
    visited = set()
    
    while stack :
        
        path = stack.pop() 
        curr = path[-1]
        
        if curr in visited:
            continue
        
        node_explored += 1
        visited.add(curr)
        
        if goal == curr:
            return path , node_explored
        
        for child in graph[curr]:
            if child not in visited:
                stack.append( path + [child])
    
    return None , node_explored



import time
    
t = time.perf_counter()    
path , node = bfs(graph,"A" ,"E")
b_t = t - time.perf_counter()  
print(path , node , b_t)


t = time.perf_counter()    
path , node = dfs(graph,"A" ,"E")
d_t = t - time.perf_counter()  
print(path , node , d_t )