% Exp 8: Depth-First Search on a graph / state-space tree

edge(a, b).  edge(a, c).  edge(b, d).  edge(b, e).  edge(c, f).  edge(e, f).
conn(X, Y) :- edge(X, Y) ; edge(Y, X).

% dfs(Node, Goal, Visited, Path)  (Visited holds the path in reverse)
dfs(G, G, V, V).
dfs(N, G, V, P) :- conn(N, M), \+ member(M, V), dfs(M, G, [M|V], P).

path(S, G, Path) :- dfs(S, G, [S], Rev), reverse(Rev, Path).

main :-
    path(a, f, First), format("First path found by DFS: ~w~n", [First]),
    writeln('All paths a -> f:'),
    forall(path(a, f, P), format("  ~w~n", [P])).

:- initialization(main).
