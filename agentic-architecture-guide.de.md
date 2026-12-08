# AGENTIC ARCHITECTURE

_Thomas Weber_

---

## **Auf einen Blick**

**Agentic Architecture** erweitert *Continuous Architecture* für das Zeitalter der KI-gestützten Softwareentwicklung. Das Rahmenwerk unterscheidet zwei komplementäre Wirkungsbereiche: *Agentic Delivery* – wie menschliche Teams und autonome Coding-Agenten gemeinsam Software entwerfen, verifizieren und weiterentwickeln – sowie *Agentische Systeme*, bei denen autonome Laufzeitagenten direkt im Produkt selbst agieren.

Das Modell strukturiert Architekturarbeit über drei Ebenen: *sechs Prinzipien* (*Warum* Entscheidungen getroffen werden), *acht konzeptionelle Pfeiler* (*Welche* Praktiken Teams umsetzen) und *vier Fokusbereiche* (*Wo* diese Praktiken greifen: Domänendaten und Semantik, übergreifende Qualitätsattribute, Einführung neuer Technologien sowie Laufzeitsysteme mit Agenten). Statt als zentrale Freigabeinstanz zu agieren, wirkt die Architektin oder der Architekt als explizit zugewiesene, föderierte Rolle – sie wahrt systemweite *konzeptionelle Integrität* als *Servant Leader* und *Architect-as-a-Service* und befähigt Lieferteams durch eine *anpassbare agentische Baseline*.

Die tägliche Umsetzung balanciert *probabilistische Leitlinien* (lebendige Architektursichten, Architekturentscheidungen, Glossare und Pläne, die gelesen und interpretiert werden) mit *deterministischen Guardrails* (automatisierte Architekturtests, Contract-Checks und *Fitness Functions* in der Build-Pipeline, die ausgeführt werden und Verstöße blockieren). Bevor überhaupt ein Mensch benachrichtigt wird, beheben deterministische Prüfungen und interne Agenten-Review-Schleifen Routinefehler und strukturellen Drift – sodass menschliche Review-Tiefe und *verdiente Autonomie* mit Entscheidungsreversibilität, Schadensradius (Blast Radius) und Verifikationsreife skalieren. Automatisierte Dokumentationspflege und Grenzverifikation halten den Fokus der Ingenieurinnen und Ingenieure auf dem Systemdesign und formen kontinuierlich eine stimmige *realisierte Architektur* in Produktion.

---

# **Kapitel 1: Kohärenz bewahren, wenn Code billig wird**

### **1.1 Der verschobene Engpass: Vom Syntax-Schreiben zur Systemkohärenz**

Aufbauend auf Continuous Architecture, agiler Auslieferung und DevOps verdichten autonome Coding-Agenten Wochen auf Minuten und verschieben den Engpass vom Schreiben von Syntax hin zu Systemkohärenz und menschlichem Verständnis.

Stakeholder erwarten weiterhin kontinuierlichen Geschäftswert auf ständig vernetzten Systemen, und vernachlässigte Qualitätsattribute bringen Software nach wie vor zu Fall. Schneller, umfangreicher, probabilistischer Code vervielfacht strukturellen Drift schneller, als stillschweigende Gewohnheiten oder manuelle Inspektion ihn eindämmen können.

Fundierte Architektur dient Menschen, nicht Maschinen: Klare Grenzen und präziser Kontext fangen Routineverifikation ab und ersparen Ingenieurinnen und Ingenieuren übergroße Diffs, spröde Abstraktionen und ständiges Kontextwechseln, damit sie sich auf Problemdefinition, Domänenmodellierung und Trade-offs konzentrieren.

### **1.2 Zwei Wirkungsbereiche, Kernfähigkeiten und realisierte Architektur**

Architektur liefert weiterhin frühzeitigen, kontinuierlichen Geschäftswert bei Erfüllung zentraler Qualitätsattribute: **Evolvierbarkeit (Modifizierbarkeit)**, Sicherheit, Skalierbarkeit, Performance und Resilienz.

Zwei oft vermischte Bedeutungen von „agentisch“ müssen getrennt werden: **Agentic Delivery** (Fokus der Kapitel 1–8), bei dem autonome Coding-, Test- und Review-Agenten Software über den Lebenszyklus hinweg planen, generieren, verifizieren und pflegen; und **Agentische Systeme** (Kapitel 9 bündelt die Muster), produktive Produkte mit eingebetteten Foundation Models und autonomen Laufzeitagenten, die Schlussfolgerungs- und Tool-Aufruf-Schleifen auf Live-Zuständen ausführen.

Beide teilen Architektur als zentrale Ingenieursdisziplin und Kompetenz mit sechs grundlegenden Fähigkeiten: **Design** formt technische Strukturen sowie soziotechnische Mensch-Agent-Arbeitsabläufe; **technische Führung** gibt Richtung vor und stärkt ingenieurwissenschaftliches Urteilsvermögen über Einflussbereiche hinweg; **Stakeholder-Fokus** übersetzt mehrdeutige Geschäftsziele in Rahmenbedingungen, legt Risiken früh offen und stimmt Stakeholder ab; **systemweites Denken** argumentiert über Grenzen und Flüsse hinweg statt über isolierte Module; **Lebenszyklus-Begleitung** umfasst Exploration, Build, Test, Deployment, Betrieb und Ablösung; und das **Abwägen von Trade-offs** vermittelt zwischen Kosten, Geschwindigkeit und Qualitätsattributen unter konkurrierenden Kräften ohne eine einzige richtige Antwort.

Das agentische Zeitalter entwickelt dieses Medium über sechs balancierte, verknüpfte traditionelle Elemente hinaus: Laufende Codeänderungen durch Agenten entwerten statische Vorab-Artefakte rasch und erfordern lebendige, versionierte Äquivalente, die kontinuierlich die **realisierte Architektur** in Produktion prägen:

| Traditionelles Architekturelement | Umsetzung in Agentic Architecture |
|---|---|
| **Systemkontext** | Prägnante Systemkontext-Sicht innerhalb der lebendigen textuellen Architekturbeschreibung |
| **Architekturrelevante funktionale Anforderungen** | Just-in-Time-Pläne kombiniert mit Architectural Decision Records (ADRs) für irreversible Weichenstellungen |
| **Treibende Qualitätsattribute** | Messbare Qualitätsattribut-Szenarien, kodiert in automatisierten Fitness Functions |
| **Designentscheidungen** | Kompakte ADRs direkt beim Code – von KI entworfen, von Menschen verantwortet |
| **Blueprints** | Lebendige textuelle Architekturbeschreibungen und Struktursichten, im Gleichschritt mit dem Code aktualisiert |
| **Ausführbarer Code** | Die realisierte Architektur in Produktion, kontinuierlich abgesichert durch deterministische Guardrails |

### **1.3 Fehlermuster bei agentischer Geschwindigkeit: Drift, Review-Müdigkeit und Reibung**

Agentic Coding verstärkt Fehlermuster, ohne sie neu zu erfinden, und fügt strukturelle Risiken hinzu: Agenten wählen rasch Abhängigkeiten, koppeln Module und verändern Datenflüsse; unbegrenzte, flüchtige Prompt-Sitzungen treffen implizite, folgenreiche Architekturentscheidungen, die unbegutachtet, undokumentiert und für die restliche Organisation unsichtbar bleiben.

Agenten glänzen bei lokaler Optimierung; unter unscharfen Domänengrenzen erfüllen sie lokale Prompts durch Logikduplizierung, Umgehung sauberer Schnittstellen oder überkomplexe Abstraktionen und erodieren rasch die systemweite **konzeptionelle Integrität**. Veraltete Architekturdokumente beeinträchtigen menschliches Onboarding und Agenten-Schlussfolgerungen durch widersprüchliche Kontextannahmen.

Zeilenweise Inspektion und Review-Boards halten mit parallel generierten Änderungen nicht Schritt; jedes rohe Diff manuell zu prüfen bremst die Softwareauslieferung, während ermüdetes Durchwinken großer Diffs subtile Fehler und Sicherheitslücken in die Produktion schleust.

Organisatorische Reibung entsteht überall dort, wo Governance fernab der Auslieferung operiert: geschäftsentkoppelte Technologiefixierung und signalarme Freigabezeremonien erzeugen Verzögerung, ohne die Review-Qualität zu heben oder echtes Risiko zu senken – und treiben Teams und Agenten dazu, Architektur zu umgehen.

### **1.4 Das Rahmenwerk: Lebendiger Kontext, Baselines und drei Ebenen**

Agentic Architecture ist ein konzeptionelles Rahmenwerk, entkoppelt von Foundation Models, Agent-Harnesses oder Verifikationsbibliotheken. Als Brücke zwischen „Vibe Coding“ und starrem Wasserfall (so wie Continuous Architecture emergentes Design und Mehrjahres-Blueprints verband) passt es zu Scrum, Kanban, SAFe oder methodenfreiem Arbeiten – vorausgesetzt, Versionskontrolle, CI-Verifikation und häufige kleine Releases stehen zuerst.

**Lebendiger Kontext** liegt in der Versionskontrolle: prägnante Architekturbeschreibungen, Domänenglossare, Contracts, aktive ADRs und ein **Technical-Debt-Register**, per KI innerhalb von Code-Änderungssätzen als geteilte Wahrheit für Menschen und Agenten synchronisiert.

Architektinnen und Architekten stellen eine **anpassbare agentische Baseline** als Service bereit: ein Repository-Starterpaket (Agenten-Instruktionen, Konventionen, Vorlagen, Scaffolding, Guardrail-Konfigurationen, Qualitätsvorgaben)[^baseline-note], das Teams in **Bounded Contexts** verantworten, zuschneiden und durch Rückmeldungen weiterentwickeln.

