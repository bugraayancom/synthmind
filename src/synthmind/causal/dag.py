"""Lightweight DAG abstraction.

We *prefer* :mod:`networkx` if installed but fall back to a hand-rolled
adjacency dictionary so this module can be used in the CI matrix
without the ``causal`` extra.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class CausalDAG:
    """Directed acyclic graph over named variables.

    Used to declare the assumed causal structure (e.g.
    ``trauma_history → severity → outcome``) prior to running
    g-formula or IPTW analyses.
    """

    edges: list[tuple[str, str]] = field(default_factory=list)

    def add_edge(self, source: str, target: str) -> None:
        if source == target:
            raise ValueError("self-loops are not allowed in a DAG")
        if (target, source) in self.edges:
            raise ValueError(f"adding {source}->{target} would create a 2-cycle")
        self.edges.append((source, target))

    def parents(self, node: str) -> set[str]:
        return {s for s, t in self.edges if t == node}

    def children(self, node: str) -> set[str]:
        return {t for s, t in self.edges if s == node}

    def nodes(self) -> set[str]:
        s: set[str] = set()
        for a, b in self.edges:
            s.add(a)
            s.add(b)
        return s

    def topological_order(self) -> list[str]:
        adj: dict[str, set[str]] = {n: set() for n in self.nodes()}
        for a, b in self.edges:
            adj[a].add(b)
        indeg = {n: 0 for n in self.nodes()}
        for a, b in self.edges:
            indeg[b] += 1
        order: list[str] = []
        ready = [n for n, k in indeg.items() if k == 0]
        while ready:
            n = ready.pop(0)
            order.append(n)
            for m in list(adj[n]):
                adj[n].remove(m)
                indeg[m] -= 1
                if indeg[m] == 0:
                    ready.append(m)
        if len(order) != len(self.nodes()):
            raise ValueError("graph is cyclic")
        return order

    @classmethod
    def example_psychotherapy(cls) -> CausalDAG:
        """Return the canonical example DAG used in the tutorials."""
        dag = cls()
        for s, t in (
            ("trauma_history", "phq9_baseline"),
            ("trauma_history", "alliance"),
            ("alliance", "outcome"),
            ("homework_compliance", "outcome"),
            ("phq9_baseline", "outcome"),
            ("treatment", "outcome"),
            ("treatment", "alliance"),
        ):
            dag.add_edge(s, t)
        return dag


def to_networkx(dag: CausalDAG):  # pragma: no cover - optional dependency
    """Convert *dag* to a :class:`networkx.DiGraph` if NetworkX is installed."""
    import networkx as nx
    g = nx.DiGraph()
    g.add_edges_from(dag.edges)
    return g
