from collections import deque

class VirusMutationTree:
    def __init__(self):
        # Directed graph: parent_strain -> [child_strains...]
        self.graph = {}
        
    def add_strain(self, strain):
        if strain not in self.graph:
            self.graph[strain] = []
            
    def add_mutation(self, parent_strain, child_strain):
        self.add_strain(parent_strain)
        self.add_strain(child_strain)
        # Add directed edge from parent to child
        self.graph[parent_strain].append(child_strain)
        
    def bfs_related_variants(self, start_strain):
        """
        Uses Breadth-First Search (BFS) to find and list all related variants
        from a given strain. It treats the mutation tree as undirected to find
        relatives (both ancestors and descendants) and calculates the shortest 
        distance (number of mutation steps).
        """
        # Create an undirected representation on the fly for finding relatives
        undirected_graph = {}
        for u in self.graph:
            if u not in undirected_graph:
                undirected_graph[u] = []
            for v in self.graph[u]:
                if v not in undirected_graph:
                    undirected_graph[v] = []
                undirected_graph[u].append(v)
                undirected_graph[v].append(u)
                
        if start_strain not in undirected_graph:
            return []

        visited = set([start_strain])
        queue = deque([(start_strain, 0)])  # Queue stores tuples of (strain, distance)
        related_variants = []
        
        while queue:
            current_strain, distance = queue.popleft()
            related_variants.append((current_strain, distance))
            
            for neighbor in undirected_graph.get(current_strain, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, distance + 1))
                    
        return related_variants
        
    def dfs_trace_lineage(self, root_strain, target_strain):
        """
        Uses Depth-First Search (DFS) to trace the deep mutation lineage 
        from the root strain down to a specific target strain.
        Returns the path representing the lineage.
        """
        visited = set()
        path = []
        
        def dfs(current):
            visited.add(current)
            path.append(current)
            
            if current == target_strain:
                return True
                
            for neighbor in self.graph.get(current, []):
                if neighbor not in visited:
                    if dfs(neighbor):
                        return True
                        
            # Backtrack if target not found in this branch
            path.pop()
            return False
            
        if dfs(root_strain):
            return path
        else:
            return []  # Target strain not found from this root


if __name__ == "__main__":
    # Create the virus mutation tree
    tree = VirusMutationTree()
    
    # Adding mutations (edges)
    # Lineage 1
    tree.add_mutation("Original-Strain", "Variant-A")
    tree.add_mutation("Variant-A", "Variant-A1")
    tree.add_mutation("Variant-A", "Variant-A2")
    tree.add_mutation("Variant-A2", "Variant-A2.1")
    
    # Lineage 2
    tree.add_mutation("Original-Strain", "Variant-B")
    tree.add_mutation("Variant-B", "Variant-B1")
    
    print("--- Testing BFS: Finding Related Variants ---")
    # Let's find relatives of Variant-A2
    start_point = "Variant-A2"
    relatives = tree.bfs_related_variants(start_point)
    print(f"Variants related to {start_point} (ordered by distance):")
    for strain, distance in relatives:
        print(f"  - {strain} (Distance: {distance} mutations)")
        
    print("\n--- Testing DFS: Tracing Mutation Lineage ---")
    # Let's trace the lineage of Variant-A2.1 from the Original-Strain
    root = "Original-Strain"
    target = "Variant-A2.1"
    lineage_path = tree.dfs_trace_lineage(root, target)
    print(f"Deep mutation lineage from {root} to {target}:")
    if lineage_path:
        print(" -> ".join(lineage_path))
    else:
        print("Lineage not found.")
