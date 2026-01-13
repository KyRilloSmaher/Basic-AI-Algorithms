"""
Demo runner for search algorithms on simple example graphs.

Run this module from the project root (the folder containing GKP/ and Search_Problems/)
using:

    python -m Search_Problems.main
"""

from Search_Problems.SearchAlgoritms.Breadth_First_Search import Breadth_First_Search
from Search_Problems.SearchAlgoritms.Depth_First_Search import Depth_First_Search
from Search_Problems.SearchAlgoritms.Dijikstra import Dijkstra
from Search_Problems.SearchAlgoritms.BestFirstSearch import Best_First_Search
from Search_Problems.SearchAlgoritms.A_star import A_Star_Search
from GKP.graph_types import Tree, UndirectedGraph

# ------------------------------------------------------- BFS Example Usage -------------------------------------------------------
# Example usage of Breadth_First_Search with a Tree graph
# Create a tree graph
g = Tree()
g.add_node("A")
g.add_node("B")
g.add_node("C")
g.add_node("D")
g.add_node("E")

g.connect_nodes("A", "B", 1.5)
g.connect_nodes("A", "C", 2.0)
g.connect_nodes("C", "E", 3.0)
g.connect_nodes("B", "D", 2.0)

# Test BFS
result, goal_node = Breadth_First_Search(g, "A", "E")
print("Tree Graph:")
print(g)
print("BFS Path from A to E:", result)
print("Goal node:", goal_node)

# Test another search
result2, goal_node2 = Breadth_First_Search(g, "A", "D")
print("\nBFS Path from A to D:", result2)
print("Goal node:", goal_node2)
# Test non-existent path
result3, goal_node3 = Breadth_First_Search(g, "A", "Z")
print("\nBFS Path from A to Z:", result3)
print("Goal node:", goal_node3)
print("\n ------------------------------------------------------- \n")

# ------------------------------------------------------- DFS Example Usage -------------------------------------------------------
# Test DFS
result, goal_node = Depth_First_Search(g, "A", "D")
print("DFS Path from A to D:", result)
print("Goal node:", goal_node)

result2, goal_node2 = Depth_First_Search(g, "A", "E")
print("DFS Path from A to E:", result2)
print("Goal node:", goal_node2)

result3, goal_node3 = Depth_First_Search(g, "A", "Z")
print("DFS Path from A to Z:", result3)
print("Goal node:", goal_node3)
print("\n ------------------------------------------------------- \n")
# ------------------------------------------------------- Dijkstra Example Usage -------------------------------------------------------
GRAPH = UndirectedGraph()
GRAPH.add_node("A")
GRAPH.add_node("B")
GRAPH.add_node("C")
GRAPH.add_node("D")
GRAPH.add_node("E")
GRAPH.connect_nodes("A", "B", 1)
GRAPH.connect_nodes("A", "C", 4)    
GRAPH.connect_nodes("B", "C", 2)
GRAPH.connect_nodes("B", "D", 5)
GRAPH.connect_nodes("C", "D", 1)
GRAPH.connect_nodes("D", "E", 3)

# Test Dijkstra
result, cost = Dijkstra(GRAPH, "A", "E")
print("Dijkstra Path from A to E:", result)
print("Total cost:", cost)
result2, cost2 = Dijkstra(GRAPH, "A", "D")
print("Dijkstra Path from A to D:", result2)
print("Total cost:", cost2)
result3, cost3 = Dijkstra(GRAPH, "A", "Z")
print("Dijkstra Path from A to Z:", result3)
print("Total cost:", cost3) 

print("\n ------------------------------------------------------- \n")
# ------------------------------------------------------- Best-First Search Example Usage -------------------------------------------------------
graph2 = UndirectedGraph()
graph2.add_node("A")
graph2.add_node("B")
graph2.add_node("C")
graph2.add_node("D")
graph2.add_node("E")
graph2.connect_nodes("A", "B", 1)
graph2.connect_nodes("A", "C", 4)    
graph2.connect_nodes("B", "C", 2)
graph2.connect_nodes("B", "D", 5)
graph2.connect_nodes("C", "D", 1)
graph2.connect_nodes("D", "E", 3)
# Heuristic function example (straight-line distance or any other heuristic)
def heuristic(node_name: str) -> float:
    heuristics = {
        "A": 7,
        "B": 6,
        "C": 2,
        "D": 1,
        "E": 0
    }
    return heuristics.get(node_name, float('inf'))
# Test Best-First Search
result, goal_node = Best_First_Search(graph2, "A", "E", heuristic)
print("Best-First Search Path from A to E:", result)
print("Cost To Reach Goal  :", goal_node) 
print("Real Cost Calculation:", cost)

print("\n ------------------------------------------------------- \n")
# ------------------------------------------------------- A* Search Example Usage -------------------------------------------------------
# Test A* Search
result, A_star_cost = A_Star_Search(graph2, "A", "E", heuristic)
print("A* Search Path from A to E:", result)
print("Total cost:", A_star_cost)
print("Real Cost Calculation:", cost)