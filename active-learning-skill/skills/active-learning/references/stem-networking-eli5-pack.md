# STEM, Networking, & Security Visual / ELI5 Pack

## Contents
- When to Use This Pack
- The 3-Rung Progressive Intuition Ladder
- Mandatory WHY vs. WITHOUT Architecture Table
- Active Diagnostic Formats for Abstract Systems

---

## When to Use This Pack
Load this pack whenever the topic involves **computer networking, security/cryptography, distributed consensus, operating systems, or math/statistics derivations**—especially when the learner wants deep intuition rather than dry RFC/acronym memorization.

## The 3-Rung Progressive Intuition Ladder
Never dump protocol acronyms (`mTLS`, `PKCE`, `BGP`, `CIDR`, `CORS`, `Raft`) on Rung 3 first. Climb in strict order, pausing for a 1-question check between rungs:

### Rung 1: Physical-World ELI5 Toy Model (Zero Jargon)
Map every actor and threat to a tangible physical system (locked briefcases, hotel wrist-bands, apartment mailboxes, nightclubs with bouncers, train switches):
- State **who** holds what secret, **who** can eavesdrop in the hallway, and **what goes wrong** if one step is skipped.
- Keep basic concepts normal; reserve full ELI5 storytelling for tricky handshakes, trust boundaries, or multi-hop routing.

### Rung 2: Visual Packet / State Trace
Draw a compact ASCII sequence or interactive `.html` step-through showing exact state transitions:
```text
Client                          Attacker in Cafe                  Auth Server
  |-- 1. Hash(secret) challenge ------> (sees hash only) ------------->|
  |<------------------------- 2. Auth Code ----------------------------| (intercepted!)
  |-- 3. Code + raw secret -----------> (cannot forge raw secret!) --->| Issues Token
```

### Rung 3: Real-World Production Failure & Exact Terminology
Now attach official names (`code_verifier`, `code_challenge`, `SNI`, `SYN backlog`) directly onto the physical parts from Rung 1, and ask the learner to diagnose a real misconfiguration or attack.

## Mandatory WHY vs. WITHOUT Architecture Table
Every networking, security, or math mechanism must include a compact contrast table so the pain point anchors the concept:

| Mechanism | WITHOUT It (What Breaks / Attack Vector) | WHY It Exists (Exact Guarantee Added) |
| :--- | :--- | :--- |
| *Example: OAuth2 PKCE* | *Malicious mobile/desktop app intercepts the redirected authorization code and exchanges it for a token.* | *Binds the auth code to a one-time cryptographic secret created by the original caller.* |

## Active Diagnostic Formats for Abstract Systems
Prefer these high-retention question types over *"Define X"*:
1. ** Sabotage Test:** *"I delete Step 3 from this handshake. Play the attacker: how do you break in?"*
2. **Packet Detective:** *"Connection hangs for 30s instead of returning `403 Forbidden`. Which layer dropped the packet—DNS, firewall `DROP`, TLS handshake, or app auth—and what single command proves it?"*
3. **Boundary Check:** *"Where does our physical analogy lie—what can digital packets do that physical letters cannot?"*
