# P308: Gold Rush: Mobile Transaction Middleware with Java-Object Replication

- Authors: Maria A. Butrico, Henry Chang, Anthony Cocchi, Norman H. Cohen, Dennis G. Shea, Stephen E. Smith
- Publication: Third USENIX Conference on Object-Oriented Technologies and Systems (COOTS), June 1997, pp. 91–102
- DOI: not located in checked proceedings and IBM publication metadata; do not infer absence.
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-27
- Independently reproduced: no
- [Evidence](../evidence/2026-12-27-p308-gold-rush-local-remote-commit.md)

Official proceedings PDF and HTML consulted; PDF pages indexed 2, 7, 8 and 10 visually inspected. The prototype records offline transactions and object versions persistently, then attempts server-side commit with optimistic conflict checks after reconnection. RQ2/RQ3 counterevidence: local persistence plus deferred authoritative commit and versioned object transfer are established prior art. No quantitative performance/fault-injection experiment identified in the inspected report. Security, automated conflict resolution and missing-data fetch are future work; client prototype assumes one application and one thread. Not a demonstration of arbitrary AI execution portability, whole-host loss or external-effect exactly-once behavior.

## Sources
- https://www.usenix.org/conference/coots-97/gold-rush-mobile-transaction-middleware-java-object-replication
- https://www.usenix.org/legacy/publications/library/proceedings/coots97/full_papers/butrico/butrico.pdf
- https://www.usenix.org/legacy/publications/library/proceedings/coots97/full_papers/butrico/butrico_html/index.html
- https://research.ibm.com/publications/gold-rush-mobile-transaction-middleware-with-java-object-replication
