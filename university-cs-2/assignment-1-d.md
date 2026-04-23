# Computer Science — Semester II Assignments

---

# Assignment 1: Information Security (MSCTCC204)

---

## Q1. Define digital signature and its working flow with a neat diagram and an algorithm.

### What is Digital Signature?

A digital signature is basically an electronic version of a handwritten signature but much more secure. It is a mathematical technique that we use to verify two things — first, that the message really came from the person who claims to have sent it (authentication), and second, that nobody tampered with the message during transmission (integrity). It also provides non-repudiation, meaning the sender cannot later deny that they sent the message.

Digital signatures work using asymmetric cryptography, where we have two keys — a private key (which only the sender knows) and a public key (which everyone can access).

### Working Flow of Digital Signature

The whole process has two phases — Signing and Verification.

**Phase 1 — Signing (Sender Side):**

Step 1: The sender prepares the original message that needs to be sent.

Step 2: A hash function (like SHA-256) is applied on the original message. This gives us a fixed-length output called message digest. Think of it as a fingerprint of the message — even if you change one character in the message, the hash will be completely different.

Step 3: The sender then encrypts this hash value using their own private key. This encrypted hash becomes the digital signature.

Step 4: The digital signature is attached with the original message and both are sent to the receiver.

**Phase 2 — Verification (Receiver Side):**

Step 1: The receiver gets the message along with the digital signature.

Step 2: The receiver applies the same hash function on the received message and gets a hash value (let's call it Hash-A).

Step 3: The receiver decrypts the digital signature using the sender's public key. This gives another hash value (let's call it Hash-B).

Step 4: Now the receiver compares Hash-A and Hash-B. If both are equal, it means the message is authentic and has not been tampered with. If they don't match, the message is either altered or the signature is invalid.

### Diagram

```
SENDER SIDE:
+------------------+
| Original Message |
+------------------+
        |
        v
+------------------+
| Hash Function    |  ------>  [Message Digest]
| (SHA-256)        |
+------------------+
                                    |
                                    v
                        +------------------------+
                        | Encrypt with Sender's  |
                        | PRIVATE KEY            |
                        +------------------------+
                                    |
                                    v
                        +------------------------+
                        |  Digital Signature     |
                        +------------------------+
                                    |
        +---------------------------+
        |                           |
        v                           v
+------------------+     +-------------------+
| Original Message |  +  | Digital Signature |  ---> Send to Receiver
+------------------+     +-------------------+


RECEIVER SIDE:
+-------------------+          +-------------------+
| Received Message  |          | Digital Signature  |
+-------------------+          +-------------------+
        |                               |
        v                               v
+------------------+         +------------------------+
| Hash Function    |         | Decrypt with Sender's  |
| (same algorithm) |         | PUBLIC KEY             |
+------------------+         +------------------------+
        |                               |
        v                               v
    [Hash-A]                        [Hash-B]
        |                               |
        +----------+    +--------------+
                   |    |
                   v    v
            +--------------+
            |   Compare    |
            +--------------+
                   |
          +--------+--------+
          |                 |
     MATCH               NO MATCH
   (Valid Signature)   (Invalid Signature)
```

### RSA Digital Signature Algorithm

**Key Generation:**
1. Choose two large prime numbers p and q
2. Compute n = p × q
3. Compute φ(n) = (p-1)(q-1)
4. Choose e such that 1 < e < φ(n) and gcd(e, φ(n)) = 1
5. Find d such that d × e ≡ 1 (mod φ(n))
6. Public key = (e, n), Private key = (d, n)

**Signing:** S = h^d mod n (where h = Hash of message)

**Verification:** h' = S^e mod n. If h' equals Hash of received message, signature is valid.

---

## Q2. Describe AAAAA (5 A's) in Information Security.

The five A's form a complete framework for information security. They stand for **Authentication, Authorization, Accounting, Assurance, and Availability**.

