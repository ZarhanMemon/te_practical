
import heapq


graph = {
            'A':[ ('B',7) ,('C',3)],
            'B':[ ('D',3) ,('E',6)],
            'C':[],
            'D':[],
            'E':[]
}

heuristic = { 'A':5 , 'B':6 , 'C':3 , 'D':3 , 'E':0}




def gbfs( graph , heuristic , start , goal):
    
    priority_queue = [ ]
    
    heapq.heappush( priority_queue , ( heuristic[start] , start , [start] , 0 ))
    
    visited = set()
    node_explored  = 0
    
    while priority_queue:
        
        h_value , curr , path , cost = heapq.heappop(priority_queue)
        
        if curr in visited:
            continue
        
        visited.add(curr)
        node_explored +=1
        
        if curr == goal:
            return path , cost , node_explored
        
        for child , edge_cost in graph[curr]:
            if child not in visited:    
                heapq.heappush( priority_queue , ( heuristic[child] , child , path + [child] , edge_cost+cost))
                
    return None , None , node_explored



def a_star(graph , heuristic , start , goal):
    
    priority_queue = []
    heapq.heappush( priority_queue , ( heuristic[start] , 0 , start , [ start]))
    
    best_cost ={ start : 0 }
    node_explored = 0 
    
    while priority_queue:
        
        f_value , g_value , curr , path = heapq.heappop(priority_queue)
        
        if g_value > best_cost.get(curr):
            continue
        node_explored += 1
        
        if curr == goal :
            return path , g_value , node_explored
        
        for child , edge_cost in graph[curr]:
            
            new_g = g_value + edge_cost
            
            if new_g < best_cost.get( child , float("inf")):
                best_cost[child] = new_g
                new_f = new_g + heuristic[child]
                
                heapq.heappush( priority_queue , ( new_f , new_g , child , path + [child]))
            
    return None , None , node_explored




import time

t = time.perf_counter()
path , cost , node = gbfs(graph , heuristic , 'A' ,'E')
gbfs_t = t - time.perf_counter()
print(path , cost , node , gbfs_t)


t = time.perf_counter()
path , g_value , node = a_star(graph , heuristic , 'A' ,'E')
a_t = t - time.perf_counter()
print(path , g_value , node , a_t)