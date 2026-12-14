"""Smart Bus Route Finder - shortest route (Dijkstra) on a sample city bus graph."""
import heapq
# stop: {neighbour: (minutes, route)}
GRAPH={
 "Station":{"Market":(6,"B1"),"College":(12,"B2")},
 "Market":{"Station":(6,"B1"),"Hospital":(8,"B1"),"Mall":(10,"B3")},
 "College":{"Station":(12,"B2"),"Library":(5,"B2"),"Mall":(14,"B4")},
 "Hospital":{"Market":(8,"B1"),"Library":(7,"B5"),"Airport":(25,"B6")},
 "Library":{"College":(5,"B2"),"Hospital":(7,"B5"),"Stadium":(9,"B5")},
 "Mall":{"Market":(10,"B3"),"College":(14,"B4"),"Stadium":(6,"B3")},
 "Stadium":{"Mall":(6,"B3"),"Library":(9,"B5"),"Airport":(18,"B6")},
 "Airport":{"Hospital":(25,"B6"),"Stadium":(18,"B6")}}
def shortest(start,goal):
    dist={start:0}; prev={}; pq=[(0,start)]
    while pq:
        d,u=heapq.heappop(pq)
        if d>dist.get(u,1e9): continue
        if u==goal: break
        for v,(w,r) in GRAPH[u].items():
            if d+w<dist.get(v,1e9): dist[v]=d+w; prev[v]=(u,r); heapq.heappush(pq,(d+w,v))
    if goal not in dist: return None,None
    path=[goal]; routes=[]
    while path[-1]!=start:
        u,r=prev[path[-1]]; routes.append(r); path.append(u)
    return list(reversed(path)),(dist[goal],list(reversed(routes)))
def main():
    print("=== Smart Bus Route Finder ==="); print("Stops:",", ".join(GRAPH))
    for a,b in [("Station","Airport"),("College","Hospital"),("Market","Stadium")]:
        path,(mins,routes)=shortest(a,b)
        print(f"\n{a} -> {b}: {mins} min")
        for i in range(len(routes)): print(f"  {path[i]} --{routes[i]}--> {path[i+1]}")
        print(f"  Changes: {len(set(routes))-1}")
if __name__=="__main__": main()
