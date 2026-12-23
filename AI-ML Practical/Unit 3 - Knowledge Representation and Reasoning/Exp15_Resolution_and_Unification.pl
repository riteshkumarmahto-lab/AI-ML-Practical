% Exp 15: Resolution principle and Unification (theorem proving by refutation)
%
% KB:  1. p -> q      = [~p, q]
%      2. q -> r      = [~q, r]
%      3. p           = [p]
% Prove: r.   Negate the goal and add [~r]; deriving the empty clause [] proves r.

neg(n(X), X) :- !.
neg(X, n(X)).

% resolvent of two clauses on a complementary pair of literals
resolvent(C1, C2, R) :-
    member(L, C1), neg(L, NL), member(NL, C2),
    delete(C1, L, R1), delete(C2, NL, R2),
    append(R1, R2, R0), sort(R0, R).

prove(Cs) :- member([], Cs), !, writeln('Empty clause derived -> theorem PROVED').
prove(Cs) :-
    member(A, Cs), member(B, Cs), A @< B,
    resolvent(A, B, R), \+ member(R, Cs), !,
    format("Resolve ~w and ~w  =>  ~w~n", [A, B, R]),
    prove([R|Cs]).
prove(_) :- writeln('No more resolvents -> theorem NOT proved').

% ---- Unification demo (First Order Logic) ----
unify_demo :-
    T1 = loves(X, mary), T2 = loves(john, Y),
    ( T1 = T2 -> format("Unify loves(X,mary) with loves(john,Y): X = ~w, Y = ~w~n", [X, Y])
               ; writeln('Unification failed') ).

main :-
    unify_demo, nl,
    KB = [[n(p), q], [n(q), r], [p], [n(r)]],
    writeln('Clauses (with negated goal [~r]):'), forall(member(C, KB), format("  ~w~n", [C])),
    prove(KB).

:- initialization(main).
