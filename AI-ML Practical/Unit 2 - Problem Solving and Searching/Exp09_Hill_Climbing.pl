% Exp 9: Hill Climbing - maximise f(x) = -(x-7)^2 + 50

f(X, Y) :- Y is -(X - 7) * (X - 7) + 50.

% climb(Current, Best): move to the better neighbour until none is better
climb(X, Best) :-
    f(X, F), format("x = ~w, f(x) = ~w~n", [X, F]),
    Up is X + 1, Down is X - 1,
    f(Up, FU), f(Down, FD),
    (   FU > F, FU >= FD -> climb(Up, Best)
    ;   FD > F           -> climb(Down, Best)
    ;   Best = X ).

main :-
    writeln('Start at x = 0'), climb(0, B), f(B, FB),
    format("Optimum found at x = ~w with f(x) = ~w~n", [B, FB]).

:- initialization(main).
