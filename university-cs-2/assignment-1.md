# M.Sc. Computer Science — Semester II — Assignment

**Department of Computer Science, University of Lucknow**
**Courses covered:** MSCTCC204 Information Security, MSCTCC205 Theory of Computation, MSCTCC202 Data Communication and Computer Networks

---

# PART A — INFORMATION SECURITY (MSCTCC204)

## Q.1 Define digital signature and its working flow with a neat diagram and an algorithm.

**Ans.** A **digital signature** is a cryptographic value, computed from the contents of a message and a secret signing key, which is appended to the message to authenticate its origin, guarantee its integrity, and bind the sender to the message (non-repudiation). It is the electronic analogue of a hand-written signature, but unlike the latter, it is unique to every message signed.

Digital signatures are built upon **asymmetric-key cryptography**, in which the signer possesses a private key kept secret and a mathematically related public key made available to all verifiers.

**Working Flow.** Let *M* be the message, *H(·)* a collision-resistant hash function, *K<sub>pr</sub>* the signer's private key and *K<sub>pu</sub>* the corresponding public key.

*Signing side:*
(i) The sender computes the digest *h = H(M)*.
(ii) The digest is encrypted with the private key to yield the signature *S = E<sub>K<sub>pr</sub></sub>(h)*.
(iii) The pair (*M, S*) is transmitted over the insecure channel.

*Verification side:*
(iv) The receiver recomputes *h₁ = H(M)* from the received message.
(v) He decrypts the signature as *h₂ = D<sub>K<sub>pu</sub></sub>(S)*.
(vi) If *h₁ = h₂*, the signature is declared valid; otherwise it is rejected.

**Diagram.**

```
   [ Message M ] --H()--> [ digest h ] --Encrypt(Kpr)--> [ Signature S ]
                                                              |
                             (M, S) ---------> channel --------+
                                                              |
   Receiver:  M --H()--> h1          S --Decrypt(Kpu)--> h2
                         \_______ compare _______/
                             h1 = h2  ==> valid
```

**RSA Signature Algorithm.**
1. Choose large primes *p, q*; compute *n = pq* and *φ(n) = (p−1)(q−1)*.
2. Select *e* with gcd(*e, φ(n)*) = 1 and determine *d* such that *ed ≡ 1 (mod φ(n))*.
3. Public key = (*e, n*); private key = (*d, n*).
4. Signing: *S = h<sup>d</sup> mod n*, where *h = H(M)*.
5. Verification: compute *h′ = S<sup>e</sup> mod n* and accept iff *h′ = H(M)*.

---

## Q.2 Describe the AAAAA (five A's) of Information Security.

**Ans.** The five A's constitute the operational pillars upon which an information-security programme is built. They are **Authentication, Authorization, Accounting, Assurance and Availability**.

**(i) Authentication:** the process of establishing the claimed identity of an entity. It rests on one or more of three factors — *something one knows* (password, PIN), *something one has* (smart-card, token, OTP device) and *something one is* (biometric trait). A combination of two or more factors yields **multi-factor authentication**. Standard protocols include Kerberos, RADIUS and LDAP.

**(ii) Authorization:** once identity has been established, authorization governs the privileges granted to the authenticated entity. The principal models are Discretionary Access Control (DAC), Mandatory Access Control (MAC), Role-Based Access Control (RBAC) and Attribute-Based Access Control (ABAC).

**(iii) Accounting (auditing):** the systematic recording of user activities — logins, file accesses, configuration changes — so that the trail may be reviewed for compliance, forensic analysis and intrusion detection. It answers the question "what was done, by whom, and when?"

**(iv) Assurance:** the degree of confidence, supported by objective evidence, that the security controls in place actually satisfy the stated security policy. It is attained through penetration testing, vulnerability assessments, formal evaluations (Common Criteria, ISO 27001) and continuous monitoring.

**(v) Availability:** the property that authorized users are able to access information and services whenever required. It is safeguarded through redundancy, load-balancing, fault-tolerant design, regular backups and disaster-recovery planning, thereby countering threats such as denial-of-service attacks and hardware failure.

---

## Q.3 Detail the implementation of DES and AES and their merits.

