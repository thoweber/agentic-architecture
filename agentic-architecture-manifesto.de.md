# **Das Agentic-Architecture-Manifest**

**Agentic Architecture** erweitert *Continuous Architecture* in die KI-gestützte Softwareentwicklung und steuert **Agentic Delivery** (Menschen und Coding-Agenten, die Systeme gemeinsam entwerfen, verifizieren und weiterentwickeln) sowie grenzdisziplinierte **agentische Systeme** in Produktion. Sein beständiger Zweck bleibt die frühzeitige, kontinuierliche Lieferung von Geschäftswert über zentrale Qualitätsattribute hinweg – **Evolvierbarkeit**, Sicherheit, Skalierbarkeit, Performance, Resilienz und Kosteneffizienz –, indem föderierte Verantwortung mit täglicher Teamautonomie kombiniert wird, um Elfenbeinturm-Gatekeeping und ungesteuertes „Vibe Coding“ zu vermeiden und Ingenieurinnen wie Ingenieure für Domänenmodellierung, Problemdefinition und wirkungsvolle Trade-offs statt Routinearbeit freizuspielen.

### **Unsere acht Pfeiler**

* **Architektur gemeinsam mit dem Code weiterentwickeln:** Aktualisiere Repository-Architektursichten und ADRs gemeinsam mit dem Code, sodass der Kontext zur **realisierten Architektur** in Produktion passt.
* **Teams und Agenten mit passgenauer Planung unterstützen:** Stimme Grenzen, Contracts und Qualitätsrahmenbedingungen vor nicht-trivialen Änderungen just in time ab – ohne Wasserfall-Zeremonie und Nacharbeit.
* **Eine anpassbare agentische Baseline bereitstellen:** Stelle ein schlankes Repository-Starterpaket (Agenten-Instruktionen, Konventionen, Vorlagen, Guardrail-Voreinstellungen) als Service bereit, das Domänenteams anpassen, verantworten und weiterentwickeln.
* **Grenzen mit automatisierten Guardrails durchsetzen:** Starte deterministische Guardrails klein – Abhängigkeitsregeln, Contracts, **Fitness Functions** –, blockiere Verstöße zur Selbstkorrektur durch Agenten und überführe stabile Leitlinien in automatisierte Guardrails.
* **KI-Sparring bei irreversiblen Entscheidungen einsetzen:** Entscheide Two-Way-Doors zügig; prüfe **One-Way-Doors** mit KI unter Stress und halte von Menschen verantwortete ADRs fest.
* **Dokumentation und Schulden mithilfe von KI aktuell halten:** Delegiere Aktualisierungen von Sichten, ADRs und dem **Technical-Debt-Register** an KI – per Code-Review geprüft – und beuge zugleich **Verständnisschulden (Comprehension Debt)** vor.
* **Autonomie in internen Agenten-Reviews und Feedbackschleifen verankern:** Führe deterministische Checks und Agenten-Reviews vor dem Benachrichtigen von Menschen aus, skaliere menschliche Review-Tiefe mit dem Risiko zur Verankerung von Agentenautonomie und schließe Schleifen über Produktionstelemetrie.
* **Sauber abgegrenzte Domänen für Teams und Agenten gestalten:** Richte Module, Domänen-Contracts und Teams an kleinen **Bounded Contexts** aus, um Agentenkontext und Schadensradius zu begrenzen.

### **Wie wir arbeiten**

* **Föderierte Verantwortung** skaliert die Architektin oder den Architekten – eine zugewiesene Rolle, nicht immer ein Titel – als **Servant Leader** (**Architect-as-a-Service**), verantwortlich für **konzeptionelle Integrität**, Baselines, Contracts, Coaching und Trade-offs ohne Genehmigungsschlangen.
* **Probabilistische Leitlinien** (Sichten, ADRs, Glossare, Pläne) lenken, *wie* Teams arbeiten; **deterministische Guardrails** (Architekturtests, Contract-Checks, Gates) werden *ausgeführt und blockieren*, *was* ausgeliefert wird; Contracts mit Doppelrolle überbrücken beides und überführen Leitlinien in Prüfungen.
* Guardrails und Reviewer-Agenten beheben Drift zuerst und schonen menschliche Aufmerksamkeit; Review und **verdiente Autonomie** skalieren mit Reversibilität, **Schadensradius** und **Verifikationsreife** statt starrer Zeremonien.
* Maschinen übernehmen Boilerplate, Dokumentationspflege und Strukturprüfungen; kleine Bounded Contexts, WIP-Disziplin und Sparring sichern menschliches Verständnis und Verantwortung.

### **Der kontinuierliche Regelkreis**

> 1. **Just in Time ausrichten:** Forme Grenzen, Contracts und Qualitätsszenarien mit hierarchischem lebendigem Kontext und passgenauer Planung – mit KI-Sparring und von Menschen verantworteten ADRs bei One-Way-Doors vor bindenden Festlegungen.
> 2. **Generieren, durchsetzen & selbst korrigieren:** Entwickle Code, Contracts und lebendigen Kontext gemeinsam weiter, während deterministische Guardrails und interne Agenten-Review-Schleifen Drift in Sekunden abfangen – und bewährte Konventionen fortlaufend in automatisierte Checks übergehen.
> 3. **Wirkungsvolle Trade-offs prüfen & aus Produktion lernen:** Fokussiere menschliche Urteilskraft dort, wo Reversibilität gering oder der Schadensradius groß ist, halte Architektur- und Verständnisschulden transparent sichtbar und speise Laufzeittelemetrie in den nächsten Durchlauf ein.
