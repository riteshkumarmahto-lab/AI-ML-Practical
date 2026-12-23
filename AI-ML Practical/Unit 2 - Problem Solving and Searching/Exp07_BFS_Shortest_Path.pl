% Exp 7: Breadth-First Search - shortest path between two nodes

edge(a, b).  edge(a, c).  edge(b, d).  edge(c, d).  edge(c, e).  edge(d, f).  edge(e, f).
conn(X, Y) :- edge(X, Y) ; edge(Y, X).

% bfs(Start, Goal, Path)
bfs(Start, Goal, Path) :- bfs_q([[Start]], Goal, [Start], Rev), reverse(Rev, Path).

bfs_q([[Goal|T]|_], Goal, _, [Goal|T]) :- !.
bfs_q([[N|T]|Rest], Goal, Vis, Path) :-
    findall([M,N|T], (conn(N, M), \+ member(M, Vis)), New),
    findall(M, member([M|_], New), Ms),
    append(Vis, Ms, Vis2),
    append(Rest, New, Queue),           % FIFO queue => shortest path first
    bfs_q(Queue, Goal, Vis2, Path).

main :-
    bfs(a, f, P), length(P, L), Edges is L - 1,
    format("Shortest path a -> f: ~w  (~w edges)~n", [P, Edges]).

:- initialization(main).
