% Exp 2: Arithmetic operations, Factorial and Fibonacci using recursion

arith(X, Y) :-
    S is X + Y, D is X - Y, P is X * Y, Q is X / Y, M is X mod Y,
    format("~w + ~w = ~w~n~w - ~w = ~w~n~w * ~w = ~w~n~w / ~w = ~w~n~w mod ~w = ~w~n",
           [X,Y,S, X,Y,D, X,Y,P, X,Y,Q, X,Y,M]).

fact(0, 1) :- !.
fact(N, F) :- N > 0, N1 is N - 1, fact(N1, F1), F is N * F1.

fib(0, 0) :- !.
fib(1, 1) :- !.
fib(N, F) :- N > 1, A is N - 1, B is N - 2, fib(A, FA), fib(B, FB), F is FA + FB.

fib_series(N) :- forall(between(0, N, I), (fib(I, F), format("~w ", [F]))), nl.

main :-
    arith(10, 3),
    fact(5, F), format("Factorial of 5 = ~w~n", [F]),
    write('Fibonacci series (first 10): '), fib_series(9).

:- initialization(main).
