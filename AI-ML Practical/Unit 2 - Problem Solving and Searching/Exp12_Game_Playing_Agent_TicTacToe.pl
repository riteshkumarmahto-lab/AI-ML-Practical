% Exp 12: Game-playing agent - Tic-Tac-Toe using Minimax (adversarial search)
% Board = list of 9 cells (x, o or e = empty). x maximises, o minimises.

line([1,2,3]). line([4,5,6]). line([7,8,9]).
line([1,4,7]). line([2,5,8]). line([3,6,9]).
line([1,5,9]). line([3,5,7]).

wins(B, P) :- line([X,Y,Z]), nth1(X, B, P), nth1(Y, B, P), nth1(Z, B, P).
other(x, o).  other(o, x).

replace([_|T], 1, P, [P|T]) :- !.
replace([H|T], N, P, [H|R]) :- N1 is N - 1, replace(T, N1, P, R).

play(B, P, N, B2) :- nth1(N, B, e), replace(B, N, P, B2).

% minimax(Board, PlayerToMove, Value)  : x wins = 1, o wins = -1, draw = 0
minimax(B, _, 1)  :- wins(B, x), !.
minimax(B, _, -1) :- wins(B, o), !.
minimax(B, _, 0)  :- \+ member(e, B), !.
minimax(B, P, V)  :-
    findall(V1, (play(B, P, _, B2), other(P, Q), minimax(B2, Q, V1)), Vs),
    ( P == x -> max_list(Vs, V) ; min_list(Vs, V) ).

best_move(B, P, Move) :-
    findall(V-N, (play(B, P, N, B2), other(P, Q), minimax(B2, Q, V)), L),
    keysort(L, S),
    ( P == x -> last(S, _-Move) ; S = [_-Move|_] ).

show(B) :- forall(member(R, [[1,2,3],[4,5,6],[7,8,9]]),
                  ( forall(member(I, R), (nth1(I, B, C), (C == e -> write('. ') ; format("~w ", [C])))), nl )).

game(B, _) :- wins(B, W), !, show(B), format("Winner: ~w~n", [W]).
game(B, _) :- \+ member(e, B), !, show(B), writeln('Draw').
game(B, P) :- best_move(B, P, M), play(B, P, M, B2), other(P, Q), game(B2, Q).

main :-
    B = [x,o,x, e,o,e, e,e,e],                 % o threatens column 2-5-8
    writeln('Board:'), show(B),
    best_move(B, x, M), format("Best move for x: cell ~w~n~nPlaying the game to the end:~n", [M]),
    game(B, x).

:- initialization(main).
