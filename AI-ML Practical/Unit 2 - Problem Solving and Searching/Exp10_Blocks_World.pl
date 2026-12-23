% Exp 10: Blocks World - represent state and validate stacking

block(a).  block(b).  block(c).  block(d).

% State: c on table, b on c, a on b ; d on table
on(a, b).  on(b, c).
on_table(c).  on_table(d).

clear(X) :- block(X), \+ on(_, X).

% X can be stacked on Y if both are clear and different
can_stack(X, Y) :- block(X), block(Y), X \= Y, clear(X), clear(Y).

% A state is valid if each block is on the table or on exactly one block,
% and no block carries two blocks.
valid_state :-
    forall(block(B), ( on_table(B) ; on(B, _) )),
    \+ ( on(B, _), on_table(B) ),
    \+ ( on(A1, X), on(A2, X), A1 \= A2 ).

main :-
    ( valid_state -> writeln('Current state is VALID') ; writeln('Current state is INVALID') ),
    write('Clear blocks: '), forall(clear(X), (write(X), write(' '))), nl,
    ( can_stack(a, d) -> writeln('a can be stacked on d') ; writeln('a cannot be stacked on d') ),
    ( can_stack(d, b) -> writeln('d can be stacked on b') ; writeln('d cannot be stacked on b (b is not clear)') ).

:- initialization(main).