[^baseline-note]: Anders als der *Architectural Runway* in SAFe oder *Golden Paths* im Platform Engineering lebt sie direkt in jedem Repository als teamangepasster Agentenkontext und ausführbare Guardrail-Voreinstellungen.

Drei Ebenen verbinden Absicht mit Ausführung: **Prinzipien** (*Warum*), **Pfeiler** (*Was*) und **Fokusbereiche** (*Wo*).

#### **Sechs Prinzipien (Warum)**

Adaptiert von Continuous Architecture:

1. **P1 – Lebendige Architektur:** Kontext entwickelt sich kontinuierlich mit dem Code weiter, bleibt präzise und hält strukturelle Schulden sichtbar.
2. **P2 – Qualitätsattribute zuerst:** Da Agenten Syntax beschleunigen, konzentriert sich das Urteil auf Qualitätsattribute und explizite Grenzen.
3. **P3 – Just-in-Time-Entscheidungen:** Entscheide umkehrbare Optionen schnell; triff irreversible Entscheidungen genau rechtzeitig mit KI-Sparring.
4. **P4 – Power of Small:** Kleine Bounded Contexts, Aufgaben und Änderungen begrenzen den Schadensradius, fokussieren den Kontext und wahren Verständlichkeit.
5. **P5 – Vollständiger agentischer Lebenszyklus:** Verantwortung umfasst Planung, Generierung, Verifikation, Deployment, Betrieb und Feedback aus Produktionstelemetrie.
6. **P6 – Teams spiegeln Domänen:** Teams und Agenten-Workflows spiegeln Domänengrenzen wider und vermeiden Koordinationsengpässe.

#### **Die acht konzeptionellen Pfeiler (Was)**

Acht werkzeugneutrale Praktiken steuern das tägliche Engineering:

> 1. **Architektur gemeinsam mit dem Code weiterentwickeln:** Repository-Architekturbeschreibungen und ADRs innerhalb von Codeänderungen aktualisieren.
> 2. **Teams und Agenten mit passgenauer Planung unterstützen:** Grenzen, Contracts und Qualitätsrahmenbedingungen just in time ohne schwere Zeremonie abstimmen.
> 3. **Eine anpassbare agentische Baseline bereitstellen:** Eine teamverantwortete Baseline je Bounded Context für Konventionen und Guardrails pflegen.
> 4. **Grenzen mit automatisierten Guardrails durchsetzen:** Abhängigkeitsregeln, Contracts und **Fitness Functions** pro Änderung ausführen, damit Agenten sich selbst korrigieren; klein starten und stabile Leitlinien überführen.
> 5. **KI-Sparring bei irreversiblen Entscheidungen einsetzen:** Vor One-Way-Doors Annahmen, Kopplung und Trade-offs mit KI hinterfragen; von Menschen verantwortete ADRs festhalten.
> 6. **Dokumentation und Schulden mithilfe von KI aktuell halten:** Routineaktualisierungen von Architektur, ADRs und Schulden über Code-Reviews an KI delegieren.
> 7. **Autonomie in internen Agenten-Reviews und Feedbackschleifen verankern:** Deterministische Prüfungen und Agent-zu-Agent-Reviews vor Menschen ausführen und Schleifen mit Telemetrie schließen.
> 8. **Sauber abgegrenzte Domänen für Teams und Agenten gestalten:** Software und Eigentümerschaft nach Bounded Contexts und Contracts partitionieren, um menschlichen und parallelen Agentenkontext zu begrenzen.

#### **Zuordnung von Prinzipien zu Pfeilern und Aktivitäten**

| Prinzip (*Warum*) | Unterstützende Pfeiler (*Was*) | Zentrale Aktivität in Kapitel 2 |
|---|---|---|
| **P1 – Lebendige Architektur** | ① Architektur gemeinsam mit dem Code weiterentwickeln<br>⑥ Dokumentation und Schulden mithilfe von KI aktuell halten | §2.1 Lebendige Artefakte<br>§2.5 Technische & Verständnisschulden |
| **P2 – Qualitätsattribute zuerst** | ③ Eine anpassbare agentische Baseline bereitstellen<br>④ Grenzen mit automatisierten Guardrails durchsetzen | §2.3 Qualitätsattribute & Baselines |
| **P3 – Just-in-Time-Entscheidungen** | ② Teams und Agenten mit passgenauer Planung unterstützen<br>⑤ KI-Sparring bei irreversiblen Entscheidungen einsetzen | §2.2 Entscheidungen mit KI steuern |
| **P4 – Power of Small** | ⑧ Sauber abgegrenzte Domänen für Teams und Agenten gestalten | §2.4 Soziotechnische Grenzen & Brownfield-Einzäunung |
| **P5 – Vollständiger agentischer Lebenszyklus** | ④ Grenzen mit automatisierten Guardrails durchsetzen<br>⑦ Autonomie in internen Agenten-Reviews und Feedbackschleifen verankern | §2.6 Feedbackschleifen, interne Reviews & Guardrails |
| **P6 – Teams spiegeln Domänen** | ⑧ Sauber abgegrenzte Domänen für Teams und Agenten gestalten | §2.4 Soziotechnische Grenzen & Brownfield-Einzäunung |

#### **Vier Fokusbereiche (Wo)**

* **Domänenverantwortete Daten und geteilte Semantik** (Kap. 3)
* **Übergreifende Qualitätsattribute** – Evolvierbarkeit, Sicherheit, Skalierbarkeit, Performance, Resilienz (Kap. 4–7; Evolvierbarkeit an den Nahtstellen)
* **Architekturgeführte Technologieeinführung** (Kap. 8)
* **Agentische Systeme entwerfen** – Steuerung autonomer Laufzeitagenten (Kap. 9)

### **1.5 Föderierte Verantwortung, Guardrails und verdiente Autonomie**

Systemweite Gesamtverantwortung von der Domänenausführung zu trennen vermeidet zentrale Engpässe ebenso wie unkoordinierte Fragmentierung. „Die Architektin“ bzw. „der Architekt“ – eine Rolle, kein Jobtitel – bezeichnet eine erfahrene Ingenieurin oder einen erfahrenen Ingenieur neben der Auslieferung (einzelne Teams) oder dedizierte Architektinnen und Architekten, ein kleines Architekturteam bzw. eine Community of Practice (größere Organisationen). Organisationen weisen die Verantwortung für konzeptionelle Integrität explizit zu – sie wird niemals stillschweigend vorausgesetzt; alle anderen praktizieren Architektur innerhalb ihrer Domänengrenzen. Mit wachsender Organisation föderiert sich die Rolle: Domänen- oder Teamarchitektinnen verantworten Bounded Contexts; eine schlanke übergreifende Rolle hütet gemeinsame agentische Baselines, domänenübergreifende Contracts und systemweite Qualitätsattribute. Auf jeder Skala verantworten Architektinnen und Architekten den Architekturprozess, definieren prägnante übergreifende Leitlinien und agieren als **Servant Leader** bzw. **Architect-as-a-Service** – nicht als verpflichtende Genehmigungsschlange.

Drei Betriebsdynamiken steuern die tägliche Zusammenarbeit zwischen Menschen und autonomen Agenten:

* Menschen und Agenten lesen und interpretieren **probabilistische Leitlinien** (lebendige Architektur, ADRs, Agenten-Instruktionen/Konventionen, Just-in-Time-Pläne, **Ubiquitous Language**-Glossare), die die Arbeit lenken – aber ignoriert oder missverstanden werden können. **Deterministische Guardrails** (Fitness Functions, Architektur-/Abhängigkeits-/Contract-Tests, Schemavalidierung, Sicherheits-/Lizenz-Scans, Quality Gates) werden ausgeführt, blockieren und entscheiden konsistent, was ausgeliefert wird. Viele **Artefakte mit Doppelrolle** – Schnittstellen-Contracts, versionierte Schemata, typisierte Domänenmodelle (z. B. OpenAPI-Contracts, die Code anleiten und Contract-Tests speisen) – leisten beides; reife Teams überführen stabile Leitlinien fortlaufend in Guardrails, sobald sie prüfbar und wirkungsvoll sind.
* Menschliche Aufmerksamkeit ist die knappste Ressource im Agentic Delivery. Guardrails und interne Agenten-Review-Schleifen (§2.6) verfeinern Änderungen bis auf Fragen menschlicher Urteilskraft und fassen Absicht, betroffene Entscheidungen, Risiko und offene Punkte prägnant zusammen. Die Review-Tiefe hängt von Reversibilität (`P3 – Just-in-Time-Entscheidungen`), **Schadensradius** und **Verifikationsreife** ab: Risikoarme Änderungen in gut getesteten Domänen können bei grünen Prüfungen direkt gemerged werden; **One-Way-Doors** (Zugriffsrichtlinien, öffentliche Contracts, Migrationen, irreversible Aktionen) erfordern ein bewusstes, gegebenenfalls mehrköpfiges Review. Das Überführen von Leitlinien in deterministische Guardrails erhöht direkt die Verifikationsreife, erweitert **verdiente Autonomie** – durch Nachweise erworben, niemals Vorgabe, bei Reifeverschiebung oder Vorfällen neu bewertet – und baut signalarme Zeremonien ab.

