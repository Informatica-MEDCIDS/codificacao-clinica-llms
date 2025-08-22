import simple_icd_10_cm as cm
from queue import Queue

def getStats():

    maxDepth = 0
    numNodes = 0
    numLeaves = 0
    maxDegree = 0
    avgDegree = 0
    avgDepth = 0

    depthDistrib = [0]*8
    degreeDistrib = [0]*35

    q = Queue()

    for c in cm.chapter_list:
        q.put((c.name,1))

    while not q.empty():

        x,d = q.get()
        children = cm.get_children(x)

        maxDepth = d
        numNodes += 1
        maxDegree = max(maxDegree, len(children))
        avgDegree += len(children)
        avgDepth += d
        depthDistrib[d] += 1
        degreeDistrib[len(children)] += 1

        for c in children:
            q.put((c,d+1))
        
        if len(children)==0:
            numLeaves += 1
    
    avgDegree /= numNodes
    avgDepth /= numNodes

    print("Tree height: ", maxDepth)
    print("Number of nodes: ", numNodes)
    print("Number of leaves: ", numLeaves)
    print("MAX Degree: ", maxDegree)
    print("AVG Degree: ", avgDegree)
    print("AVG Depth: ", avgDepth)
    
    print("\nDEPTH DISTRIBUTION")
    print("-"*40)
    for d in range(1,maxDepth+1):
        print("DEPTH "+str(d)+": "+str(depthDistrib[d]))

    
    print("\nDEGREE DISTRIBUTION")
    print("-"*40)
    for d in range(1,maxDegree+1):
        print("DEGREE "+str(d)+": "+str(degreeDistrib[d]))


getStats()