% Exp 4: College Timetable Knowledge Base (faculty, subjects, classrooms)

% teaches(Faculty, Subject)
teaches(sharma, ai).   teaches(verma, dbms).   teaches(singh, os).

% class(Subject, Day, Time, Room)
class(ai,   monday,    '10:00', r101).
class(dbms, tuesday,   '11:00', r102).
class(os,   wednesday, '09:00', r103).
class(ai,   thursday,  '12:00', r101).

% ---- Rules ----
faculty_room(F, R)    :- teaches(F, S), class(S, _, _, R).
faculty_day(F, D)     :- teaches(F, S), class(S, D, _, _).
subject_schedule(S, D, T, R) :- class(S, D, T, R).
clash(S1, S2) :- class(S1, D, T, _), class(S2, D, T, _), S1 \= S2.

main :-
    write('Who teaches ai? '), forall(teaches(F, ai), (write(F), nl)),
    write('Rooms used by sharma: '), forall(faculty_room(sharma, R), (write(R), write(' '))), nl,
    write('Days verma teaches: '), forall(faculty_day(verma, D), (write(D), write(' '))), nl,
    write('Schedule of ai:'), nl,
    forall(subject_schedule(ai, D2, T, R2), format("  ~w ~w in ~w~n", [D2, T, R2])),
    ( clash(_, _) -> writeln('Clash found') ; writeln('No timetable clash') ).

:- initialization(main).