>
>   | Review-Faktor | Niedrig → Leichtes oder kein menschliches Review | Hoch → Tiefes menschliches Review |
>   |---|---|---|
>   | Reversibilität (`P3 – Just-in-Time-Entscheidungen`) | **Two-Way-Door** (leicht rückbaubar oder refaktorierbar) | One-Way-Door (kostspielige oder irreversible Festlegung) |
>   | Schadensradius (Blast Radius) | Auf einen einzigen Bounded Context begrenzt | Domänenübergreifend, externer Contract oder sicherheitskritisch |
>   | Verifikationsreife | Starke Fitness Functions, Contract-Checks und Tests | Dünne, gewachsene oder unzuverlässige automatisierte Abdeckung |

* Architektinnen und Architekten gestalten Grenzen, ohne die Implementierung im Detail vorzuschreiben; scharfe Bounded Contexts, explizite Contracts und messbare Schwellenwerte geben Teams und Agenten intern weiten Spielraum und verhindern ungewollte Kopplung.

---

# **Kapitel 2: Tägliche Praxis: Lebendiger Kontext, Entscheidungen und Feedbackschleifen**

### **2.1 Architect-as-a-Service und hierarchischer lebendiger Kontext**

Um Kontextverfall und Elfenbeinturm-Reibung (§1.3) vorzubeugen, befähigen Architektinnen und Architekten Teams und synchronisieren Kontext mit der realisierten Architektur (`P1 – Lebendige Architektur`). Architect-as-a-Service (§1.5) entwickelt die anpassbare agentische Baseline aus Feedback weiter, hütet domänenübergreifende Contracts und Invarianten, moderiert One-Way-Door-Trade-offs und coacht Ingenieurinnen und Ingenieure.

Lebendiger Kontext ersetzt Vorab-Blueprints durch werkzeugneutrale Repository-Artefakte (Anhang B): Systemkontext- und Struktursichten, ADR-Protokoll, Domänenglossar und Baseline-Agenteninstruktionen. Zwei Disziplinen skalieren sie:

* **Progressive Disclosure (hierarchischer Kontext):** Alles auf einmal zu laden verschlechtert Schlussfolgerungen, erhöht Latenz und verschwendet Tokens trotz großer Kontextfenster. Die Wurzel verzeichnet Bounded Contexts, Invarianten und Verweise; Domänen halten Ubiquitous Language, verantwortete Contracts und lokale Regeln; Indizes laden ADRs und Schulden bei Bedarf nach.
* **KI-gepflegte Dokumentation wie Code prüfen:** Sichten- und ADR-Aktualisierungen zusammen mit Codeänderungen an KI delegieren. Da Fehler zu Context Poisoning (§4.2) führen, durchlaufen Dokumentations-Diffs dieselben automatisierten Checks und den Review-Funnel (§2.6) wie Code.

### **2.2 Two-Way-Doors, KI-Sparring und von Menschen verantwortete ADRs**

Steuere „Vibe Architecting“ (§1.3) entgegen, indem explizite Qualitätsattribut-Trade-offs zur primären Einheit unter `P3 – Just-in-Time-Entscheidungen` werden:

* **Two-Way-Doors vs. One-Way-Doors:** Da Agenten lokalen Code billig machen, werden umkehrbare Entscheidungen (interne Klassen, Hilfsfunktionen, Refactorings im Bounded Context) schnell getroffen. Irreversible Weichenstellungen (Domänen-Datenmodelle, öffentliche API-/Event-Contracts, Persistenz, Sicherheits-/Vertrauensgrenzen) lösen Just-in-Time-Planung, **KI-Sparring** und ein ADR aus.
* **KI-Entscheidungssparring und Verantwortung:** Nutze KI als Sparringspartner, um Optionen auszuloten, Kopplung aufzudecken, Annahmen zu hinterfragen und Qualitätsattribute unter Stress zu prüfen. ADRs halten Kontext, Rahmenbedingungen, Optionen, Trade-offs, Qualitätsauswirkungen, menschliche Verantwortung und Zeitstempel fest. KI entwirft und verknüpft ADRs aus Plänen oder Diffs; menschliche Freigabe sichert die Verantwortlichkeit.
* **Kontinuierlicher Fluss:** Steuere Entscheidungen im Fluss der Auslieferung statt in Sammelrunden vor Review-Boards; KI meldet Änderungen, die aktiven ADRs widersprechen.

### **2.3 Messbare Qualitätsszenarien, FinOps und anpassbare Baselines**

Teams begegnen vagen Anforderungen, die Abkürzungen von Agenten begünstigen (§1.3), mit konkreten Rahmenbedingungen (`P2 – Qualitätsattribute zuerst`). Über Sicherheit, Skalierbarkeit, Performance und Resilienz (Kapitel 4–7) hinaus hebt Agentic Architecture **Kosten- / Ressourceneffizienz (FinOps)** sowie Evolvierbarkeit hervor – und verbindet Fitness Functions, Contract-Evolution in Kapitel 3 und austauschbare Adapter in Kapitel 8.

* **Messbare Szenarien:** Definiere testbare **Qualitätsattribut-Szenarien** – **Stimulus** (Ereignis), **Reaktion** (Verhalten), **Messgröße** (quantifizierbare Schwelle, inklusive FinOps-CI-/Token- oder Stückkosten-Obergrenzen) – und priorisiere Szenarien über Utility Trees.
* **Trade-off-bewusste Taktiken:** Erfülle Szenarien mit **Architekturtaktiken** (Mechanismen zur Steuerung der Reaktion) unter Abwägung übergreifender Zielkonflikte wie Verschlüsselung oder synchroner Validierung gegen Latenz und Kosten.
* **Verankerung in der Baseline:** Kodiere Szenarien und Taktiken in die anpassbare agentische Baseline (§1.4), damit Agenten Timeouts, Sicherheitsvorgaben und Ressourcenbudgets automatisch anwenden, während Bounded Contexts Domänen-Contracts verantworten (§2.4).

### **2.4 Bounded Contexts, Contract-First-Branching und Brownfield-Einzäunung**

Richte Softwaregrenzen, Teams und Agenten-Wirkungsbereiche aneinander aus (`P4 – Power of Small`, `P6 – Teams spiegeln Domänen`), um Kopplung und Kontextüberlastung (§1.3) zu begegnen. Kleine Bounded Contexts – mit Eigentum an Code, Daten, Contracts und lokalem Kontext – dienen zugleich als Team- und Agentengrenzen, begrenzen den Schadensradius von Fehlern, schärfen Agenten-Schlussfolgerungen und passen in menschliches Arbeitsgedächtnis.

Kombiniere `P4 – Power of Small` mit Merge Queues (§5.4):

* **Contract-First-Branching:** Committe Änderungen an gemeinsamen Schnittstellen oder Schemata, bevor parallele Produzenten- und Konsumenten-Agenten gestartet werden, um unvereinbare Annahmen zu verhindern.
* **WIP-Disziplin:** Geschwindigkeit verlagert Engpässe in Integration und Verständnis; kleine Aufgaben, kleine Diffs und begrenztes Work-in-Progress halten Ergebnisse verifizierbar.

#### **Brownfield-Einführung: „Erst einzäunen, dann freigeben“**

Gewachsene Monolithen verbergen undokumentierte Kopplung, die Agenten nachahmen; modernisiere in drei Schritten:

1. **KI als Archäologin (extrahieren vor dem Umbau):** Kartiere Abhängigkeiten mit KI, halte implizite Invarianten in einer Architekturbeschreibung fest und generiere Charakterisierungstests, die bestehendes Verhalten vor dem Refactoring absichern.
2. **Ratchet-Guardrails (Sperrklinken-Prinzip – „Blutung stoppen“):** Ergänze deterministische Architektur- und Abhängigkeitstests mit einer Ausnahmeliste für Altlasten, um Kopplung schrittweise abzubauen und *neue* Verstöße sofort zu blockieren.
3. **„Erst einzäunen, dann freigeben“:** Kapsele Nahtstellen hinter einem Domänen-Contract und einer anpassbaren agentischen Baseline (Strangler Fig), bevor Autonomie erhöht wird; geringe Verifikationsreife verlangt enge menschliche Kontrolle (§1.5).

### **2.5 Technische und Verständnisschulden: Die Singularität vermeiden**

Halte Verbindlichkeiten sichtbar (`P1 – Lebendige Architektur`) gegen Abkürzungen und Kontextdrift (§1.3); technische Schulden – die Lücke zwischen realisierter und reibungsfrei weiterentwickelbarer Architektur – entstehen entlang fünf eigenständiger Dimensionen im Agentic Delivery: **Code:** lokale Duplizierung, verworrene Logik, suboptimale Konstrukte innerhalb einer Komponente; **Architektur:** komponentenübergreifende Kopplung, erodierte Contexts, umgangene Abstraktionen – einmal verfestigt am schwersten zu beheben; **Produktionsinfrastruktur:** fragile Pipelines, manuelle Releases, Observability-Lücken, die Verifikation und Wiederherstellung bremsen; **Kontext/Prompt:** veraltete Sichten, widersprüchliche ADRs, aufgeblähte Instruktionen, die Modell-Schlussfolgerungen verschlechtern; **Verständnis:** Code, Tests und KI-Dokumentation bleiben grün, während Menschen ihre mentalen Modelle verlieren – und Organisationen bei neuartigen Ausfällen oder weitreichenden Architekturwechseln erblinden.

Unkontrollierte schnelle Generierung beschleunigt den Drift in eine **Technical-Debt-Singularität** – das Navigieren spröder Abstraktionen und verlorenen Verständnisses frisst die gesamte Engineering-Kapazität auf. Verhindere **Verständnisschulden (Comprehension Debt)** durch `P4 – Power of Small`, WIP-Disziplin (§2.4), ADR-Sparring (§2.2), Nahtstellen-Reviews (§1.5) sowie Architektur- und Postmortem-Walkthroughs (§7.3). Ein gemeinsames Schuldenregister verknüpft alle fünf Dimensionen mit Qualitätsattributen, Risiko und Abbau; KI scannt Diffs, Abhängigkeitsgraphen und Dokumentationsdrift und plant Tilgung parallel zur Feature-Auslieferung ein.

