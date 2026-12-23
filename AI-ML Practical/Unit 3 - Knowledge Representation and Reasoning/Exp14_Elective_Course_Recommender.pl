% Exp 14: Elective course recommendation based on interests and skills

% interest(Student, Area), skill(Student, Skill)
interest(sample, ai).    skill(sample, python).
interest(amit, web).     skill(amit, javascript).
interest(riya, data).    skill(riya, statistics).

% elective(Course, RequiredInterest, RequiredSkill)
elective('Machine Learning', ai,   python).
elective('Deep Learning',    ai,   python).
elective('Web Development',  web,  javascript).
elective('Data Analytics',   data, statistics).
elective('Cyber Security',   security, networking).

recommend(S, C) :- elective(C, I, K), interest(S, I), skill(S, K).

main :-
    forall(( interest(S, _), \+ \+ recommend(S, _) ),
           ( format("Electives for ~w:~n", [S]),
             forall(recommend(S, C), format("  - ~w~n", [C])) )).

:- initialization(main).
