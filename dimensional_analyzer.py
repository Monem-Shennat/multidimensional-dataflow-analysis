import networkx as nx
 
class DimensionalFlowAnalyzer:
   """Tracks active dimensions and derives dimensionality bounds across data-flow nodes."""
 
   def __init__(self):
       self.graph = nx.DiGraph()
 
   def add_node(self, node_id: str, input_dims: set, dropped_dims: set = None, added_dims: set = None):
       self.graph.add_node(
           node_id,
           input_dims=set(input_dims),
           dropped_dims=set(dropped_dims or []),
           added_dims=set(added_dims or []),
       )
 
   def add_dependency(self, src: str, dst: str):
       self.graph.add_edge(src, dst)
 
   def propagate_bounds(self) -> dict:
       """Computes active output dimensions and upper-bound dimensionality per node."""
       output_dims = {}
       for node in nx.topological_sort(self.graph):
           preds = list(self.graph.predecessors(node))
           inherited = set().union(*(output_dims[p] for p in preds)) if preds else set()
           data = self.graph.nodes[node]
           active = (inherited | data["input_dims"] | data["added_dims"]) - data["dropped_dims"]
           output_dims[node] = active
       return {node: {"active_dims": sorted(dims), "upper_bound": len(dims)} for node, dims in output_dims.items()}
 
if __name__ == "__main__":
   analyzer = DimensionalFlowAnalyzer()
   analyzer.add_node("raw_ingest", input_dims={"patient_id", "site", "time", "feature_a", "feature_b"})
   analyzer.add_node("normalize", input_dims=set(), dropped_dims={"site"}, added_dims={"norm_feature_a"})
   analyzer.add_node("aggregate", input_dims=set(), dropped_dims={"time"})
   analyzer.add_dependency("raw_ingest", "normalize")
   analyzer.add_dependency("normalize", "aggregate")
 
   for step, info in analyzer.propagate_bounds().items():
       print(f"{step}: bound={info['upper_bound']}, dims={info['active_dims']}")
