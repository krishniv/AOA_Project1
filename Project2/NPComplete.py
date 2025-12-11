"""
Bus Stop Vertex Cover Problem - Complete Solution
NP-Complete Problem with Polynomial Reduction

PROBLEM DEFINITION:
Real Problem: A city needs to install service facilities (security cameras, WiFi access points, 
or maintenance stations) at bus stops. Each facility can serve all bus routes that pass through 
that stop. Find the minimum number of stops where facilities should be installed such that 
every bus route has at least one facility.

ABSTRACTION:
- Bus stops = Vertices in a graph
- Bus routes = Edges connecting two stops
- Goal: Find minimum set of vertices that cover all edges (Vertex Cover Problem)

POLYNOMIAL REDUCTION TO VERTEX COVER:
Given: Bus network with stops S and routes R
Construct: Graph G = (V, E) where:
  - V = S (each stop is a vertex)
  - E = R (each route is an edge between two stops)
  
This is a direct polynomial reduction in O(|S| + |R|) time.

PROOF OF CORRECTNESS:
1. Every bus route connects exactly 2 stops → every edge connects exactly 2 vertices
2. A stop with a facility serves all routes through it → a vertex in cover covers all incident edges
3. Minimum stops with facilities → minimum vertex cover
4. Solution to vertex cover directly maps back to bus stops to install facilities

The reduction preserves the optimization objective, proving this is NP-Complete.
"""

import time
import random
import matplotlib.pyplot as plt
import numpy as np
from typing import List, Tuple, Set
import networkx as nx


class BusStopVertexCover:
    """
    Implementation of Bus Stop Coverage Problem reduced to Vertex Cover
    """
    
    def __init__(self, num_stops: int, routes: List[Tuple[int, int]]):
        """
        Initialize the bus network
        
        Args:
            num_stops: Number of bus stops (vertices)
            routes: List of routes as (stop1, stop2) tuples (edges)
        """
        self.num_stops = num_stops
        self.routes = routes
        self.vertices = num_stops
        self.edges = routes
    
    def greedy_vertex_cover(self) -> List[int]:
        """
        Greedy algorithm: repeatedly select vertex with highest degree
        
        Time Complexity: O(V * E)
        Space Complexity: O(V + E)
        
        No guaranteed approximation ratio, but works well in practice
        
        Returns:
            List of vertices in the cover
        """
        cover = set()
        uncovered_edges = self.edges.copy()
        degree = [0] * self.vertices
        
        # Calculate initial degrees
        for u, v in self.edges:
            degree[u] += 1
            degree[v] += 1
        
        while uncovered_edges:
            # Find vertex with maximum degree among uncovered vertices
            max_vertex = -1
            max_degree = -1
            
            for v in range(self.vertices):
                if v not in cover and degree[v] > max_degree:
                    max_degree = degree[v]
                    max_vertex = v
            
            if max_vertex == -1:
                break
            
            cover.add(max_vertex)
            
            # Remove covered edges and update degrees
            new_uncovered = []
            for u, v in uncovered_edges:
                if u == max_vertex or v == max_vertex:
                    degree[u] = max(0, degree[u] - 1)
                    degree[v] = max(0, degree[v] - 1)
                else:
                    new_uncovered.append((u, v))
            
            uncovered_edges = new_uncovered
        
        return sorted(list(cover))
    
    def two_approximation_vertex_cover(self) -> List[int]:
        """
        2-approximation algorithm: repeatedly pick edge and add both endpoints
        
        Time Complexity: O(E)
        Space Complexity: O(V + E)
        
        Approximation Ratio: At most 2 * OPT
        Proof: Each edge picked has at least one endpoint in OPT, and we add 2 vertices
        
        Returns:
            List of vertices in the cover
        """
        cover = set()
        edges_copy = self.edges.copy()
        
        while edges_copy:
            # Pick an arbitrary uncovered edge
            u, v = edges_copy.pop(0)
            cover.add(u)
            cover.add(v)
            
            # Remove all edges incident to u or v
            edges_copy = [(x, y) for x, y in edges_copy 
                         if x not in {u, v} and y not in {u, v}]
        
        return sorted(list(cover))
    
    def pricing_vertex_cover(self) -> List[int]:
        """
        Pricing (dual-based) algorithm: another 2-approximation
        
        Time Complexity: O(E)
        Space Complexity: O(V + E)
        
        Returns:
            List of vertices in the cover
        """
        cover = set()
        edge_price = {i: 0 for i in range(len(self.edges))}
        vertex_price = [0] * self.vertices
        
        # Price each edge until one endpoint is "bought"
        for i, (u, v) in enumerate(self.edges):
            if vertex_price[u] == 0 and vertex_price[v] == 0:
                edge_price[i] = 1
                vertex_price[u] += 1
                vertex_price[v] += 1
        
        # Add vertices that are "fully paid"
        for v in range(self.vertices):
            if vertex_price[v] >= 1:
                cover.add(v)
        
        return sorted(list(cover))
    
    def verify_cover(self, cover: List[int]) -> bool:
        """
        Verify that the cover is valid (all edges are covered)
        
        Args:
            cover: List of vertices in the cover
            
        Returns:
            True if cover is valid, False otherwise
        """
        cover_set = set(cover)
        for u, v in self.edges:
            if u not in cover_set and v not in cover_set:
                return False
        return True