### (a) Authentication

Authentication is the process of verifying who you are. It answers the question — "Are you really who you claim to be?"

Authentication can be based on:
- **Something you know** — passwords, PINs, security questions
- **Something you have** — smart cards, OTP on phone, security tokens
- **Something you are** — fingerprints, retina scan, face recognition

Multi-factor authentication (MFA) combines two or more of these factors. For example, bank login needs password + OTP. Common protocols include Kerberos, LDAP, RADIUS.

### (b) Authorization

Authorization happens after authentication. Once the system knows who you are, authorization decides what you can and cannot do. It answers — "What permissions do you have?"

Common authorization models:
- **DAC (Discretionary Access Control):** Owner decides who gets access
- **MAC (Mandatory Access Control):** Central authority controls access using security labels (used in military)
- **RBAC (Role-Based Access Control):** Permissions given based on roles like admin, editor, viewer — most commonly used in organizations
- **ABAC (Attribute-Based):** Decisions based on attributes like user role, time of day, location

### (c) Accounting (Auditing)

Accounting means tracking and recording what users do on the system. It answers — "What did you do, and when?"

This involves maintaining logs of user activities — login times, files accessed, changes made, commands executed. These logs are critical for detecting security breaches, forensic analysis after incidents, and compliance with regulations like GDPR. Tools used include SIEM systems, syslog, Windows Event Viewer.

### (d) Assurance

Assurance means how confident we are that our security measures are actually working. It answers — "Are our security controls really protecting us?"

Assurance is achieved through regular penetration testing, vulnerability assessments, security audits, compliance with standards like ISO 27001 and NIST, code reviews, and risk management. This is not a one-time thing — it needs to be done continuously because new threats keep emerging.

### (e) Availability

Availability ensures that systems and data are accessible to authorized users whenever they need them. It answers — "Can I access the system when I need it?"

Threats to availability include DDoS attacks, hardware failures, power outages, ransomware, and software bugs. To ensure availability we use redundancy (backup servers), load balancing, failover mechanisms, regular backups, and disaster recovery plans.

Together these five A's create a comprehensive security framework — Authentication verifies identity, Authorization controls access, Accounting tracks activity, Assurance validates security effectiveness, and Availability keeps systems running.

---

## Q3. Detail the DES and AES implementation and their merits.

### DES (Data Encryption Standard)

DES is a symmetric-key block cipher adopted by NIST in 1977. It was developed by IBM and was the standard for encryption for many years.

**Key Features:** Block size = 64 bits, Key size = 56 bits (8 bits used for parity), Rounds = 16, Structure = Feistel Network

**How DES Works:**

**Step 1 — Initial Permutation:** The 64-bit plaintext block undergoes an initial permutation where bits are rearranged according to a fixed table.

**Step 2 — Splitting:** After permutation, the block is split into Left half (L0, 32 bits) and Right half (R0, 32 bits).

**Step 3 — 16 Rounds of Feistel Function:** In each round:
- Right half is expanded from 32 to 48 bits (Expansion Permutation)
- XOR with the 48-bit round key (subkey)
- Result passes through 8 S-boxes (6 bits input → 4 bits output each), reducing 48 bits back to 32 bits. S-boxes are the core security component — they provide non-linearity.
- Result undergoes P-box permutation
- XOR with left half
- Halves are swapped

Formula: Li = Ri-1, Ri = Li-1 ⊕ f(Ri-1, Ki)

**Step 4 — Key Schedule:** 16 subkeys (48 bits each) are generated from the 56-bit main key using permuted choice and left shifts.

**Step 5 — Final Permutation:** After 16 rounds, halves are combined and inverse of initial permutation is applied.

**Triple DES (3DES):** Since 56-bit key is too short now, 3DES applies DES three times: C = E(K3, D(K2, E(K1, P))). Effective key length becomes 112 or 168 bits.

### AES (Advanced Encryption Standard)

