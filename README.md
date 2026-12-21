# Dimensional Analysis & Dependency Propagation in Data-Flow Workflows
 
A Python implementation for modeling multidimensional data-flow graphs, tracking relevant vs. invariant dimensions across transformations, and deriving formal dimensionality upper bounds.
 
## Overview
- **Dependency Graph Modeling:** Represents multi-stage computational transformations and user-defined functions as directed data-flow graphs.
- **Dimensionality Bound Propagation:** Computes structural upper bounds on active dimensions across pipeline nodes to identify redundant or invariant dimensions.
- **High-Dimensional Feature Relevance:** Supports pruning irrelevant structural dimensions prior to downstream statistical or machine learning evaluation.
 
## Usage
pip install -r requirements.txt
python dimensional_analyzer.py