def generate_random_bus_network(num_stops: int, edge_probability: float = 0.3) -> List[Tuple[int, int]]:
    """
    Generate a random bus network (Erdős-Rényi random graph)
    
    Args:
        num_stops: Number of bus stops
        edge_probability: Probability of route between any two stops
        
    Returns:
        List of routes (edges)
    """
    routes = []
    for i in range(num_stops):
        for j in range(i + 1, num_stops):
            if random.random() < edge_probability:
                routes.append((i, j))
    return routes


def visualize_example_graph(num_stops: int = 15):
    """
    Create a visualization of a small example graph with vertex cover highlighted
    """
    print("\n" + "=" * 70)
    print("GENERATING EXAMPLE GRAPH VISUALIZATION")
    print("=" * 70)
    
    routes = generate_random_bus_network(num_stops, 0.35)
    problem = BusStopVertexCover(num_stops, routes)
    
    # Get solutions
    greedy_cover = problem.greedy_vertex_cover()
    approx_cover = problem.two_approximation_vertex_cover()
    
    # Create NetworkX graph for visualization
    G = nx.Graph()
    G.add_nodes_from(range(num_stops))
    G.add_edges_from(routes)
    
    # Create side-by-side visualization
    fig, axes = plt.subplots(1, 2, figsize=(16, 7))
    
    # Layout
    pos = nx.spring_layout(G, seed=42, k=0.5, iterations=50)
    
    # Greedy solution
    node_colors_greedy = ['#FF6B6B' if node in greedy_cover else '#4ECDC4' 
                          for node in G.nodes()]
    
    nx.draw_networkx_nodes(G, pos, node_color=node_colors_greedy, 
                          node_size=600, ax=axes[0], edgecolors='black', linewidths=2)
    nx.draw_networkx_edges(G, pos, width=2, alpha=0.6, ax=axes[0])
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold', ax=axes[0])
    
    axes[0].set_title(f'Greedy Algorithm\nCover Size: {len(greedy_cover)} stops', 
                     fontsize=14, fontweight='bold')
    axes[0].text(0.5, -0.1, 'Red nodes = Facilities installed\nCyan nodes = No facility', 
                ha='center', transform=axes[0].transAxes, fontsize=11)
    axes[0].axis('off')
    
    # 2-Approximation solution
    node_colors_approx = ['#FF6B6B' if node in approx_cover else '#4ECDC4' 
                          for node in G.nodes()]
    
    nx.draw_networkx_nodes(G, pos, node_color=node_colors_approx, 
                          node_size=600, ax=axes[1], edgecolors='black', linewidths=2)
    nx.draw_networkx_edges(G, pos, width=2, alpha=0.6, ax=axes[1])
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold', ax=axes[1])
    
    axes[1].set_title(f'2-Approximation Algorithm\nCover Size: {len(approx_cover)} stops', 
                     fontsize=14, fontweight='bold')
    axes[1].text(0.5, -0.1, 'Red nodes = Facilities installed\nCyan nodes = No facility', 
                ha='center', transform=axes[1].transAxes, fontsize=11)
    axes[1].axis('off')
    
    plt.suptitle(f'Bus Stop Network with {num_stops} stops and {len(routes)} routes\n' +
                f'Greedy saves {len(approx_cover) - len(greedy_cover)} facilities ' +
                f'({(1 - len(greedy_cover)/len(approx_cover))*100:.1f}% reduction)', 
                fontsize=16, fontweight='bold', y=0.98)
    
    plt.tight_layout()
    plt.savefig('example_graph_visualization.png', dpi=300, bbox_inches='tight')
    print("Example graph saved to 'example_graph_visualization.png'")
    plt.show()