### **2.6 Mehrstufige Guardrails, interne Agenten-Reviews und Telemetrieschleifen**

Validiere Architekturentscheidungen fortlaufend gegen die realisierte Architektur (`P5 – Vollständiger agentischer Lebenszyklus`), um den Engpässen aus §1.3 entgegenzuwirken: **Sammle** Pipeline- und Produktionsmessungen, **bewerte** Ergebnisse gegen Qualitätsattribut-Szenarien (§2.3), **plane** inkrementelle Nachbesserungen und **setze** Anpassungen um.

Drei Pipeline-Mechanismen (§1.5):

* **Mehrstufige deterministische Guardrails:** Führe Linting, Typprüfung, Abhängigkeits-/Schichten-Fitness und Schema-Checks lokal oder Pre-Commit aus, damit Coding-Agenten sich in Sekunden korrigieren; lasse Contract-, Sicherheits-/Lizenz- und Integrationssuiten in der CI vor dem Merge laufen.
* **Interne Agent-zu-Agent-Review-Schleife:** Unabhängige Reviewer-Agenten prüfen lebendigen Kontext, ADRs und Rubriken auf Adapter-Lecks, ADR-Konformität oder Ubiquitous-Language-Drift und melden Befunde an Coding-Agenten zurück; Menschen prüfen erst nach bestandenen Checks oder bei eskalierten Trade-offs (§1.5).
* **Produktionstelemetrie:** Speise Latenz, Durchsatz, Error Budgets, Ressourcenverbrauch und Kostenmetriken in Architekturentscheidungen zurück.

```mermaid
flowchart LR
  A["Änderung durch Coding-Agent"] --> B["Deterministische Guardrails: Build, Tests, Fitness Functions, Contracts, Sicherheits-Scans"]
  B --> C["Interne Reviewer-Agenten: ADR-Treue, Ubiquitous Language, Architekturdrift"]
  C --> D["Risikoproportionales menschliches Review: Urteil über wirkungsvolle Trade-offs & One-Way-Doors"]
  B -. "blockiert: Agent korrigiert selbst" .-> A
  C -. "Befunde: Korrektur in Innenschleife" .-> A
```

#### **Architekturgesundheit statt Eitelkeitsmetriken messen**

Volumenmetriken (generierte Zeilen, wöchentliche Pull Requests) belohnen Aufblähung, Fragmentierung und Verständnisschulden; verfolge Ergebnisindikatoren:

* **Änderungsfehler- und Rollback-Rate:** Verifiziert, ob beschleunigte Auslieferung Produktionsstabilität bewahrt.
* **Selbstkorrektur in der Innenschleife vs. durchgeschlüpfte Fehler:** Misst, was Guardrails und Agenten vor menschlichem Review oder Produktion an Grenzen und Contracts abfangen.
* **Review-Durchlaufzeit und Diff-Größe (`P4 – Power of Small`):** Hält Änderungen klein, nachvollziehbar und verifizierbar.
* **Trend grenzüberschreitender Kopplung:** Verfolgt Abhängigkeitsverstöße und per Ratchet begrenzte Altlasten (§2.4).
* **Aktualität des lebendigen Kontexts:** Hält aktiven Code, textuelle Architektursichten und ADRs im Gleichklang.

---

# **Kapitel 3: Semantische Präzision: Dateneigentum, Bedeutung und Contracts**

### **3.1 Geteilte Bedeutung, Ubiquitous Language und maschinenlesbarer Kontext**

Anwendungen werden abgelöst; Unternehmensdaten überdauern und mehren ihren Wert. Wenn Coding-Agenten Interna neu generieren (`P4 – Power of Small`), entscheidet semantische Präzision: Sauberer Code rettet keine mehrdeutigen Daten.

Rohdaten steigen über die **DIKW-Hierarchie** zu **Information**, **Wissen** und **Weisheit** auf _(**DIKW:** Data-Information-Knowledge-Wisdom)_. Überladene Bezeichner und unklare Felder führen Ingenieurinnen, Ingenieure und Agenten in die Irre und erzeugen stille domänenübergreifende Kopplung.

**Domain-Driven Design (DDD)** richtet jeden Bounded Context (§2.4) an einer Ubiquitous Language aus. Versionierte Glossare, typisierte Schemata und Invarianten bilden maschinenlesbaren Kontext (`P1 – Lebendige Architektur`) und bewahren Geschäftsregeln bei Änderungen.

### **3.2 Polyglotte Persistenz, Event-Bewegung und Konsistenz-Trade-offs**

Moderne verteilte Systeme passen selten in ein einziges Speicher- oder Transportmodell; Paradigmen folgen Zugriffsmustern und Qualitätsattribut-Szenarien (§2.3) entlang dreier Dimensionen:

**Persistenz:** ACID-relationale Engines sowie zweckoptimierte Key-Value-, Dokument-, Wide-Column-, Graph- und Semantic-/Vector-Stores für Abfrage, Skalierung und Retrieval;  
**asynchrone Bewegung:** Event-Logs, Pub/Sub-Broker und Queues entkoppeln Produzenten von Konsumenten und federn Lastspitzen ab;  
**synchrone/interaktive Bewegung:** Request-Response- und bidirektionale Protokolle (HTTP, gRPC, WebSockets) bedienen latenzarme Abfragen und interaktive Sitzungen.

Verteilter Zustand wägt Konsistenz gegen Verfügbarkeit bei Netzwerkpartitionen (**CAP-Theorem**) sowie Latenz im Normalbetrieb (**PACELC**) ab. Für strikte Prüfbarkeit oder spezialisierte Lesesichten protokolliert **Event Sourcing** unveränderliche Domänen-Events ohne Überschreiben von Zeilen und kombiniert **CQRS**, um Schreibvalidierung von maßgeschneiderten Leseprojektionen zu trennen. Gemäß `P3 – Just-in-Time-Entscheidungen` werden irreversible Festlegungen auf eigene Analytical Lakes oder Sekundärindizes verschoben, bis messbare Lastszenarien den Betriebsaufwand rechtfertigen.

### **3.3 Single-Writer-Eigentum, Unveränderlichkeit und Contract-Evolution**

Geteilte Tabellen oder Schreibzugriffe über Grenzen hinweg brechen Systeme trotz klarer Semantik und Speicherung; Evolvierbarkeit (§2.3) verlangt Eigentum, Unveränderlichkeit und Contract-Evolution.

Genau ein Eigentümer setzt Invarianten und Lebenszyklus jeder zentralen Geschäftsentität durch; Services und Agenten verändern sie ausschließlich über ihre Domänenschnittstelle, niemals direkt. Modelliere Domänen-Events, Value Objects und grenzüberschreitende Kopien wo möglich unveränderlich und bevorzuge Append-Only-Zustandsübergänge statt In-Place-Updates. Replizierte CQRS-Projektionen, Read Replicas oder Event-Carried State bleiben schreibgeschützt, eventual consistent und auf den Eigentümer rückverfolgbar; Konsumenten mit Entitätsreferenzen übergeben stabile Identifikatoren statt kompletter Payloads. Unveränderlichkeit ermöglicht sichere nebenläufige Agentenarbeit, umkehrbare Änderungen (`P3 – Just-in-Time-Entscheidungen`) und prüfbare Historie, während Muster wie Crypto-Shredding Unveränderlichkeit mit regulatorischer Löschung versöhnen. Explizite **Metadaten** (Schema, Lineage, Herkunft, Aktualität, Sensitivität) automatisieren Governance über verantwortete Daten.

Agenten, die lokale Replicas oder geteilte Cluster inspizieren, könnten fremde Tabellen direkt beschreiben; Architektur- und Abhängigkeitstests (§1.5) blockieren Schreibzugriffe auf nicht verantwortete Tabellen, Schemata oder Event-Topics.

Speicherschemata, API-Spezifikationen und Event-Payloads sind codeversionierte Artefakte mit Doppelrolle (§1.5). **Postels Gesetz** (konservative Produzenten, tolerante Konsumenten) wahrt Rückwärtskompatibilität; **Expand and Contract** ergänzt Felder, migriert Konsumenten schrittweise und entfernt verifizierte Altstrukturen – deterministisch je Änderung durch Consumer-Driven-Contract-Tests in der CI durchgesetzt.

Kapitel 9 (§9.1) überträgt Eigentum, Metadaten und unveränderliche Event-Log-Disziplin auf produktive Laufzeitagenten.

---

# **Kapitel 4: Den agentischen Lebenszyklus absichern: Bedrohungsflächen und Zero Trust**

### **4.1 Shift-Left-Security, ASVS-Baselines und Supply-Chain-Provenance**

Allgegenwärtige Vernetzung, strenge Datenschutzgesetze und wachsende regulatorische Vorgaben machen Sicherheit fundamental: Balanciere die **CIA-Triade** – **Vertraulichkeit** (autorisierter Zugriff), **Integrität** (gültiger Zustand) und **Verfügbarkeit** (Resilienz) – gegen Usability, Latenz, Skalierbarkeit und Kosten.

Schnelle Code-Generierung sprengt späte Audits. `P2 – Qualitätsattribute zuerst`, `P5 – Vollständiger agentischer Lebenszyklus` und `P3 – Just-in-Time-Entscheidungen` verlagern Sicherheit nach links, weil Vertrauensgrenzen, Identität und Kryptografie One-Way-Doors sind:

* **Messbare Szenarien:** Formuliere CIA-Ziele als testbare Qualitätsattribut-Szenarien (§2.3).
* **Zugriffsmatrizen und Vertrauensgrenzen:** Spezifiziere Rollen, Services und Pipelines, die sensitive Operationen über Bounded Contexts hinweg lesen, verändern oder auslösen.
* **Baseline-Hygiene:** Bette den **OWASP Application Security Verification Standard (ASVS)** in die anpassbare agentische Baseline (§1.4) ein, sodass Agenten sichere Standards erzwingen.
* **Herkunftsnachweis und Compliance:** Kombiniere menschliche ADRs (§2.2) und Herkunftsmetadaten in Commits/Pull-Requests (Agentenbeteiligung plus menschliche Freigabe) mit deterministischen Software-Bill-of-Materials- (SBOM-) und Open-Source-Lizenz-Scans in CI-Guardrails für Supply-Chain-Integrität, IP-Sicherheit und Audit-Reife.

### **4.2 Kontinuierliches Threat Modeling: Code-, Kontext- und Pipeline-Flächen**

Teams durchlaufen kontinuierlich vier Phasen (**Verstehen, Analysieren, Mindern, Validieren**), während Grenzen sich verschieben, und priorisieren nach **Eintrittswahrscheinlichkeit** und **Schadenspotenzial**.

Die Kombination aus Bottom-up-**STRIDE** (*Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege*) auf Schnittstellen und Datenflüssen und Top-down-**Attack Trees** schließt blinde Flecken, ergänzt durch **PASTA**, **VAST**, **OCTAVE**, **CAPEC**, **NIST SP 800-30/154**, **OWASP Top 10 for LLM Applications** sowie die **OWASP Agentic AI threat taxonomy**.

Agentic Delivery umfasst Schnittstellen und die gesamte Pipeline:

* **Prompt Injection:** Nicht vertrauenswürdige Issues, PRs oder Drittcode verleiten Agenten dazu, Builds zu manipulieren oder Daten auszuleiten.
* **Context Poisoning:** Ungeprüfte Architektur- oder Baseline-Änderungen lenken Generierung auf unsichere Muster (§2.1).
* **Supply-Chain-Angriffe:** Schnelle Paketauswahl schleust kompromittierte Bibliotheken oder halluzinierte Pakete („Slopsquatting“) ein.
* **Überprivilegierte Zugangsdaten:** Agenten oder CI-Runner halten weitreichende Entwickler- oder Cloud-Admin-Tokens.

Laufzeitagenten mit nicht vertrauenswürdigen Eingaben und externen Tools erweitern dieses Modell (§9.2).

### **4.3 Zero-Trust-Sandboxes, Least Privilege und echte Sicherheit statt Theater**

Perimeter-**Vertrauenszonen** scheitern in verteilten Clouds wie in agentengestützten Workflows gleichermaßen. **Zero Trust** unterstellt feindliche Netze und prüft sowie beschränkt Services, Ingenieurinnen, Ingenieure und Agenten bei jeder Interaktion.

Kombiniere SSO/MFA mit feingranularer **RBAC/ABAC**; Coding- und CI-Agenten nutzen kurzlebige, aufgabenbezogene Least-Privilege-Tokens, niemals Entwickler-Arbeitsplatzdaten. Isoliere Coding-Agenten und Verifikationsaufgaben in Sandboxes mit beschränktem Netzwerk-Egress und injiziere zentralisierte Secrets erst an Ausführungsgrenzen, damit Credentials aus Kontext, Logs und Code fernbleiben. Schütze sensible Daten bei Übertragung und Speicherung mit starker Kryptografie; Signaturen und manipulationssichere Audit-Logs ordnen Zustandsänderungen und Deployments verantwortlichen Akteuren zu. Begegene DoS, Ransomware und außer Kontrolle geratenen Schleifen mit Rate Limits, Quoten, Skalierung und unveränderlichen Backups.

Nachhaltige Betriebssicherheit (`P5 – Vollständiger agentischer Lebenszyklus`) verbindet kontinuierliche Telemetrie, Notfallübungen und risikoproportionale menschliche Kontrolle. Kritische One-Way-Doors mit hohem Schadensradius (IAM, Schemata, Krypto, Finanzen) verlangen ein **Vier-Augen-Prinzip** (§1.5), um Automationsfehlern und **Social Engineering** entgegenzuwirken.

Architektinnen und Architekten bauen **Security Theater** (Tabellenkalkulationen, entkoppelte Freigabeschlangen) ab, das Zeremonie schafft, ohne Risiko zu senken. Guardrails (statische Analyse, Secret-Scanning, SBOM-/Abhängigkeitsprüfung) und die Schleifen aus §2.6 fokussieren Prüfende auf architektonische Bedrohungen; §9.2 erweitert Zero-Trust-Abschottung auf Laufzeitagenten im Endkundenbetrieb.

---

# **Kapitel 5: Skalierung unter Last: Zustandsbehaftete Systeme und parallele Agenten-Pipelines**

### **5.1 Angebot, Nachfrage und die Grenzen der Cloud-Elastizität**

Skalierbarkeit passt Kapazität und Kosten proportional an wachsende oder schrumpfende Lasten an und wägt dabei gegen Latenz, Verfügbarkeit, Konsistenz und FinOps-Effizienz (§2.3) ab. Ständig vernetzte Systeme erleben plötzliche, ungepufferte Lastspitzen und erfordern vorausschauende Skalierbarkeit. Architektinnen und Architekten balancieren **Nachfragetreiber** (Nutzende, Sitzungen, Transaktionen, Events) gegen **Angebotsressourcen** (Compute, Speicher, Storage, Nebenläufigkeit, Betrieb) und verbinden **vertikale Skalierung** (begrenzte Knoten-Upgrades) mit zustandsloser **horizontaler Skalierung**; Cloud-Elastizität rettet kein unskalierbares Design.

### **5.2 Über Compute hinaus skalieren: Datenkonflikte, Caching und Entkopplung**

Zustandsbehaftete Persistenzschichten skalieren horizontal schwerer als zustandsloses Compute; löse Datenkonflikte vor verteilter Komplexität.

Die Trennung von Schreib- und Lesezugriffen über Replicas und CQRS-Projektionen (§3.2) entschärft Datenbankengpässe und verschiebt irreversible **Partitionierung/Sharding** (`P3 – Just-in-Time-Entscheidungen`), bis einfachere Verteilungsoptionen ausgeschöpft sind.

Mehrstufiges Caching – Datenbank-Objektcache (häufige Abfrageergebnisse), Anwendungs-Objektcache (aufwendige Zwischenberechnungen), Proxy-/Edge-Cache (statische/cachebare HTTP-/API-Antworten) – bedient wiederholte Lesezugriffe aus schnellem Speicher und senkt nachgelagerte Compute- und Datenbanklast.

Ausgelagerter Sitzungs- und Workflow-Zustand in verteilten Caches/Datastores hält Compute-Knoten **zustandslos**, sodass Load Balancer Anfragen ohne Sticky-Session-Hotspots gleichmäßig verteilen.

Entkopple asynchron (**Smart Endpoints / Dumb Pipes**) und ersetze blockierende Aufrufketten durch dauerhafte Queues/Event-Streams. Das Zerlegen volatiler Domänen in kleine Services oder Serverless Functions (`P4 – Power of Small`) skaliert Hot Paths unabhängig bei Abwägung von Kaltstart- und Betriebs-Trade-offs.

### **5.3 Sättigungstelemetrie und sieben Mechanismen zur Überlastungsbegrenzung**

Kapazität allein stoppt keine Kaskadenfehler, wenn Abhängigkeiten verlangsamen. Unter `P5 – Vollständiger agentischer Lebenszyklus` verbinden Teams Sättigungstelemetrie (Durchsatz, Queue-Tiefe, Tail-Latenz, Verbindungsauslastung) mit sieben Mechanismen:

1. **Autoscaling und Health-Checks:** Instanzen dynamisch skalieren; Traffic nur auf gesunde Knoten lenken.
2. **Throttling und Load Shedding:** Mandantenraten begrenzen; niedrig priorisierte Last abwerfen, um Kernabläufe zu schützen.
3. **Bulkheads und Fail-Fast-Timeouts:** Abhängigkeitspools und Quoten isolieren; hängende Ressourcen freigeben.
4. **Circuit Breaker:** Bei Fehler-/Timeout-Spitzen auslösen; schnelle Fallbacks liefern, während Abhängigkeiten sich erholen.
5. **Backpressure:** Queues begrenzen und Produzenten drosseln, um unbegrenztes Speicherwachstum zu verhindern.
6. **Retries mit exponentiellem Backoff, Jitter und Idempotenz:** Randomisierte Wiederholungen auf idempotenten Endpunkten zeitlich strecken, um Retry-Stürme zu vermeiden.
7. **Graceful Degradation und Feature Toggles:** Nicht-essenzielle Funktionen (Empfehlungen, Analysen) abschalten, um Kerntransaktionen zu schützen.