**Ans.** Both DES and AES are **symmetric-key block ciphers** endorsed as Federal Standards by NIST.

**Data Encryption Standard (DES).** Adopted in 1977, DES encrypts a 64-bit plaintext block under a 56-bit key (64 bits with parity) using a 16-round **Feistel network**.

*Implementation:* The plaintext undergoes an **Initial Permutation (IP)** and is split into halves *L<sub>0</sub>, R<sub>0</sub>* of 32 bits each. For *i* = 1 to 16:
  *L<sub>i</sub> = R<sub>i−1</sub>*, *R<sub>i</sub> = L<sub>i−1</sub> ⊕ f(R<sub>i−1</sub>, K<sub>i</sub>)*,
where the round function *f* expands *R* to 48 bits, XORs with the 48-bit subkey *K<sub>i</sub>*, passes the result through eight 6-to-4-bit **S-boxes** and then through a P-box permutation. The subkeys are generated by the key-schedule using permuted choice and cyclic left-shifts. After sixteen rounds, *R<sub>16</sub>L<sub>16</sub>* is subjected to the inverse permutation *IP<sup>−1</sup>* to yield the ciphertext.

**Advanced Encryption Standard (AES).** Adopted in 2001 (Rijndael cipher of Daemen and Rijmen), AES processes a 128-bit block with key sizes of 128, 192 or 256 bits over 10, 12 or 14 rounds respectively, using a **Substitution–Permutation Network**.

*Implementation:* The block is arranged as a 4×4 matrix of bytes (the *State*). An initial *AddRoundKey* is applied; each subsequent round performs four transformations — **SubBytes** (byte-wise substitution through the S-box), **ShiftRows** (cyclic left shift of rows by 0, 1, 2, 3 bytes), **MixColumns** (matrix multiplication in GF(2<sup>8</sup>) providing diffusion) and **AddRoundKey**. The final round omits MixColumns. Round keys are derived by the key-expansion routine.

**Merits.**
*DES:* simple to implement in hardware, identical circuitry serves encryption and decryption owing to the Feistel structure, extensively studied and historically significant; 3-DES provides backward compatibility with an effective 112-bit key.
*AES:* substantially larger key space makes brute-force infeasible, high throughput in both software and hardware (AES-NI instructions on modern CPUs), flexible key sizes, resistant to all presently known cryptanalytic attacks and accepted as the worldwide encryption standard.

---

## Q.4 Detail cryptography with its major kinds; elaborate its merits and demerits.

**Ans.** **Cryptography** (from Greek *kryptós* — hidden, *gráphein* — to write) is the science and art of transforming intelligible information (plaintext) into an unintelligible form (ciphertext) by means of a key, so that only authorized parties can recover the original. It provides the four fundamental services of **confidentiality, integrity, authentication and non-repudiation**.

Cryptographic techniques are broadly classified under three heads.

**(i) Symmetric-key cryptography.** A single secret key is shared between sender and receiver and is used for both encryption and decryption. Examples: DES, 3-DES, AES, Blowfish, RC4.
*Merits:* very fast, computationally inexpensive, ideal for bulk data encryption, strong security with adequate key length.
*Demerits:* the secret key must be exchanged over a secure channel — the *key-distribution problem*; key-management cost grows as *n(n−1)/2*; no inherent non-repudiation because both parties share the same key.