def save_individual_plots(sizes, greedy_times, approx_times, pricing_times, 
                          greedy_sizes, approx_sizes, pricing_sizes, num_edges):
    """Save individual plots for LaTeX inclusion"""
    
    # 1. Runtime comparison only
    plt.figure(figsize=(7, 5))
    plt.plot(sizes, greedy_times, 'o-', label='Greedy', linewidth=2, markersize=8)
    plt.plot(sizes, approx_times, 's-', label='2-Approximation', linewidth=2, markersize=8)
    plt.plot(sizes, pricing_times, '^-', label='Pricing', linewidth=2, markersize=8)
    plt.xlabel('Number of Stops (Vertices)', fontsize=14)
    plt.ylabel('Runtime (ms)', fontsize=14)
    plt.title('Runtime Complexity Analysis', fontsize=16, fontweight='bold')
    plt.legend(fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('runtime_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 2. Solution quality only
    plt.figure(figsize=(7, 5))
    plt.plot(sizes, greedy_sizes, 'o-', label='Greedy', linewidth=2, markersize=8)
    plt.plot(sizes, approx_sizes, 's-', label='2-Approximation', linewidth=2, markersize=8)
    plt.plot(sizes, pricing_sizes, '^-', label='Pricing', linewidth=2, markersize=8)
    plt.xlabel('Number of Stops (Vertices)', fontsize=14)
    plt.ylabel('Cover Size', fontsize=14)
    plt.title('Solution Quality Comparison', fontsize=16, fontweight='bold')
    plt.legend(fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('solution_quality.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("\n" + "=" * 70)
    print("Individual plots saved:")
    print("  - runtime_comparison.png")
    print("  - solution_quality.png")
    print("=" * 70)


def run_single_experiment(num_stops: int, edge_prob: float = 0.3):
    """
    Run a single experiment and display results
    """
    print("=" * 70)
    print("BUS STOP VERTEX COVER PROBLEM - SINGLE EXPERIMENT")
    print("=" * 70)
    
    routes = generate_random_bus_network(num_stops, edge_prob)
    problem = BusStopVertexCover(num_stops, routes)
    
    print(f"\nNetwork Configuration:")
    print(f"  Number of bus stops: {num_stops}")
    print(f"  Number of routes: {len(routes)}")
    print(f"  Edge density: {len(routes) / (num_stops * (num_stops - 1) / 2):.2%}")
    
    print("\n" + "-" * 70)
    print("GREEDY ALGORITHM")
    print("-" * 70)
    start = time.perf_counter()
    greedy_cover = problem.greedy_vertex_cover()
    greedy_time = time.perf_counter() - start
    print(f"Stops with facilities: {greedy_cover}")
    print(f"Number of facilities: {len(greedy_cover)}")
    print(f"Execution time: {greedy_time * 1000:.4f} ms")
    print(f"Valid cover: {problem.verify_cover(greedy_cover)}")
    
    print("\n" + "-" * 70)
    print("2-APPROXIMATION ALGORITHM")
    print("-" * 70)
    start = time.perf_counter()
    approx_cover = problem.two_approximation_vertex_cover()
    approx_time = time.perf_counter() - start
    print(f"Stops with facilities: {approx_cover}")
    print(f"Number of facilities: {len(approx_cover)}")
    print(f"Execution time: {approx_time * 1000:.4f} ms")
    print(f"Valid cover: {problem.verify_cover(approx_cover)}")
    
    print("\n" + "-" * 70)
    print("PRICING ALGORITHM")
    print("-" * 70)
    start = time.perf_counter()
    pricing_cover = problem.pricing_vertex_cover()
    pricing_time = time.perf_counter() - start
    print(f"Stops with facilities: {pricing_cover}")
    print(f"Number of facilities: {len(pricing_cover)}")
    print(f"Execution time: {pricing_time * 1000:.4f} ms")
    print(f"Valid cover: {problem.verify_cover(pricing_cover)}")
    
    print("\n" + "=" * 70)
    print("COMPARISON")
    print("=" * 70)
    print(f"Greedy vs 2-Approx size ratio: {len(greedy_cover) / len(approx_cover):.3f}")
    print(f"Greedy vs Pricing size ratio: {len(greedy_cover) / len(pricing_cover):.3f}")
    print(f"Greedy vs 2-Approx time ratio: {greedy_time / approx_time:.3f}")
    
    # Cost analysis
    cost_per_facility = 10000
    greedy_cost = len(greedy_cover) * cost_per_facility
    approx_cost = len(approx_cover) * cost_per_facility
    savings = approx_cost - greedy_cost
    
    print(f"\nCOST ANALYSIS (@ ${cost_per_facility:,} per facility):")
    print(f"  Greedy cost: ${greedy_cost:,}")
    print(f"  2-Approx cost: ${approx_cost:,}")
    print(f"  Savings with Greedy: ${savings:,} ({savings/approx_cost*100:.1f}%)")


def run_batch_experiments(max_stops: int = 100, step: int = 10, trials: int = 5):
    """
    Run batch experiments to analyze runtime complexity
    """
    print("\n" + "=" * 70)
    print("BATCH EXPERIMENTS - RUNTIME ANALYSIS")
    print("=" * 70)
    
    sizes = list(range(10, max_stops + 1, step))
    greedy_times = []
    approx_times = []
    pricing_times = []
    greedy_sizes = []
    approx_sizes = []
    pricing_sizes = []
    num_edges = []
    
    for n in sizes:
        print(f"\nTesting with {n} stops...")
        
        greedy_time_avg = 0
        approx_time_avg = 0
        pricing_time_avg = 0
        greedy_size_avg = 0
        approx_size_avg = 0
        pricing_size_avg = 0
        edges_avg = 0
        
        for trial in range(trials):
            routes = generate_random_bus_network(n, 0.3)
            problem = BusStopVertexCover(n, routes)
            edges_avg += len(routes)
            
            start = time.perf_counter()
            greedy = problem.greedy_vertex_cover()
            greedy_time_avg += time.perf_counter() - start
            greedy_size_avg += len(greedy)
            
            start = time.perf_counter()
            approx = problem.two_approximation_vertex_cover()
            approx_time_avg += time.perf_counter() - start
            approx_size_avg += len(approx)
            
            start = time.perf_counter()
            pricing = problem.pricing_vertex_cover()
            pricing_time_avg += time.perf_counter() - start
            pricing_size_avg += len(pricing)
        
        greedy_times.append(greedy_time_avg / trials * 1000)  # Convert to ms
        approx_times.append(approx_time_avg / trials * 1000)
        pricing_times.append(pricing_time_avg / trials * 1000)
        greedy_sizes.append(greedy_size_avg / trials)
        approx_sizes.append(approx_size_avg / trials)
        pricing_sizes.append(pricing_size_avg / trials)
        num_edges.append(edges_avg / trials)
        
        print(f"  Avg edges: {edges_avg / trials:.1f}")
        print(f"  Greedy: {greedy_times[-1]:.4f} ms, Cover size: {greedy_sizes[-1]:.1f}")
        print(f"  2-Approx: {approx_times[-1]:.4f} ms, Cover size: {approx_sizes[-1]:.1f}")
        print(f"  Pricing: {pricing_times[-1]:.4f} ms, Cover size: {pricing_sizes[-1]:.1f}")
    
    # Save individual plots first
    save_individual_plots(sizes, greedy_times, approx_times, pricing_times,
                         greedy_sizes, approx_sizes, pricing_sizes, num_edges)
    
    # Plotting comprehensive 4-panel figure
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Runtime comparison
    axes[0, 0].plot(sizes, greedy_times, 'o-', label='Greedy', linewidth=2)
    axes[0, 0].plot(sizes, approx_times, 's-', label='2-Approximation', linewidth=2)
    axes[0, 0].plot(sizes, pricing_times, '^-', label='Pricing', linewidth=2)
    axes[0, 0].set_xlabel('Number of Stops (Vertices)', fontsize=12)
    axes[0, 0].set_ylabel('Runtime (ms)', fontsize=12)
    axes[0, 0].set_title('Runtime Complexity Analysis', fontsize=14, fontweight='bold')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # Solution quality comparison
    axes[0, 1].plot(sizes, greedy_sizes, 'o-', label='Greedy', linewidth=2)
    axes[0, 1].plot(sizes, approx_sizes, 's-', label='2-Approximation', linewidth=2)
    axes[0, 1].plot(sizes, pricing_sizes, '^-', label='Pricing', linewidth=2)
    axes[0, 1].set_xlabel('Number of Stops (Vertices)', fontsize=12)
    axes[0, 1].set_ylabel('Cover Size', fontsize=12)
    axes[0, 1].set_title('Solution Quality Comparison', fontsize=14, fontweight='bold')
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    # Runtime vs edges
    axes[1, 0].scatter(num_edges, greedy_times, label='Greedy', alpha=0.6, s=50)
    axes[1, 0].scatter(num_edges, approx_times, label='2-Approximation', alpha=0.6, s=50)
    axes[1, 0].scatter(num_edges, pricing_times, label='Pricing', alpha=0.6, s=50, marker='^')
    axes[1, 0].set_xlabel('Number of Routes (Edges)', fontsize=12)
    axes[1, 0].set_ylabel('Runtime (ms)', fontsize=12)
    axes[1, 0].set_title('Runtime vs Number of Routes', fontsize=14, fontweight='bold')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)
    
    # Approximation ratio
    ratios = [g / a for g, a in zip(greedy_sizes, approx_sizes)]
    axes[1, 1].plot(sizes, ratios, 'o-', color='purple', linewidth=2)
    axes[1, 1].axhline(y=1.0, color='r', linestyle='--', label='Equal performance')
    axes[1, 1].set_xlabel('Number of Stops (Vertices)', fontsize=12)
    axes[1, 1].set_ylabel('Greedy / 2-Approx Ratio', fontsize=12)
    axes[1, 1].set_title('Relative Solution Quality', fontsize=14, fontweight='bold')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('bus_stop_vertex_cover_analysis.png', dpi=300, bbox_inches='tight')
    print("\n" + "=" * 70)
    print("Comprehensive graph saved to 'bus_stop_vertex_cover_analysis.png'")
    print("=" * 70)
    plt.show()


if __name__ == "__main__":
    # Set random seed for reproducibility
    random.seed(42)
    
    # Run single experiment
    run_single_experiment(num_stops=20, edge_prob=0.3)
    
    # Generate example visualization
    visualize_example_graph(num_stops=15)
    
    # Run batch experiments for runtime analysis
    print("\n\nStarting batch experiments...")
    run_batch_experiments(max_stops=100, step=10, trials=5)