// Vericoding Task VT21 (apps / graph — Bellman-Ford / Dijkstra edge relaxation invariant)
// Relaxes directed edge (u -> v, weight w) proving monotonicity and triangle inequality.

// <vc-preamble>
// </vc-preamble>

// <vc-helpers>
// </vc-helpers>

// <vc-spec>
pub pure fn relax_edge(dist List[Int], u Int, v Int, w Int) List[Int]
    requires u >= 0 && u < len(dist)
    requires v >= 0 && v < len(dist)
    requires w >= 0 && w <= 1000000000
    requires dist[u] >= 0 && dist[u] <= 1000000000
    requires dist[v] >= 0 && dist[v] <= 1000000000
    ensures len(result) == len(dist)
    ensures result[v] <= dist[v]
    ensures result[v] <= dist[u] + w
    ensures forall k in 0..len(dist) { k == v || result[k] == dist[k] }
// </vc-spec>
// <vc-code>
{
    // TODO: synthesize formally verified Pure-Taut implementation
}
// </vc-code>