**(ii) Asymmetric-key (public-key) cryptography.** Each user possesses a pair of mathematically related keys — a public key for encryption/verification and a private key for decryption/signing. Examples: RSA, ElGamal, Diffie–Hellman, ECC.
*Merits:* solves the key-distribution problem since the public key may be openly published; requires only 2*n* keys for *n* users; enables digital signatures, certificates and a Public-Key Infrastructure.
*Demerits:* two to three orders of magnitude slower than symmetric systems; demands larger keys (RSA ≥ 2048 bits); computationally intensive; threatened by prospective quantum algorithms (Shor's).

**(iii) Hash functions.** One-way mappings which compress a message of arbitrary length into a fixed-length digest. Examples: MD5, SHA-1, SHA-2, SHA-3.
*Merits:* computationally fast, essential for integrity checks, digital signatures, password storage and blockchain.
*Demerits:* cannot be used for confidentiality since they are non-invertible; older digests (MD5, SHA-1) are no longer considered collision-resistant.

In practice, **hybrid cryptosystems** (e.g. SSL/TLS, PGP) combine all three — asymmetric cryptography establishes a session key, a symmetric cipher encrypts the payload and a hash function provides integrity.

---

# PART B — THEORY OF COMPUTATION (MSCTCC205)

## Q.1 What is the Pumping Lemma? Detail its role in CFG.

**Ans.** The **Pumping Lemma** is a property which every language of a given class must satisfy. It is used principally as a *negative* tool: if a language fails the lemma, it cannot belong to that class. The condition is necessary but not sufficient.

**Pumping Lemma for Context-Free Languages.** If *L* is context-free, there exists a constant *p* (the pumping length) such that every *s ∈ L* with |*s*| ≥ *p* admits a decomposition *s = uvxyz* satisfying
(i) |*vy*| > 0, (ii) |*vxy*| ≤ *p*, and (iii) *uv<sup>i</sup>xy<sup>i</sup>z ∈ L* for every *i* ≥ 0.

The two pumped regions *v* and *y* reflect the fact that in any sufficiently deep parse tree some non-terminal must repeat on a single root-to-leaf path, allowing the sub-tree between the two occurrences to be iterated or deleted.

**Role in CFG.** (a) It proves that certain languages, such as *L = {a<sup>n</sup>b<sup>n</sup>c<sup>n</sup> | n ≥ 1}*, are **not** context-free: any decomposition *uvxyz* with |*vxy*| ≤ *p* can touch at most two symbol classes, so pumping destroys the equality of the three counts. (b) It delineates the expressive boundary of context-free grammars — nested dependencies are captured (a<sup>n</sup>b<sup>n</sup>) but cross-serial dependencies are not. (c) It places CFLs properly within the Chomsky hierarchy.

---

## Q.2 Describe a Push-Down Automaton with a suitable example.

**Ans.** A **Push-Down Automaton (PDA)** is a finite automaton augmented with an auxiliary last-in–first-out memory called the *stack*. The stack enables the PDA to recognize exactly the class of context-free languages, a task beyond the reach of finite automata.

**Formal definition.** A PDA is a 7-tuple *M = (Q, Σ, Γ, δ, q<sub>0</sub>, Z<sub>0</sub>, F)* where *Q* is the finite set of states, *Σ* the input alphabet, *Γ* the stack alphabet, *δ : Q × (Σ ∪ {ε}) × Γ → P(Q × Γ*)* the transition relation, *q<sub>0</sub>* the start state, *Z<sub>0</sub>* the initial stack symbol and *F* the set of accepting states.

**Example — PDA for *L = {a<sup>n</sup>b<sup>n</sup> | n ≥ 1}*:**
*M = ({q<sub>0</sub>, q<sub>1</sub>, q<sub>2</sub>}, {a, b}, {A, Z<sub>0</sub>}, δ, q<sub>0</sub>, Z<sub>0</sub>, {q<sub>2</sub>})* with
δ(q<sub>0</sub>, a, Z<sub>0</sub>) = {(q<sub>0</sub>, AZ<sub>0</sub>)}, δ(q<sub>0</sub>, a, A) = {(q<sub>0</sub>, AA)},
δ(q<sub>0</sub>, b, A) = {(q<sub>1</sub>, ε)}, δ(q<sub>1</sub>, b, A) = {(q<sub>1</sub>, ε)},
δ(q<sub>1</sub>, ε, Z<sub>0</sub>) = {(q<sub>2</sub>, Z<sub>0</sub>)}.

Tracing *aabb*: (q<sub>0</sub>, aabb, Z<sub>0</sub>) ⊢ (q<sub>0</sub>, abb, AZ<sub>0</sub>) ⊢ (q<sub>0</sub>, bb, AAZ<sub>0</sub>) ⊢ (q<sub>1</sub>, b, AZ<sub>0</sub>) ⊢ (q<sub>1</sub>, ε, Z<sub>0</sub>) ⊢ (q<sub>2</sub>, ε, Z<sub>0</sub>); accepted.

---

## Q.3 Describe the procedure to convert an NFA to a DFA with a suitable example.

**Ans.** An NFA may choose, for a given state–symbol pair, any one of several successor states, and may have ε-moves; a DFA has exactly one successor for each pair and no ε-moves. Although the two are equal in expressive power, a DFA is required for practical implementation. The standard conversion procedure is the **subset construction**.

**Algorithm.** Let *N = (Q, Σ, δ, q<sub>0</sub>, F)*. Construct *D = (Q′, Σ, δ′, q′<sub>0</sub>, F′)* as follows:
1. *q′<sub>0</sub> = ε-closure(q<sub>0</sub>)*.
2. For every unprocessed DFA state *T ∈ Q′* and every *a ∈ Σ*, compute
  *U = ε-closure ( ⋃<sub>q ∈ T</sub> δ(q, a) )*.
  If *U* is new, add it to *Q′*; set *δ′(T, a) = U*.
3. Repeat until no new DFA states are generated.
4. *F′ = { T ∈ Q′ | T ∩ F ≠ ∅ }*.

**Example.** Let *N* have states {q<sub>0</sub>, q<sub>1</sub>, q<sub>2</sub>}, start q<sub>0</sub>, final q<sub>2</sub>, and transitions δ(q<sub>0</sub>, a) = {q<sub>0</sub>, q<sub>1</sub>}, δ(q<sub>0</sub>, b) = {q<sub>0</sub>}, δ(q<sub>1</sub>, b) = {q<sub>2</sub>}. Applying subset construction yields DFA states *A = {q<sub>0</sub>}*, *B = {q<sub>0</sub>, q<sub>1</sub>}*, *C = {q<sub>0</sub>, q<sub>2</sub>}* with transitions δ′(A, a) = B, δ′(A, b) = A, δ′(B, a) = B, δ′(B, b) = C, δ′(C, a) = B, δ′(C, b) = A; start *A*, final *C*. The DFA accepts the same language (strings ending in *ab*).

In the worst case an *n*-state NFA yields a 2<sup>*n*</sup>-state DFA, though the blow-up is usually far smaller in practice.

---

## Q.4 Write short notes on the following.

**(a) Derivation tree and ambiguity.** A **derivation tree** (parse tree) for a context-free grammar *G = (V, T, P, S)* is a rooted ordered tree in which the root is labelled *S*, every internal node bears a non-terminal whose children, read left to right, form the right-hand side of some production, and the leaves form the derived string (its *yield*). A grammar is said to be **ambiguous** if some string possesses two or more distinct derivation trees (equivalently, two distinct leftmost derivations). The grammar *E → E + E | E * E | id* is ambiguous because *id + id * id* admits two parse trees corresponding to different operator precedences. Ambiguity is undesirable in compilers since it yields non-unique semantics; it is removed by re-writing the grammar to encode precedence and associativity.

**(b) Parsing.** Parsing is the process of determining whether a string of tokens can be generated by a grammar, and if so, of constructing its parse tree. Two paradigms exist. *Top-down parsing* begins at the start symbol and derives the input (e.g. recursive-descent, LL(1)); it cannot handle left recursion. *Bottom-up parsing* begins at the input and reduces to the start symbol (e.g. shift-reduce, SLR, CLR, LALR); it is more powerful and underlies YACC/Bison. Parsing forms the second phase of a compiler, operating on tokens supplied by the lexical analyser.

**(c) Kleene's theorem.** Kleene's theorem asserts the equivalence of three formalisms for regular languages: *a language is regular iff it is denoted by some regular expression iff it is accepted by some finite automaton* (deterministic or non-deterministic). The proof proceeds in three parts — DFA ⊆ NFA (trivial), NFA ⊆ DFA (subset construction), regular expression ⇒ NFA (Thompson's construction) and DFA ⇒ regular expression (state-elimination method). The theorem justifies the interchangeable use of regexes and automata: regexes are convenient for humans, automata for machines, and every lexical analyser exploits both ends.

---

# PART C — DATA COMMUNICATION (MSCTCC202)

## Q.1 Data Traffic, Congestion, Control and Quality of Service.

**Ans.** In a packet-switched network, every router serves as a statistical multiplexer whose queues absorb short-term mismatches between arrival rate and service rate. When the aggregate demand at a router persistently exceeds its capacity, queues overflow, packets are dropped and the network is said to be **congested**.

**Data Traffic.** A traffic source is characterised by three descriptors — the *average data rate*, the *peak data rate* and the *maximum burst size*. The ratio of peak to average rate, called *burstiness*, largely determines the severity of queueing. Three idealised profiles are studied in Forouzan: *constant-bit-rate (CBR)* as in uncompressed voice, *variable-bit-rate (VBR)* as in compressed video, and *bursty* as in web browsing.

**Congestion.** The causes are (i) bandwidth limitation on outgoing links, (ii) finite buffer capacity, (iii) sudden bursts that exhaust router memory, (iv) bottleneck links and (v) positive feedback from retransmissions. Its effects are increased delay, increased jitter, packet loss, reduced throughput and, in the worst case, **congestion collapse** in which goodput falls to near zero.

**Congestion Control.** Control mechanisms are classified as *open-loop* (preventive) and *closed-loop* (reactive).

*Open-loop techniques* act before congestion occurs. Traffic shaping is effected by the **leaky bucket**, which releases packets at a constant rate irrespective of the input burstiness, and by the **token bucket**, in which tokens accumulate at a fixed rate and each packet consumes one token, thereby permitting bounded bursts while limiting the long-term mean rate. Further open-loop measures are prudent retransmission policies, selective-repeat window policies, and admission control in virtual-circuit networks.

*Closed-loop techniques* respond to congestion already in progress. **Back-pressure** propagates a slow-down signal hop-by-hop upstream. A **choke packet** is sent from the congested router directly to the source. **Implicit signalling**, used by TCP, detects congestion indirectly through packet loss or elevated round-trip time. **Explicit signalling (ECN)** sets a bit in the IP header which the receiver echoes to the sender.

**TCP Congestion Control.** TCP maintains a congestion window *cwnd* and a threshold *ssthresh*. In **slow-start** *cwnd* doubles every RTT until it reaches *ssthresh*. In **congestion avoidance** *cwnd* is increased by one MSS per RTT (additive increase). On three duplicate ACKs, **fast retransmit** re-sends the missing segment and **fast recovery** halves *ssthresh* and resumes congestion avoidance. On timeout, *ssthresh* is halved, *cwnd* is reset to 1 MSS and slow-start is re-entered. This AIMD (additive-increase, multiplicative-decrease) discipline converges to a fair allocation of bandwidth.

**Quality of Service (QoS).** QoS is the set of measurable properties — **bandwidth, delay, jitter, packet loss and reliability** — that describe a network's ability to meet an application's requirements. Voice over IP, for instance, demands one-way delay ≤ 150 ms and jitter ≤ 30 ms, whereas electronic mail tolerates delays of several seconds.

*Techniques to provide QoS* include —
(i) **Scheduling.** FIFO, priority queuing, weighted fair queuing (WFQ) and deficit round-robin determine the order in which queued packets are forwarded.
(ii) **Traffic shaping** (leaky/token bucket) smooths bursty traffic at the network's edge.
(iii) **Resource reservation.**
(iv) **Admission control** refuses new flows when resources are inadequate.

*Two architectures have been standardised.*
**Integrated Services (IntServ)** establishes per-flow reservations along the path using the RSVP protocol (PATH and RESV messages) and offers strong guarantees, but does not scale because core routers must keep per-flow state.
**Differentiated Services (DiffServ)** marks each packet with a 6-bit DSCP at the network boundary; core routers apply a small fixed set of *per-hop behaviours* — Expedited Forwarding (low delay, low jitter, for VoIP), Assured Forwarding (graded loss priorities), and Best Effort (default). DiffServ sacrifices per-flow guarantees for scalability and is the model widely deployed in today's Internet.

**Conclusion.** Congestion is an inevitable consequence of statistical multiplexing under variable demand. A well-engineered network combines open-loop shaping at the edge, closed-loop control in the transport layer (TCP AIMD) and differentiated queuing inside the core, thereby preserving throughput under load while meeting the diverse QoS requirements of interactive, real-time and bulk-transfer applications.

---
