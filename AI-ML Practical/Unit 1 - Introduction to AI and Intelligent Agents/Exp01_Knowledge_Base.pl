% Exp 1: Simple Knowledge Base (Student-Course Database)
% Run: swipl -q -s Exp01_Knowledge_Base.pl   (SWI-Prolog)

% ---- Facts (predicates) ----
student(sample).  student(amit).  student(riya).
course(ai).  course(ml).  course(dbms).

enrolled(sample, ai).   enrolled(sample, ml).
enrolled(amit, dbms).   enrolled(riya, ai).

likes(sample, ai).  likes(amit, dbms).  likes(riya, ml).

% ---- Clauses (rules) ----
classmates(X, Y) :- enrolled(X, C), enrolled(Y, C), X \= Y.
happy(S) :- enrolled(S, C), likes(S, C).

% ---- Goals ----
main :-
    write('Courses of sample: '), forall(enrolled(sample, C), (write(C), write(' '))), nl,
    write('Students in ai: '),    forall(enrolled(S, ai), (write(S), write(' '))), nl,
    write('Classmates of sample: '), forall(classmates(sample, Y), (write(Y), write(' '))), nl,
    write('Happy students: '),    forall(happy(H), (write(H), write(' '))), nl.

:- initialization(main).
