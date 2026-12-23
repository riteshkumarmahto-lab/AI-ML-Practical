# Exp 16: Semantic Network with Forward and Backward Chaining

# Semantic network as (subject, relation, object) facts
facts = {
    ("tweety", "is_a", "canary"),
    ("canary", "is_a", "bird"),
    ("bird", "is_a", "animal"),
    ("canary", "colour", "yellow"),
    ("bird", "can", "fly"),
    ("animal", "can", "breathe"),
}

def forward_chaining(kb):
    """Rule: X is_a Y and Y has (r, o)  =>  X has (r, o). Repeat until no new fact."""
    kb = set(kb)
    while True:
        new = set()
        for (x, r1, y) in kb:
            if r1 != "is_a":
                continue
            for (y2, r2, o) in kb:
                if y2 == y:
                    new.add((x, r2, o))
        if new <= kb:
            return kb
        kb |= new

def backward_chaining(goal, kb):
    """Prove goal by checking it directly or via a parent in the is_a chain."""
    if goal in kb:
        return True
    s, r, o = goal
    return any(backward_chaining((p, r, o), kb) for (x, rel, p) in kb if x == s and rel == "is_a")

if __name__ == "__main__":
    inferred = forward_chaining(facts) - facts
    print("New facts inferred by forward chaining:")
    for f in sorted(inferred):
        print("  ", f)

    print("\nBackward chaining queries:")
    for q in [("tweety", "can", "fly"), ("tweety", "can", "breathe"),
              ("tweety", "colour", "yellow"), ("tweety", "can", "swim")]:
        print(f"  {q} ->", backward_chaining(q, facts))