AES replaced DES in 2001. Originally called Rijndael, designed by Vincent Rijmen and Joan Daemen.

**Key Features:** Block size = 128 bits, Key sizes = 128/192/256 bits, Rounds = 10/12/14 respectively, Structure = Substitution-Permutation Network (SPN)

**How AES Works:**

AES operates on a 4×4 matrix of bytes called the State.

**Step 1 — Key Expansion:** Original key is expanded into round keys for all rounds.

**Step 2 — Initial Round:** AddRoundKey — XOR state with first round key.

**Step 3 — Main Rounds (9/11/13 times):** Each round has four operations:
- **SubBytes:** Each byte substituted using S-box (provides non-linearity)
- **ShiftRows:** Rows shifted cyclically left (Row 0 → no shift, Row 1 → 1 position, Row 2 → 2, Row 3 → 3)
- **MixColumns:** Each column multiplied by fixed polynomial matrix (provides diffusion)
- **AddRoundKey:** XOR with round key

**Step 4 — Final Round:** SubBytes → ShiftRows → AddRoundKey (no MixColumns).

### Comparison and Merits

| Feature | DES | AES |
|---------|-----|-----|
| Key Length | 56 bits | 128/192/256 bits |
| Block Size | 64 bits | 128 bits |
| Rounds | 16 | 10/12/14 |
| Structure | Feistel | SPN |
| Security | Vulnerable to brute force | Highly secure |
| Speed | Slower in software | Faster |

**Merits of DES:** Simple to implement, well-studied over decades, encryption and decryption use same circuit in Feistel structure, 3DES provides backward compatibility.

**Merits of AES:** Much stronger security with larger keys, faster in both hardware and software, modern CPUs have AES-NI instructions, flexible key sizes, resistant to all known attacks, worldwide standard.

---

## Q4. Detail cryptography with its major kinds and elaborate its merits and demerits.

### What is Cryptography?

Cryptography is the science of transforming information into a secure format so that only authorized parties can read it. The word comes from Greek — "kryptos" (hidden) and "graphein" (to write). It is the backbone of information security.

**Basic Terms:**
- **Plaintext:** Original readable message
- **Ciphertext:** Encrypted unreadable version
- **Encryption:** Converting plaintext to ciphertext
- **Decryption:** Converting ciphertext back to plaintext
- **Key:** Information that determines the encryption output

### Type 1: Symmetric Key Cryptography

Same key is used for both encryption and decryption. Both sender and receiver must share this secret key beforehand.

**Examples:** DES, 3DES, AES, Blowfish, RC4, Twofish

Two subtypes:
- **Block ciphers:** Encrypt data in fixed-size blocks (AES = 128-bit blocks)
- **Stream ciphers:** Encrypt one bit/byte at a time (faster, used for real-time applications)

**Merits:**
- Very fast — 100 to 1000 times faster than asymmetric
- Computationally efficient, less processing power needed
- Simple to implement
- Strong security with long keys (AES-256)
- Good for bulk data encryption

**Demerits:**
- Key distribution problem — how to securely share the key?
- Key management issue — n users need n(n-1)/2 keys
- No non-repudiation — both parties have same key
- No built-in authentication

### Type 2: Asymmetric Key Cryptography (Public Key)

Uses two different but mathematically related keys — public key (shared openly) and private key (kept secret). What one encrypts, only the other can decrypt.

**Examples:** RSA, Diffie-Hellman, ElGamal, ECC, DSA

**Merits:**
- Solves key distribution problem — public key can be shared openly
- Better key management — only 2n keys for n users
- Provides non-repudiation through digital signatures
- Enables digital signatures, certificates, PKI

**Demerits:**
- Much slower than symmetric (100-1000x slower)
- More processing power and memory needed
- Larger key sizes required (RSA needs 2048-4096 bits)
- Vulnerable to future quantum computing attacks
- Complex to implement correctly

