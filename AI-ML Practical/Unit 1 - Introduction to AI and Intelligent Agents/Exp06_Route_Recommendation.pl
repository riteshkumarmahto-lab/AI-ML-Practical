% Exp 6: Travel Route Recommendation System

% road(City1, City2, Distance_km)  (two-way roads)
road(raipur, durg, 40).     road(durg, bhilai, 10).
road(raipur, bilaspur, 115). road(bhilai, nagpur, 280).
road(bilaspur, nagpur, 400). road(raipur, nagpur, 290).

link(A, B, D) :- road(A, B, D) ; road(B, A, D).

% route(Start, End, Visited, Path, Distance)
route(A, B, _, [A, B], D) :- link(A, B, D).
route(A, B, Vis, [A|P], D) :-
    link(A, C, D1), \+ member(C, Vis), C \= B,
    route(C, B, [C|Vis], P, D2), D is D1 + D2.

all_routes(A, B) :-
    forall(route(A, B, [A], P, D), format("Route ~w  (~w km)~n", [P, D])).

best_route(A, B) :-
    findall(D-P, route(A, B, [A], P, D), L), keysort(L, [BD-BP|_]),
    format("Recommended (shortest): ~w  (~w km)~n", [BP, BD]).

main :-
    writeln('All routes from raipur to nagpur:'), all_routes(raipur, nagpur),
    best_route(raipur, nagpur).

:- initialization(main).
