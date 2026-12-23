% Exp 13: Rule-based expert system for disease diagnosis (IF-THEN rules)

:- dynamic has/1.

% ---- Patient symptoms (facts) ----
has(fever).  has(cough).  has(body_ache).

% ---- IF-THEN rules ----
disease(flu)     :- has(fever), has(cough), has(body_ache).
disease(cold)    :- has(cough), has(sneezing), \+ has(fever).
disease(malaria) :- has(fever), has(chills), has(sweating).
disease(typhoid):- has(fever), has(headache), has(stomach_pain).

% Closed-world: a symptom not listed in the facts is treated as absent

main :-
    writeln('Patient symptoms: fever, cough, body_ache'),
    findall(D, disease(D), L),
    (   L == [] -> writeln('No disease matches the symptoms')
    ;   forall(member(D, L), format("Possible diagnosis: ~w~n", [D])) ).

:- initialization(main).