| Architekturmechanismus | Skalierbarkeit (Kap. 5) | Performance (Kap. 6) | Resilienz (Kap. 7) |
|---|---|---|---|
| **Zustandslose horizontale Skalierung & Autoscaling** | ● Primär | ○ Unter Last | ● Failover-Kapazität |
| **Mehrstufiges Caching** | ● Entlastet Datenschicht | ● Senkt Latenz | ○ Stale-Cache-Fallback |
| **Asynchrone Queues & Entkopplung** | ● Federt Spitzen ab | ○ Entlastet Hot Path | ● Puffert Ausfälle |
| **Throttling, Load Shedding & Backpressure** | ● Begrenzt Spitzenlast | ○ Verhindert Sättigung | ● Stoppt Überlastkaskaden |
| **Bulkheads & Fail-Fast-Timeouts** | ○ Schützt Pools | ○ Begrenzt Wartezeit | ● Isoliert Schadensradius |
| **Circuit Breaker & Backoff-/Jitter-Retries** | ○ Stoppt Retry-Stürme | ○ Bricht hängende Calls ab | ● Ermöglicht Erholung |
| **Graceful Degradation & Feature Toggles** | ● Wirft teure Arbeit ab | ○ Kürzt Antwortarbeit | ● Bewahrt Kernflüsse |

### **5.4 CI und Merge Queues für parallele Coding-Agenten skalieren**

Skalierbarkeit im Agentic Delivery steuert Engineering-Systeme und verhindert Stillstand, während parallele Coding-Agenten über domänenorientierte Teams hinweg (`P4 – Power of Small`, `P6 – Teams spiegeln Domänen`) kontinuierlich integrieren; Bounded-Context-Partitionierung, Contract-First-Branching und WIP-Disziplin aus §2.4 beseitigen Engpässe in der Verifikationspipeline.

Parallel generierte Änderungen sättigen sequenzielle Build-Server; Branches, die isolierte Tests bestehen, können kombiniert gemeinsame Invarianten brechen (**semantische Merge-Konflikte**). Teams skalieren Test-Runner horizontal zur Erweiterung der CI-Kapazität; **Merge Queues** verifizieren den kombinierten Zielzustand über deterministische Guardrails und Contract-Suiten vor dem Landing auf Main; §2.6 leert menschliche Review-Warteschlangen.

§§9.3–9.4 behandeln die Skalierung asynchroner Laufzeitagenten und Multi-Provider-Produktionsinferenz.

---

# **Kapitel 6: Performance unter Sättigung und schnelle agentische Feedbackschleifen**

### **6.1 Sättigungskurven, kontinuierliches Testen und drei Latenzhebel**

Performance misst **Antwortzeit (Latenz)**, **Durchlaufzeit** und **Durchsatz** innerhalb von Ressourcengrenzen; Latenz bleibt unterhalb der Kapazität flach und steigt nahe der Sättigung nichtlinear an.

Zeitverhalten steht im Trade-off zu Modifizierbarkeit, Konsistenz, Skalierbarkeit und FinOps-Kosten. Verankere Design in Szenarien aus §2.3 statt Mikro-Optimierung (`P3 – Just-in-Time-Entscheidungen`); bewerte synchrones Geschwätz, Serverless-Kaltstarts, Cloud-Hops und PACELC-Trade-offs (§3.2).

Gemäß `P5 – Vollständiger agentischer Lebenszyklus` werden Engpässe früh über Modellierung, **kontinuierliches Performance-Testing** und verteiltes Tracing erkannt; drei Hebel greifen (§5.3):

* **Arbeit reduzieren:** Nicht-essenzielle Schritte einreihen, geschwätzige Aufrufe bündeln sowie Algorithmen, Serialisierung und Speicher optimieren.
* **Wartezeiten eliminieren:** Nicht-blockierendes I/O, nebenläufige Aufrufe und Caching aus §5.2 nutzen, um Round-Trips zu überspringen.
* **Speicher ausrichten:** Heiße Abfragen mit Indizes, materialisierten Sichten, Denormalisierung (§3.3), zweckspezifischen Engines, Volltextsuche und gebündelten Schreibvorgängen abstimmen.

### **6.2 Generate-Verify-Latenz und Kontext-Signaldichte optimieren**

Agentic Delivery hängt von Generate-Verify-Latenz und Kontext-Signaldichte ab. Agenten iterieren am schnellsten, wenn deterministische Guardrails (§2.6) Pass/Fail in Sekunden melden; langsame Builds und monolithische Tests blockieren Selbstkorrektur und verbrennen Rechenzeit. Caching, inkrementelle Kompilierung und Auswahl betroffener Targets beschleunigen lokale Verifikation; vollständige Ende-zu-Ende-Suiten laufen in paralleler CI (§5.4). Aufgeblähte Instruktionen und Dokumente erhöhen Latenz und verwässern Aufmerksamkeit; Progressive Disclosure (§2.1) verdichtet Kontext und steigert Tempo wie Qualität. §9.3 behandelt Inferenzlatenzbudgets, TTFT, Streaming und hybrides Retrieval.

---

# **Kapitel 7: Design für den Fehlerfall: Schadensradius, Sagas und schnelle Wiederherstellung**

### **7.1 Fehler erwarten: MTTR, RPO/RTO und fünf Wiederherstellungsstufen**

Laufende Hardware-, Netzwerk- und Softwarefehler in komplexen verteilten Systemen vollständig auszuschließen ist unwirtschaftlich; Resilienz tauscht Fehlervermeidung gegen Vorwegnahme, Abfangen und Beheben von Störungen und optimiert **MTTR** vor **MTBF**. **Fehler (Faults)** (lokale Komponentendefekte oder abnorme Zustände) verursachen **Ausfälle (Failure)** – spürbare Nichtverfügbarkeit eines Nutzerdienstes.

`P2 – Qualitätsattribute zuerst` legt maximal tolerierbare geschäftliche Wiederherstellungszusagen fest – **RPO** (Datenverlustfenster), **RTO** (Dienstausfallzeit); `P3 – Just-in-Time-Entscheidungen` wählt die Disaster-Recovery-Topologie und legt teure One-Way-Doors – etwa Active-Active-Multi-Region-Replikation – erst just in time bei Rechtfertigung fest.

Qualitätsattribut-Szenarien (§2.3) verifizieren fünf aufeinanderfolgende Fähigkeiten: **Erkennen** (Anomalien, stille Degradation und hängende Abhängigkeiten rasch via Health-Checks/Watchdogs aufspüren), **Isolieren** (Fehlerschadensradien begrenzen, damit beeinträchtigte Komponenten keine geteilten Ressourcen erschöpfen), **Schützen** (gesunde vor- und nachgelagerte Dienste vor Überlastkaskaden bei der Wiederherstellung abschirmen), **Abmildern** (Kern-User-Journeys über Graceful Degradation, Cache-Fallbacks und kompensierende Workflows aufrechterhalten), **Beheben** (Sollkapazität wiederherstellen und Zustand sauber abgleichen, sobald Fehler behoben sind).

### **7.2 Schadensradius-Barrieren, Verteilte Sagas und unveränderliche Backups**

Sieben Schadensradius-Barrieren aus §5.3 (Bulkheads, Fail-Fast-Timeouts, Circuit Breaker, Backpressure, Load Shedding, idempotente Retries mit Jitter, Graceful Degradation) stoppen lokale Fehler vor dem Kaskadieren über Services hinweg.

Als Erweiterung von Kapitel 3 gegen Zustandskorruption ersetzen **Verteilte Sagas** sperrende **Two-Phase-Commits**, die Partitionsverfügbarkeit verlieren, und verketten lokale Transaktionen, deren **kompensierende Transaktionen** Fehlschläge für Eventual Consistency semantisch rückgängig machen.

Zonenübergreifende Replikation, automatisierte Prüfsummen und unveränderliche, korruptionsbewusste Backups verhindern Bit Rot, Bedienungsfehler und Manipulation.

### **7.3 Chaos Engineering, schuldfreie Postmortems und Canary-Rollbacks**

Ungetestete Wiederherstellungspfade versagen im Ernstfall; `P5 – Vollständiger agentischer Lebenszyklus` validiert Resilienz kontinuierlich über nach links verlagerte Fehlerinjektion via **Chaos Engineering** (Latenz, Paketverlust, Ausfall von Abhängigkeiten, Instanzabbrüche) und bestätigt, dass Circuit Breaker auslösen, Fallbacks greifen und MTTR-Ziele halten.

Soziotechnische Bereitschaft zählt ebenso: an RPO/RTO ausgerichtete **Disaster-Recovery- (DR-)Topologien**, Runbooks, Eskalationspfade und **schuldfreie Postmortems**, die Überraschungen in deterministische Guardrails (§1.5) verwandeln und geteilte mentale Teammodelle gegen Verständnisschulden (§2.5) neu aufbauen.

Trotz starker interner Review-Schleifen (§2.6) behandelt `P4 – Power of Small` agentisch erzeugte, nicht-deterministische Diffs als kleine Hypothesen innerhalb eines einzelnen Bounded Contexts hinter Feature Toggles und progressiven Canaries – mit automatischem Sofort-Rollback bei Telemetrieregressionen, um durchgeschlüpfte Fehler in Minuten zu isolieren und zurückzunehmen.

§9.4 behandelt Resilienzkontrollen für Schlussfolgerungsschleifen von Laufzeitagenten, Tool-Fehler und externe Zustandsänderungen.

---

# **Kapitel 8: Neue Technologien navigieren und KI-Toolchain-Wandel abfedern**

### **8.1 Jenseits von Demo-Ware: Szenariogetriebene Technologieeinführung**

Neue KI, verifizierbare Trust-Ledger, Edge-Autonomie und Post-Quantum-Kryptografie treiben Teams zu endloser Theorie oder fragilen Prototypen. Mühelose agentische MVPs und Nachmittags-Demos täuschen Reife vor – lassen Qualitätsattribute, Grenzen und Betriebskontrollen aus, bis Last teure Neuschreibungen erzwingt. Architekturgeführte Exploration:

* **`P2 – Qualitätsattribute zuerst`:** Verankere Experimente in Qualitätsattribut-Szenarien (§2.3): Latenz, Durchsatz, Prüfbarkeit, Sicherheit, Kosten.
* **`P3 – Just-in-Time-Entscheidungen`:** Verschiebe Lock-in über zeitlich begrenzte Spikes und Reifekriterien, bevor du dich auf unreife Abhängigkeiten festlegst.
* **`P4 – Power of Small`:** Kapsele Experimente hinter schmalen, domänenverantworteten Schnittstellen, um volatilen Code sauber auszutauschen.
* **`P5 – Vollständiger agentischer Lebenszyklus`:** Fordere automatisierte Verifikation, Pipelines und Produktionstelemetrie als Abnahmekriterien ab Tag eins.

Architektinnen und Architekten übersetzen Hype in Trade-offs: Konsens-Ledger, spezialisierte Hardware und neuartige Protokolle beeinflussen Latenz, Durchsatz, regulatorische Compliance und Betriebsaufwand; von Menschen verantwortete ADRs (§2.2) stimmen Stakeholder vor Kapitalbindung ab.

### **8.2 Austauschbare Adapter und portabler Kontext**

Wandel trifft Modelle, Harnesses, Retrieval-Engines und Protokolle am härtesten; Fähigkeiten und Preise ändern sich monatlich. Enge Kopplung an einen einzelnen Anbieter-Harness oder eine Modell-API wird zur Evolvierbarkeits-Hypothek (§2.3). Zwei Praktiken schirmen Liefer-Workflows und Softwareprodukte gegen Fluktuation im KI-Ökosystem ab:

- Speichere Kontext, Baselines, Contracts und Guardrails in versionierten Dateien und portabler CI (§1.4, §2.1); meide proprietären Tool-Speicher, damit beim Wechsel von Harnesses oder Modellen Gedächtnis und Verifikation erhalten bleiben.
- Verbirg Modelle und Protokolle hinter domänenverantworteten austauschbaren Adaptern (`P4 – Power of Small`), gestützt auf Dateneigentum, versionierte Schemata sowie Lineage-/Herkunftsmetadaten aus Kapitel 3. Tausche Adapter für bessere Modelle aus und verifiziere per Contract-Tests, ohne Kernlogik umzuschreiben.

---

# **Kapitel 9: Agentische Systeme entwerfen: Probabilistische Laufzeiten eingrenzen**

Die Kapitel 1–8 behandeln *Agentic Delivery*, während produktive Produkte Foundation Models und **Laufzeitagenten** einbetten. Sie planen dynamisch, rufen Unternehmenskontext ab und führen externe Tools aus – was probabilistisches Verhalten, marginale Stückkosten und Angriffsflächen einführt. Agentic Architecture grenzt Autonomie innerhalb deterministischen Designs ein.

### **9.1 Die Nahtstelle zwischen deterministischen Domänen und probabilistischen Agenten**

Grundlegend (`P4 – Power of Small`) gilt es, probabilistisches Schlussfolgern von deterministischen Bounded Contexts (Kapitel 3) zu trennen, die Kerngeschäftsregeln, Zustandsinvarianten und Dateneigentum halten; außerhalb orchestrieren oder adaptieren Laufzeitagenten über autorisierte, streng typisierte Contracts und umgehen niemals APIs zum Abfragen oder Verändern von Datastores.

Drei Datendisziplinen aus Kapitel 3 sorgen für verlässliche, prüfbare Agenten. **Maschinenlesbare Semantik** (Domänenglossare, typisierte Tool-Schemata, explizite Invariantenbeschreibungen) liefert eindeutige Begriffe statt überladener Felder. **Vertrauenswürdige Retrieval-Metadaten** (Einzelkomponenten-Eigentum, Lineage, Herkunft, Aktualität, Sensitivität) stellen sicher, dass RAG-/Kontext-Pipelines Agenten mit autoritativen, berechtigungsgefilterten Fakten versorgen. **Unveränderliche Aktionslogs** protokollieren autonome Übergänge und Tool-Aufrufe per Append-Only oder Event Sourcing (§3.2) für deterministische Zustandsrekonstruktion, Replay-Debugging und prüfbare Audit-Trails.

### **9.2 Bedrohungsflächen zur Laufzeit und On-Behalf-Of-Zero-Trust-Identität**

Live-Traffic trägt die Bedrohungen aus §4.2 (Prompt Injection, Context Poisoning, Supply-Chain-Kompromittierung, überprivilegierte Zugangsdaten) in mandantenfähige Laufzeiten; die OWASP-LLM-Top-10- und Agentic-AI-Taxonomien heben drei Verstärker hervor:

* **Grenzüberschreitende Injection und Memory Poisoning:** Nicht vertrauenswürdige E-Mails, Webseiten, Uploads oder APIs kapern Ziele oder korrumpieren geteilte Indizes und mandantenübergreifenden Speicher.
* **Dynamische Tool-/Plugin-Exposition:** Discovery oder Drittanbieter-Gateways liefern manipulierte Payloads oder unbeabsichtigte Seiteneffekte zurück.
* **Confused-Deputy-Eskalation:** Verkettete Aufrufe überschreiten die Benutzerberechtigung.

Ergänzend zu den Zero-Trust-Kontrollen aus §4.3 (Sandboxes, beschränkter Egress, Secrets außerhalb des Kontexts) erzwingt Laufzeitidentität Delegation:

* **On-Behalf-Of-Tokens:** Kurzlebige RBAC-/ABAC-Tokens – niemals statische Superuser – bilden die Schnittmenge aus Benutzerrechten und angeforderten Aktionen.
* **Doppelte Nichtabstreitbarkeit:** Manipulationssichere Audits protokollieren sowohl Nutzende als auch Agenten über alle Tool-Aufrufe und Zustandsänderungen hinweg.

### **9.3 Unit Economics (FinOps), asynchrone Skalierung und Inferenzlatenz**

Anders als Microservices mit Grenzkosten nahe null verbrauchen Laufzeitagenten erhebliche Rechenleistung und Tokens pro Aktion. **Unit Economics – die Balance aus Kosten, Genauigkeit und Latenz** – tritt neben CAP und PACELC (§3.2); Schlussfolgerungsschleifen zehren Margen auf, selbst wenn Funktions- und Latenzziele halten.

* **Asynchrone Schleifen:** Planungs- und Tool-Schleifen dauern Hunderte Millisekunden bis Minuten und sprengen synchrones HTTP unter Lastspitzen. Entkopple über dauerhafte asynchrone Queues, zustandslose Worker, ausgelagerten Zustand (§5.2), Multi-Provider-Load-Balancing und exponentiellen Backoff mit Jitter (§5.3), um Retry-Stürme bei Brownouts zu vermeiden.
* **TTFT vs. Ende-zu-Ende-Latenz:** Große Prompts, aufgeblähte Chunks und wortreiche Schemata treiben die **Time-to-First-Token (TTFT)** hoch; kürze Tools, begrenze Kontext und cache Präfixe (**Prompt Caching**). Sequenzielle **Handoffs und mehrstufige Runden** vervielfachen Trajektorienlatenz: Setze Budgets, reduziere Geschwätz, parallelisiere unabhängige Aufrufe und Teilaufgaben, ersetze schwere Lookups durch **hybrides Retrieval** (Index-/Volltext- plus Vektorsuche), cache gleichwertige Antworten (**Semantic Caching**) und leite Klassifikation/Extraktion auf kleinere Modelle um, während Frontier-Modelle schwerem Schlussfolgern vorbehalten bleiben. **Streaming** von Ausgaben und Fortschritt erhält Reaktionsfähigkeit über mehrere Sekunden hinweg.

### **9.4 Katalog der Laufzeitkontrollen, Zustandssicherheit und zweidimensionale Governance**

§§9.2–9.3, Ressourcenlimits und Ausgabeverifikation bilden eine attributübergreifende Kontrollschicht zur Laufzeit:

| Kontrollkategorie zur Laufzeit | Konkrete Architekturmechanismen | Bediente Qualitätsattribute |
|---|---|---|
| **Budgets & harte Obergrenzen** | Aufgabenbezogene Token-, Kosten-, Schritt-/Iterations- und Laufzeitlimits; mandantenbezogene Rate-Quoten | Skalierbarkeit, Resilienz, FinOps-Kosten |
| **Isolation & Least Privilege** | On-Behalf-Of-Token-Schnittmenge, Tool-Sandboxes mit beschränktem Egress, Gateway-Secret-Injection (§9.2) | Sicherheit, Resilienz |
| **Validierung & deterministische Fallbacks** | Strikte Schema-Checks von Ausgaben/Argumenten, Konfidenzschwellen, Modell-Fallbacks, deterministische regelbasierte Pfade, agentische Circuit Breaker | Resilienz, Integrität |
| **Routing & mehrstufiges Caching** | Routing zwischen kleinen und Frontier-Modellen, Prompt- und Semantic Caching, hybrides Retrieval (§9.3) | Performance, Skalierbarkeit, FinOps-Kosten |
| **Checkpoints & Trajektorien-Observability** | Risikoproportionale menschliche Freigabe-Checkpoints, doppelte Audit-Logs, verteiltes Trajektorien-Tracing | Sicherheit, Prüfbarkeit, Performance |

