% Exp 5: Classify students as topper / average / fail using rules

% marks(Student, Percentage)
marks(sample, 88).  marks(amit, 62).  marks(riya, 35).  marks(neha, 91).  marks(raj, 48).

grade(S, topper)  :- marks(S, M), M >= 75.
grade(S, average) :- marks(S, M), M >= 40, M < 75.
grade(S, fail)    :- marks(S, M), M < 40.

main :-
    forall(marks(S, M), (grade(S, G), format("~w (~w%) -> ~w~n", [S, M, G]))).

:- initialization(main).
