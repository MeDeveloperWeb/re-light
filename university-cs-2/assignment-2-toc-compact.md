# Computer Science — Semester II Assignments

---

# Assignment 2: Theory of Computation (MSCTCC205)

---

## Q1. What do you mean by Pumping Lemma? Detail its role in CFG.

### Pumping Lemma

Theoretical tool to prove languages do NOT belong to a specific class. If language satisfies pumping lemma, doesn't guarantee membership (necessary, not sufficient).

**Formal Statement:** If L is CFG, there exists pumping length p such that any string s ∈ L with |s| ≥ p can be divided as s = uvxyz where:
1. |vy| > 0 (at least one is non-empty)
2. |vxy| ≤ p
3. For all i ≥ 0: uv^i xy^i z ∈ L

Two substrings (v, y) pump simultaneously due to CFG's nested structure.

### Role in CFG

**Primary Use:** Prove languages are NOT context-free. Assume L is CFG → apply lemma → reach contradiction → L is not CFG.

**Example:** L = {a^n b^n c^n | n ≥ 1} is NOT CFG because |vxy| ≤ p means vxy spans at most 2 symbol groups. Pumping any configuration creates unequal counts → not in L → contradiction.

**Significance:** Distinguishes CFG from context-sensitive languages in Chomsky hierarchy. Shows CFG handles nesting (a^n b^n) but not cross-serial dependencies (a^n b^n c^n).

---

## Q2. Describe Push Down Automata with a suitable example.

### Definition

PDA = Finite Automaton + Stack. Recognizes context-free languages. At each step: read input, check stack top, make transition (push/pop/no-change).

**Formal:** M = (Q, Σ, Γ, δ, q0, Z0, F)
- Q = states, Σ = input alphabet, Γ = stack alphabet
- δ: Q × (Σ ∪ {ε}) × Γ → P(Q × Γ*)
- q0 = start state, Z0 = initial stack symbol
- F = accepting states

Acceptance: by final state OR empty stack.

### Example: L = {a^n b^n | n ≥ 1}

M = ({q0, q1, q2}, {a, b}, {A, Z0}, δ, q0, Z0, {q2})

**Transitions:**
- δ(q0, a, Z0) = {(q0, AZ0)} — push A on 'a'
- δ(q0, a, A) = {(q0, AA)} — continue pushing A
- δ(q0, b, A) = {(q1, ε)} — switch to q1, pop A
- δ(q1, b, A) = {(q1, ε)} — keep popping
- δ(q1, ε, Z0) = {(q2, Z0)} — accept when only Z0 left

**Trace "aabb":**
| Input | State | Stack |
|-------|-------|-------|
| aabb  | q0    | Z0    |
| abb   | q0    | AZ0   |
| bb    | q0    | AAZ0  |
| b     | q1    | AZ0   |
| ε     | q1    | Z0    |
| ε     | q2    | Z0    | ✓ Accept

---

## Q3. Detail the process to convert NFA to DFA with a suitable example.

### Subset Construction Algorithm

**Key Idea:** Each DFA state = set of NFA states. Track all possible NFA states simultaneously.

**Steps:**
1. Compute ε-closure for each NFA state
2. DFA start state = ε-closure(q0)
3. For each unprocessed DFA state and input symbol:
   - Compute move(current_set, a) = union of δ(q, a) for all q in set
   - ε-closure result = new DFA state
   - Record transition
4. Repeat until no new states
5. DFA accepting state = any state containing NFA accepting state

### Example

**NFA:** δ(q0, a) = {q0, q1}, δ(q0, b) = {q0}, δ(q1, b) = {q2}, q2 accepting

| DFA State | a | b |
|-----------|---|---|
| {q0}      | {q0,q1} | {q0} |
| {q0,q1}   | {q0,q1} | {q0,q2} |
| {q0,q2}*  | {q0,q1} | {q0} |

**Strings ending with "ab":** aab ✓, aaab ✓, aba ✗

Worst case: NFA with n states → DFA with 2^n states (usually much smaller in practice).

---

## Q4. Write short notes on the following:

### (a) Derivation Tree and Ambiguity

**Derivation Tree:** Graphical representation of string derivation from start symbol. Root = start, internal nodes = non-terminals, leaves = terminals. Reading leaves left-to-right gives derived string (yield).

**Ambiguity:** Grammar is ambiguous if one string has multiple distinct parse trees. Example: E → E+E | E*E | id. String "id+id*id" has two trees—one prioritizing +, another *. 

**Problem:** Different trees = different semantics. In compilers, ambiguity causes incorrect evaluation. **Solution:** Rewrite grammar (add precedence) or use disambiguating rules in parser.

### (b) Parsing

Process of analyzing token sequence according to grammar rules. Parser produces parse tree from token stream.

**Top-Down:** Starts from start symbol, derives input. 
- Recursive Descent: simple, can't handle left recursion
- LL(1): left-to-right, leftmost derivation, one lookahead

**Bottom-Up:** Starts from input, reduces to start symbol.
- SLR: simple
- CLR: most powerful, large tables
- LALR: practical balance, used by YACC/Bison

**Practice:** Most compilers use LALR(1) or recursive descent.

### (c) Kleene's Theorem

Three equivalent characterizations of regular languages:

1. **Regular Expressions (RE)**
2. **Deterministic Finite Automata (DFA)**
3. **Non-deterministic Finite Automata (NFA)**

**Statement:** Language is regular ⟺ can be described by RE ⟺ recognized by finite automaton.

**Proof Components:**
- DFA → NFA: trivial (DFA is NFA)
- NFA → DFA: subset construction
- RE → NFA: Thompson's construction
- DFA → RE: state elimination

**Significance:** RE and finite automata are equivalent in power—just different representations. Compilers convert regex patterns to DFA for fast matching. Practically important: RE is human-friendly, DFA is machine-friendly.

---