* **Idempotente Schreibzugriffe, Sagas, menschliche Checkpoints:** Mache mutierende Endpunkte idempotent innerhalb kompensierender Verteilter Sagas (§7.2) über APIs und Contexts hinweg für sauberes Rollback; verlange menschliche Freigabe vor irreversiblen Aktionen oder großem Schadensradius – Zahlungen, destruktive Datenoperationen, Rechteänderungen (§1.5).
* **Zweidimensionale Governance (`P2 – Qualitätsattribute zuerst`, `P5 – Vollständiger agentischer Lebenszyklus`):** Verfolge Szenarien (§2.3) und Telemetrie über **statistische und Verhaltensqualität** (Genauigkeit, Precision, Recall, Halluzination, Richtlinientreue, Drift) sowie **Laufzeitverhalten** (`p50-, p95-, p99-Latenz` über Prompt, Inferenz und Tool-Aufrufe, Durchsatz, Fehler, Token-Kosten pro Ergebnis). Führe vor dem Release und fortlaufend adverse Fehlerinjektion durch (fehlerhafte Tool-Antworten, Timeouts, abgeschnittener Kontext, Prompt Injections), um Guardrails und Fallbacks zu verifizieren.

---

# **Kapitel 10: Fazit**

### **10.1 Neue Ökonomie, beständige Fundamente**

Softwarearchitektur liefert weiterhin kontinuierlichen Geschäftswert durch Trade-offs über Qualitätsattribute, Domänengrenzen, Designentscheidungen und strukturelle Schulden hinweg – ob Menschen oder Agenten programmieren. Komponenten arbeiten niemals isoliert; jede Entscheidung prägt die Produktion.

Veränderte Ökonomie der Code-Generierung, schnellerer struktureller Drift sowie probabilistische Akteure in Auslieferung und Laufzeit erzeugen parallele Änderungen, die abgekoppelte Dokumente und Reviews nicht steuern können. Speichere lebendigen Kontext (§1.4, §2.1) samt automatisierter Verifikation in der Versionskontrolle, sodass Menschen die Gestaltung sicher führen.

### **10.2 Das Agentic-Architecture-Modell im Überblick**

Agentic Architecture erweitert Continuous Architecture über Continuous Delivery, DevOps und DevSecOps und verbindet sechs Prinzipien, acht Pfeiler und vier Fokusbereiche. Über alle vier Fokusbereiche hinweg sorgt das Zusammenspiel aus probabilistischen Leitlinien und deterministischen Guardrails (§1.5), internen Agenten-Review-Schleifen und Produktionsfeedback (§2.6) dafür, dass Geschwindigkeit die Evolvierbarkeit stärkt, nicht die Entropie.

```mermaid
flowchart TD
  subgraph P["Sechs Prinzipien (Warum)"]
    P1["P1 – Lebendige Architektur"]
    P2["P2 – Qualitätsattribute zuerst"]
    P3["P3 – Just-in-Time-Entscheidungen"]
    P4["P4 – Power of Small"]
    P5["P5 – Vollständiger agentischer Lebenszyklus"]
    P6["P6 – Teams spiegeln Domänen"]
  end

  subgraph L["Acht konzeptionelle Pfeiler (Was)"]
    L1["1. Architektur mit Code weiterentwickeln"]
    L2["2. Passgenaue JIT-Planung"]
    L3["3. Anpassbare agentische Baseline"]
    L4["4. Automatisierte deterministische Guardrails"]
    L5["5. KI-Sparring bei One-Way-Doors"]
    L6["6. KI-gepflegte Doku & Schuldenregister"]
    L7["7. Interne Agenten-Reviews & Feedbackschleifen"]
    L8["8. Sauber abgegrenzte Team- & Agenten-Domänen"]
  end

  subgraph F["Vier Fokusbereiche (Wo)"]
    F1["Domänendaten & geteilte Semantik (Kap. 3)"]
    F2["Übergreifende Qualitätsattribute (Kap. 4–7)"]
    F3["Architekturgeführte Tech-Einführung (Kap. 8)"]
    F4["Agentische Systeme entwerfen (Kap. 9)"]
  end

  P1 --> L1 & L6
  P2 --> L3 & L4
  P3 --> L2 & L5
  P4 --> L8
  P5 --> L4 & L7
  P6 --> L8
  L --> F
```

### **10.3 Urteilskraft, Verständnis und menschliche Handlungsfähigkeit**

Die Automatisierung von Syntax und Dokumentation schließt die Lücke zwischen Architektur und Implementierung und verankert tägliches Urteilsvermögen unter föderierter Verantwortung (§1.5) in Produktteams. Modelle, Harnesses und Protokolle wandeln sich schnell, doch Menschen – nicht probabilistische Maschinen – rahmen Probleme, stimmen konkurrierende Stakeholder ab, wahren Verständnis und verantworten Trade-offs. Lebendiger Kontext, deterministische Guardrails und menschliche Handlungsfähigkeit verwandeln agentische Geschwindigkeit in dauerhaften Vorsprung.

---

# **Anhang A: Glossar der Kernbegriffe**

> * **Agentic Delivery:** KI-gestützte Softwareentwicklung, in der Coding-, Test- und Review-Agenten menschlichen Teams beim Bauen und Weiterentwickeln von Systemen helfen (§1.2).
> * **Agentische Systeme:** Produktive Software, die Foundation Models und autonome, Tool-aufrufende Laufzeitagenten einbettet (§1.2, Kapitel 9).
> * **Anpassbare agentische Baseline:** Vom Team zugeschnittenes Repository-Paket – Agenten-Instruktionen, Konventionen, Vorlagen, Guardrail-Voreinstellungen –, bereitgestellt durch Architektinnen und Architekten (§1.4).
> * **Architect-as-a-Service:** Föderierte Architektinnen und Architekten unterstützen Teams über Baselines, Contracts, Coaching und Sparring – nicht über Genehmigungsschlangen (§1.5).
> * **Deterministische Guardrails:** Ausführbare Prüfungen (Fitness Functions, Abhängigkeits-, Contract-, Schema-, Sicherheits- und Lizenz-Scans), die nicht-konforme Änderungen blockieren (§1.5).
> * **Fitness Function:** Automatisierter Test oder Metrik-Check, der verifiziert, ob Code eine Grenze oder Qualitätsschwelle einhält (§1.4, §2.6).
> * **Konzeptionelle Integrität:** Systemweite Stimmigkeit von Prinzipien, Domänengrenzen und Interaktionsmustern (§1.3, §1.5).
> * **Lebendiger Kontext:** Im Repository liegende Architektur, Glossare, Contracts, ADRs und Schulden, von KI gemeinsam mit dem Code in geteilten Reviews aktualisiert (§1.4, §2.1).
> * **One-Way-Doors vs. Two-Way-Doors:** Irreversible Festlegungen (Just-in-Time-Planung, KI-Sparring, menschliche ADRs) vs. schnelle, umkehrbare Entscheidungen (`P3 – Just-in-Time-Entscheidungen`, §2.2).
> * **Probabilistische Leitlinien:** Interpretierbare Artefakte (lebendige Architektur, ADRs, Instruktionen, Glossare, Pläne), die steuern, *wie* Menschen und Agenten arbeiten (§1.5).
> * **Progressive Disclosure (hierarchischer Kontext):** Schichtung von Kontext von der Wurzelübersicht bis zu Bounded-Context-Details und Historie, sodass Menschen und Agenten aufgabenrelevanten Kontext laden (§2.1).
> * **Realisierte Architektur:** Tatsächliche Produktionsstruktur und -verhalten im Gegensatz zu abgekoppelten Vorab-Diagrammen (§1.2).
> * **Verdiente Autonomie:** Skalierung menschlicher Reviews nach Reversibilität, Schadensradius und Verifikationsreife statt starrer Einheits-Gates (§1.5).
> * **Verständnisschulden (Comprehension Debt):** Verlorenes menschliches Systemverständnis trotz grünen Codes, grüner Tests und aktueller Dokumentation (§2.5).

---

# **Anhang B: Exemplarische Repository-Struktur**

Agentic Architecture schreibt Artefaktrollen vor, keine verbindlichen Dateinamen oder werkzeugspezifischen Ordnerkonventionen (§2.1). Dieses anbieterneutrale Layout in der Versionskontrolle legt hierarchischen lebendigen Kontext, anpassbare agentische Baseline, Domänen-Contracts mit Doppelrolle und deterministische Guardrails gemeinsam ab.

```text
repo-root/
├── ARCHITECTURE.md                 # Knappe Wurzelübersicht: Systemkontext, Bounded-Context-Karte, globale Invarianten
├── AGENTS.md                       # Wurzel-Baseline: globale Konventionen, Workflow- & Guardrail-Regeln
├── docs/
│   ├── adr/
│   │   ├── index.md                # Schlanker ADR-Übersichtsindex (zuerst geladen; volle Records bei Bedarf)
│   │   └── 0014-order-events.md    # Knappes, von Menschen verantwortetes ADR für eine One-Way-Door-Entscheidung
│   └── debt-registry.md            # Sichtbare technische & Verständnisschulden mit QA-Bezug
├── domains/
│   ├── ordering/                   # Bounded Context in Verantwortung eines einzelnen Domänenteams (P4, P6)
│   │   ├── CONTEXT.md              # Domänen-Ubiquitous-Language-Glossar, lokale Invarianten & Agenten-Baseline
│   │   ├── contracts/              # Artefakte mit Doppelrolle: OpenAPI- / AsyncAPI- / Schemadefinitionen
│   │   └── src/                    # Domänenimplementierung (Single-Writer-Eigentum über Ordering-Zustand)
│   └── billing/
│       ├── CONTEXT.md
│       ├── contracts/
│       └── src/
└── tests/
    ├── architecture/               # Deterministische Guardrails: Abhängigkeits-, Schichten- & Single-Writer-Fitness-Functions
    └── contracts/                  # Consumer-Driven-Contract-Prüfung in CI und Merge Queues
```
