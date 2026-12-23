% Exp 11: Water Jug Problem (4L and 3L jug, get exactly 2L in the 4L jug)

% State s(X, Y): X litres in 4L jug, Y litres in 3L jug
move(s(X,Y), s(4,Y)) :- X < 4.                                   % fill 4L
move(s(X,Y), s(X,3)) :- Y < 3.                                   % fill 3L
move(s(X,Y), s(0,Y)) :- X > 0.                                   % empty 4L
move(s(X,Y), s(X,0)) :- Y > 0.                                   % empty 3L
move(s(X,Y), s(X1,Y1)) :- X > 0, Y < 3, T is min(X, 3-Y), X1 is X-T, Y1 is Y+T.   % 4L -> 3L
move(s(X,Y), s(X1,Y1)) :- Y > 0, X < 4, T is min(Y, 4-X), X1 is X+T, Y1 is Y-T.   % 3L -> 4L

% BFS over states so the answer is the shortest sequence
solve(Path) :- bfs([[s(0,0)]], [s(0,0)], Path).

bfs([[s(2,Y)|T]|_], _, Path) :- !, reverse([s(2,Y)|T], Path).
bfs([[S|T]|Rest], Vis, Path) :-
    findall([N,S|T], (move(S, N), \+ member(N, Vis)), New),
    findall(N, member([N|_], New), Ns),
    append(Vis, Ns, Vis2),
    append(Rest, New, Queue),
    bfs(Queue, Vis2, Path).

main :-
    solve(P), writeln('Sequence of states (4L, 3L):'),
    forall(member(s(X,Y), P), format("  (~w, ~w)~n", [X, Y])).

:- initialization(main).
