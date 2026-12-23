% Exp 3: append, reverse, member search and length of a list

my_append([], L, L).
my_append([H|T], L, [H|R]) :- my_append(T, L, R).

my_reverse([], []).
my_reverse([H|T], R) :- my_reverse(T, RT), my_append(RT, [H], R).

my_member(X, [X|_]).
my_member(X, [_|T]) :- my_member(X, T).

my_length([], 0).
my_length([_|T], N) :- my_length(T, N1), N is N1 + 1.

main :-
    my_append([1,2,3], [4,5], A), format("Append  : ~w~n", [A]),
    my_reverse([1,2,3,4], R),     format("Reverse : ~w~n", [R]),
    ( my_member(3, [1,2,3]) -> writeln('Member  : 3 is in the list') ; writeln('Member  : 3 not found') ),
    ( my_member(9, [1,2,3]) -> writeln('Member  : 9 is in the list') ; writeln('Member  : 9 not found') ),
    my_length([a,b,c,d], N),      format("Length  : ~w~n", [N]).

:- initialization(main).
