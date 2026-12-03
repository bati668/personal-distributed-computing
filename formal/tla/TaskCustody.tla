--------------------------- MODULE TaskCustody ---------------------------
EXTENDS Naturals, FiniteSets

CONSTANTS Tasks, Capacity
ASSUME /\ IsFiniteSet(Tasks)
       /\ Tasks # {}
       /\ Capacity \in 0..Cardinality(Tasks)

VARIABLES online, local, acknowledged, commits
vars == <<online, local, acknowledged, commits>>

Init == /\ online = FALSE
        /\ local = {}
        /\ acknowledged = {}
        /\ commits = [t \in Tasks |-> 0]

ToggleWAN == /\ online' = ~online
             /\ UNCHANGED <<local, acknowledged, commits>>

CompleteLocal(t) ==
    /\ t \notin acknowledged
    /\ commits[t] = 0
    /\ Cardinality(local) < Capacity
    /\ local' = local \cup {t}
    /\ acknowledged' = acknowledged \cup {t}
    /\ UNCHANGED <<online, commits>>

CompleteRemote(t) ==
    /\ online
    /\ commits[t] = 0
    /\ commits' = [commits EXCEPT ![t] = 1]
    /\ acknowledged' = acknowledged \cup {t}
    /\ UNCHANGED <<online, local>>

\* The client may retry Submit before receiving confirmation.  Acceptance
\* is a durable idempotent map update keyed by task ID, not an external effect.
Submit(t) == /\ online
             /\ t \in local
             /\ commits' = [commits EXCEPT ![t] = 1]
             /\ UNCHANGED <<online, local, acknowledged>>

Confirm(t) == /\ online
              /\ t \in local
              /\ commits[t] = 1
              /\ local' = local \ {t}
              /\ UNCHANGED <<online, acknowledged, commits>>

Next == ToggleWAN \/ (\E t \in Tasks : CompleteLocal(t)
                                        \/ CompleteRemote(t)
                                        \/ Submit(t)
                                        \/ Confirm(t))

Spec == Init /\ [][Next]_vars

TypeOK == /\ online \in BOOLEAN
          /\ local \subseteq Tasks
          /\ acknowledged \subseteq Tasks
          /\ commits \in [Tasks -> 0..2]

AcknowledgedRecoverable ==
    acknowledged \subseteq (local \cup {t \in Tasks : commits[t] > 0})
SingleAuthoritativeCommit == \A t \in Tasks : commits[t] <= 1
CapacityRespected == Cardinality(local) <= Capacity

=============================================================================