### Type 3: Hash Functions

Takes input of any length and produces fixed-length output (hash/digest). One-way function — cannot reverse to get original input.

**Properties:** Deterministic, fixed output length, avalanche effect, collision resistant, pre-image resistant.

**Examples:** MD5 (128-bit, now insecure), SHA-1 (deprecated), SHA-256 (widely used), SHA-3, bcrypt

**Merits:**
- Very fast to compute
- Fixed output size — efficient for storage
- Essential for data integrity verification
- Used in password storage, digital signatures, blockchain

**Demerits:**
- Cannot be used for encryption/decryption (irreversible)
- Older algorithms (MD5, SHA-1) are broken
- Susceptible to brute force attacks on passwords

### Hybrid Cryptography (Real-World Usage)

In practice, most systems use a combination. For example, in HTTPS: asymmetric crypto is used first to exchange a symmetric session key, then symmetric crypto encrypts the actual data (because it's faster), and hash functions verify integrity. This gives us the best of all three.

---
---

# Assignment 2: Theory of Computation (MSCTCC205)

---

## Q1. What do you mean by Pumping Lemma? Detail its role in CFG.

### What is Pumping Lemma?

Pumping Lemma is a theoretical tool in formal language theory that we use to prove that certain languages do NOT belong to a particular language class. The basic idea is — if a language belongs to a certain class, then all sufficiently long strings in that language must have a specific repeatable (pumpable) structure. If we can show that a language doesn't have this structure, then it can't belong to that class.

Important thing to note — Pumping Lemma is a necessary condition, not sufficient. If a language satisfies the pumping lemma, it doesn't guarantee the language belongs to that class. But if it doesn't satisfy, we can be sure it doesn't belong.

### Pumping Lemma for Context-Free Languages

**Formal Statement:** If L is a context-free language, then there exists a constant p (pumping length) such that for any string s in L with |s| ≥ p, s can be divided into five parts: **s = uvxyz**, where:
1. |vy| > 0 (at least one of v or y is non-empty)
2. |vxy| ≤ p
3. For all i ≥ 0, uv^i xy^i z ∈ L

Notice that two substrings (v and y) are pumped simultaneously and by the same amount. This is because CFGs can generate nested structures, so pumping happens in two places.

### Intuition Behind It

The intuition comes from parse trees. In a CFG, if a string is long enough, the parse tree must be tall enough that some non-terminal variable A appears twice on the same path from root to leaf. When this happens, we can "pump" the subtree — we can repeat the structure between the two A occurrences any number of times, or remove it completely.

### Role in CFG

**1. Proving languages are NOT context-free:** This is the primary use. We assume the language is context-free, apply the lemma, and if we reach a contradiction, the language is not context-free.

**2. Understanding CFG limitations:** Pumping lemma helps us understand what CFGs can and cannot express. CFGs handle nested dependencies (like a^n b^n) but cannot handle cross-serial dependencies (like a^n b^n c^n).

**3. Language classification in Chomsky hierarchy:** Helps distinguish context-free from context-sensitive languages.

### Example: Proving L = {a^n b^n c^n | n ≥ 1} is NOT context-free

Assume L is context-free. By pumping lemma, there exists pumping length p. Take s = a^p b^p c^p. Clearly |s| = 3p ≥ p and s ∈ L.

By lemma, s = uvxyz where |vy| > 0 and |vxy| ≤ p.

Since |vxy| ≤ p, the substring vxy can span at most two of the three symbol groups (a's, b's, c's).

- If vxy falls within a's only → pumping changes only a's count → unequal counts → not in L
- If vxy spans a's and b's → pumping changes a's and b's but not c's → not in L
- Similarly for other cases

In ALL cases, we get contradiction. Therefore L = {a^n b^n c^n} is NOT context-free.

---

## Q2. Describe Push Down Automata with a suitable example.

### Definition

A Push Down Automaton (PDA) is a computational model that extends the finite automaton by adding a **stack** (last-in, first-out memory). While finite automaton can recognize regular languages, PDA can recognize context-free languages. The stack gives PDA additional memory to handle nested structures that finite automata cannot.

### Formal Definition

PDA is a 7-tuple: M = (Q, Σ, Γ, δ, q0, Z0, F), where:
- **Q** = finite set of states
- **Σ** = input alphabet
- **Γ** = stack alphabet
- **δ** = transition function: Q × (Σ ∪ {ε}) × Γ → P(Q × Γ*)
- **q0** = initial state
- **Z0** = initial stack symbol
- **F** = set of accepting/final states

### How PDA Works

At each step, the PDA:
1. Reads current state
2. Reads next input symbol (or does ε-transition)
3. Looks at top symbol on stack
4. Based on these three, decides: next state and what to do with stack (push, pop, or no change)

A string is accepted if after reading entire input, PDA is in a final state (acceptance by final state) or stack is empty (acceptance by empty stack).

### Example: PDA for L = {a^n b^n | n ≥ 1}

This language has strings like ab, aabb, aaabbb — equal number of a's followed by equal number of b's.

**PDA Design:**

M = ({q0, q1, q2}, {a, b}, {A, Z0}, δ, q0, Z0, {q2})

**Transitions:**
1. δ(q0, a, Z0) = {(q0, AZ0)} — reading 'a' at start: push A
2. δ(q0, a, A) = {(q0, AA)} — reading more a's: keep pushing A
3. δ(q0, b, A) = {(q1, ε)} — first 'b': pop A, switch to state q1
4. δ(q1, b, A) = {(q1, ε)} — more b's: keep popping A
5. δ(q1, ε, Z0) = {(q2, Z0)} — all A's popped, only Z0 left: accept

**Trace for "aabb":**

| Step | State | Input Left | Stack (top→bottom) | Action |
|------|-------|------------|-------------------|--------|
| 0 | q0 | aabb | Z0 | Start |
| 1 | q0 | abb | AZ0 | Push A |
| 2 | q0 | bb | AAZ0 | Push A |
| 3 | q1 | b | AZ0 | Pop A, switch state |
| 4 | q1 | ε | Z0 | Pop A |
| 5 | q2 | ε | Z0 | Accept! |

String "aabb" ends in accepting state q2 — accepted correctly.

**Trace for "aab" (should reject):**

| Step | State | Input Left | Stack | Action |
|------|-------|------------|-------|--------|
| 0 | q0 | aab | Z0 | Start |
| 1 | q0 | ab | AZ0 | Push A |
| 2 | q0 | b | AAZ0 | Push A |
| 3 | q1 | ε | AZ0 | Pop A |

Input finished but state is q1 (not accepting) and stack still has A. Rejected — correct because "aab" is not in L.

### Significance

PDA is the computational model that corresponds exactly to context-free grammars. A language is context-free if and only if some PDA recognizes it. PDAs are used practically in compiler design for syntax analysis (parsing).

---

## Q3. Detail the process to convert NFA to DFA with a suitable example.

### Background

NFA (Non-deterministic Finite Automaton) and DFA (Deterministic Finite Automaton) both recognize regular languages and are equivalent in power. The difference is:
- **DFA:** Exactly one transition for each state-symbol pair. No ambiguity. No ε-transitions.
- **NFA:** Can have zero, one, or multiple transitions. Can have ε-transitions.

NFAs are easier to design but DFAs are easier to implement. So we often design as NFA first then convert to DFA.

### Subset Construction Algorithm

**Key Idea:** Each DFA state corresponds to a SET of NFA states. Because in an NFA, after reading input, we could be in multiple states simultaneously. DFA tracks all possible states as one combined state.

**Algorithm Steps:**

**Step 1 — Compute ε-closure:** For each NFA state, find all states reachable via ε-transitions. ε-closure(q) = set of all states reachable from q by zero or more ε-transitions.

**Step 2 — DFA start state:** d0 = ε-closure(q0)

**Step 3 — For each unprocessed DFA state and each input symbol:**
- Compute move(current_set, a) = union of δ(q, a) for all q in current_set
- Compute ε-closure of the result → this is the new DFA state
- If new state not seen before, add to list
- Record the transition

**Step 4 — Repeat until no new DFA states.**

**Step 5 — DFA state is accepting if it contains any NFA accepting state.**

### Example

**NFA:** N = ({q0, q1, q2}, {a, b}, δ, q0, {q2})

| State | a | b |
|-------|---|---|
| q0 | {q0, q1} | {q0} |
| q1 | ∅ | {q2} |
| q2 | ∅ | ∅ |

(No ε-transitions, so ε-closure of each state is just itself)

**Start state:** {q0}

**Processing {q0}:**
- On 'a': move = {q0, q1} → new state {q0, q1}
- On 'b': move = {q0} → already exists

**Processing {q0, q1}:**
- On 'a': δ(q0,a) ∪ δ(q1,a) = {q0,q1} ∪ ∅ = {q0, q1} → exists
- On 'b': δ(q0,b) ∪ δ(q1,b) = {q0} ∪ {q2} = {q0, q2} → new state

**Processing {q0, q2}:**
- On 'a': δ(q0,a) ∪ δ(q2,a) = {q0,q1} ∪ ∅ = {q0, q1} → exists
- On 'b': δ(q0,b) ∪ δ(q2,b) = {q0} ∪ ∅ = {q0} → exists

No more new states. Done.

**Resulting DFA** (renaming: A={q0}, B={q0,q1}, C={q0,q2}):

| DFA State | a | b |
|-----------|---|---|
| →A | B | A |
| B | B | C |
| *C | B | A |

Start: A, Accepting: C (contains q2)

**Verification — "aab":**
A →a→ B →a→ B →b→ C ✓ (accepted, ends with "ab")

**Verification — "aba":**
A →a→ B →b→ C →a→ B ✗ (rejected, doesn't end with "ab")

**Note:** Worst case, NFA with n states can produce DFA with 2^n states, but practically it's much smaller.

---

## Q4. Write short notes on the following:

### (a) Derivation Tree and Ambiguity

**Derivation Tree (Parse Tree):** A derivation tree is a graphical representation of how a string is derived from the start symbol of a context-free grammar. It visually shows the structure of derivation.

Properties:
- Root = start symbol of grammar
- Internal nodes = non-terminal symbols
- Leaf nodes = terminal symbols or ε
- If node A has children X1, X2,...Xn, then A → X1X2...Xn must be a production rule
- Reading leaves left to right gives the derived string (yield)

**Ambiguity:** A CFG is ambiguous if there exists at least one string that has two or more distinct parse trees. This means the same string can be derived in multiple ways.

Classic example — grammar E → E+E | E*E | id. For string "id+id*id", two different parse trees exist — one where + is applied first, another where * is applied first. Different trees give different meanings.

Ambiguity is problematic in compilers because different parse trees can lead to different semantics. Solutions: rewrite grammar to be unambiguous (introduce operator precedence), or use disambiguating rules in parser.

### (b) Parsing

Parsing is the process of analyzing a string of symbols according to the rules of a formal grammar. In compilers, parser takes tokens from lexical analyzer and produces a parse tree representing syntactic structure.

**Two main types:**

**Top-Down Parsing:** Starts from start symbol, tries to derive input string. Builds tree from root downward.
- Recursive Descent: Each non-terminal has a corresponding function. Simple but can't handle left recursion.
- LL Parsing: Left-to-right, Leftmost derivation. LL(1) uses one lookahead token.

**Bottom-Up Parsing:** Starts from input string, tries to reduce to start symbol. Builds tree from leaves upward.
- LR Parsing: Left-to-right, Rightmost derivation (in reverse). More powerful than LL.
  - SLR: Simplest form
  - CLR: Most powerful, large tables
  - LALR: Compromise — used by YACC/Bison
- Shift-Reduce: Either shifts next input onto stack or reduces top of stack using production rule.

In practice, most compilers use LALR(1) parsing or recursive descent.

### (c) Kleene's Theorem

Kleene's Theorem is a fundamental result that establishes equivalence between three ways of describing regular languages:

1. **Regular Expressions (RE)**
2. **Deterministic Finite Automata (DFA)**
3. **Non-deterministic Finite Automata (NFA)**

**Statement:** A language is regular if and only if it can be described by a regular expression, which is if and only if it is recognized by a finite automaton.

**The three parts of proof:**
- DFA → NFA: Trivial, every DFA is already an NFA
- NFA → DFA: Subset construction algorithm
- RE → NFA: Thompson's construction (base cases for ε, single symbol; union, concatenation, Kleene star handled by combining NFAs with ε-transitions)
- DFA → RE: State elimination method

**Significance:** It tells us that regular expressions and finite automata have exactly the same power — they're just different representations of the same class of languages. This is practically important because regex is easier for humans to write while automata are easier for computers to execute. Compilers use this — lexical analyzers convert regex patterns to DFA for fast pattern matching.

---
---

# Assignment 3: Data Communication (MSCTCC202)

---

## Q1. Data Traffic Congestion, Control and Quality of Service

### Part A: What is Network Congestion?

Network congestion occurs when the volume of data traffic on a network exceeds the network's capacity to handle it. When this happens, routers can't process packets fast enough, their buffers fill up, and packets get dropped or excessively delayed. It's like a traffic jam on a highway — too many cars on the same road and everyone slows down.

**Causes of Congestion:**
- **Bandwidth limitations:** Physical links have maximum data rate. When combined traffic exceeds this, congestion occurs
- **Buffer overflow:** Router memory is limited. Packets arrive faster than they can be forwarded → buffer fills → packets dropped
- **Bursty traffic:** Network traffic comes in bursts. Sudden spikes cause temporary congestion
- **Bottleneck links:** Single slow link limits throughput for entire path
- **Retransmissions:** Lost packets cause retransmission → more traffic → worse congestion (congestion collapse)

**Effects of Congestion:**
- Increased delay/latency
- Increased jitter (variation in delay)
- Packet loss
- Decreased throughput
- In worst case — congestion collapse: network throughput drops to near zero

### Part B: Congestion Control

Two broad approaches exist:

#### 1. Open-Loop Control (Prevention)

These methods try to prevent congestion before it happens, without using network feedback.

**(a) Traffic Shaping — Leaky Bucket:** Packets placed in a bucket that leaks at constant rate. No matter how bursty the input, output is smooth. Overflow packets are dropped. Enforces strict maximum rate.

**(b) Traffic Shaping — Token Bucket:** Tokens added to bucket at constant rate. Sending a packet needs a token. If tokens available, burst allowed. If bucket empty, must wait. More flexible than leaky bucket — allows controlled bursts while limiting average rate.

**(c) Retransmission Policy:** Good timers to avoid unnecessary retransmissions.

**(d) Window Policy:** Selective repeat instead of go-back-N reduces unnecessary retransmissions.

**(e) Admission Control:** In virtual circuit networks, refuse new connections when already overloaded.

#### 2. Closed-Loop Control (Reaction)

These use feedback from network to detect and respond to congestion.

**(a) Backpressure:** Congested node tells upstream node to slow down, which propagates back to source.

**(b) Choke Packets:** Congested router sends special packet directly to source saying "slow down."

**(c) Implicit Signaling:** Sender detects congestion indirectly through increased delay or packet loss. TCP uses this approach.

**(d) Explicit Signaling — ECN:** Routers set a bit in packet header when congested. Receiver echoes this to sender who reduces rate. Avoids packet drops.

#### TCP Congestion Control

TCP is the most widely deployed congestion control mechanism. It uses a congestion window (cwnd) limiting data in transit.

**Four phases:**

**Slow Start:** cwnd starts at 1 MSS. Doubles every RTT (exponential growth). Continues until cwnd reaches threshold (ssthresh) or loss occurs.

**Congestion Avoidance:** After reaching ssthresh, cwnd increases by 1 MSS per RTT (linear growth — additive increase). More cautious.

**Fast Retransmit:** If sender gets 3 duplicate ACKs → retransmit missing packet immediately without waiting for timeout.

**Fast Recovery:** After fast retransmit, set ssthresh = cwnd/2, then continue congestion avoidance (don't restart slow start). This avoids drastic reduction.

On timeout (severe congestion): ssthresh = cwnd/2, cwnd reset to 1 MSS, go back to slow start.

This is called **AIMD (Additive Increase, Multiplicative Decrease)** — grows linearly, halves on congestion. Proven to converge to fair bandwidth allocation.

### Part C: Quality of Service (QoS)

QoS refers to overall network performance as seen by users. Different applications have different needs — email tolerates seconds of delay but voice calls break with >150ms delay. QoS mechanisms prioritize traffic so critical applications get proper resources.

#### QoS Parameters

| Parameter | Description |
|-----------|-------------|
| **Bandwidth** | Max data rate (bps). Voice = ~64kbps, Video = 1-5 Mbps |
| **Delay (Latency)** | Time for packet source→destination. Includes propagation, transmission, processing, queuing delay |
| **Jitter** | Variation in delay between packets. Worst for real-time apps (choppy audio/video) |
| **Packet Loss** | % packets that never arrive. Streaming handles 1-2% loss, file transfer needs zero |
| **Reliability** | Probability of error-free delivery |

#### QoS Techniques

**1. Scheduling Algorithms:**
- **FIFO:** First come first served. No differentiation. Default but no QoS guarantee.
- **Priority Queuing:** High priority always sent first. Critical traffic gets through but low priority may starve.
- **Weighted Fair Queuing (WFQ):** Each flow gets bandwidth proportional to its weight. Fair + differentiated.
- **Round Robin:** Cycles through queues, one packet each. Basic fairness.

**2. Integrated Services (IntServ):**

Individual flows reserve resources along the path using RSVP protocol.
- Sender sends PATH message to receiver describing traffic
- Receiver sends RESV message back requesting resources
- Each router accepts or rejects reservation
- Provides strong guarantees but scalability problem — maintaining per-flow state for millions of flows in core routers is impractical

**3. Differentiated Services (DiffServ):**

More scalable approach — classifies traffic into small number of classes.
- At edge: packets marked with DSCP (DiffServ Code Point) in IP header
- Core routers just look at DSCP, treat packet according to its class
- Per-Hop Behaviors:
  - **EF (Expedited Forwarding):** Low delay, low jitter, low loss — for VoIP
  - **AF (Assured Forwarding):** Different levels of assurance
  - **BE (Best Effort):** Default, no special treatment

Widely deployed because it scales well — no per-flow state needed in core.

| Feature | Best Effort | IntServ | DiffServ |
|---------|-------------|---------|----------|
| Guarantee | None | Per-flow | Per-class |
| Scalability | High | Low | High |
| Complexity | Low | High | Medium |
| State in routers | None | Per-flow | Per-class |

### Conclusion

Congestion, congestion control, and QoS are all deeply connected. Congestion is the natural result of limited network resources facing variable demand. Control mechanisms — both preventive (open-loop) and reactive (closed-loop) — keep the network running efficiently. QoS goes beyond just managing congestion — it ensures different applications get the performance they need through scheduling, traffic shaping, and service differentiation.

---
