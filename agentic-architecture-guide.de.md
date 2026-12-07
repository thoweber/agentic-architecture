# AGENTIC ARCHITECTURE

---

## **Auf einen Blick**

**Agentic Architecture** erweitert *Continuous Architecture* für das Zeitalter der KI-gestützten Softwareentwicklung. Das Rahmenwerk unterscheidet zwei komplementäre Wirkungsbereiche: *Agentic Delivery* – also wie menschliche Teams und autonome Coding-Agenten gemeinsam Software entwerfen, verifizieren und weiterentwickeln – sowie *Agentische Systeme*, in denen autonome Laufzeitagenten direkt innerhalb des Produkts agieren.

Das Modell strukturiert Architekturarbeit über drei Ebenen: *sechs Prinzipien* (*Warum* Entscheidungen getroffen werden), *acht konzeptionelle Pfeiler* (*Welche* Praktiken Teams umsetzen) und *vier Fokusbereiche* (*Wo* diese Praktiken greifen: Domänendaten und Semantik, übergreifende Qualitätsattribute, Einführung neuer Technologien sowie Laufzeitsysteme mit Agenten). Statt als zentrale Freigabeinstanz zu fungieren, agiert die Architektin oder der Architekt als explizit zugewiesene, föderierte Rolle – verantwortlich für die systemweite *konzeptionelle Integrität* im Sinne eines *Servant Leaders* und *Architect-as-a-Service*, während Lieferteams durch eine *anpassbare agentische Baseline* befähigt werden.

Im Alltag verbindet die Praxis *probabilistische Leitlinien* (lebendige Architekturbeschreibungen, Architekturentscheidungen, Domänenglossare und Pläne, die gelesen und interpretiert werden) mit *deterministischen Guardrails* (automatisierte Architekturtests, Contract-Checks und *Fitness Functions* in der Build-Pipeline, die ausgeführt werden und Verstöße blockieren). Sobald sich Konventionen bewähren, überführen Teams stabile Leitlinien gezielt in Guardrails. Bevor überhaupt ein Mensch für ein Review benachrichtigt wird, lösen deterministische Prüfungen und interne Agent-zu-Agent-Review-Schleifen Routinefehler und strukturelles Abdriften – sodass die Tiefe menschlicher Reviews und die *verdiente Autonomie* proportional zu Reversibilität, Schadensradius (Blast Radius) und Verifikationsreife skalieren. Werden Dokumentationspflege und Routineprüfungen an Maschinen delegiert, gewinnen Ingenieurinnen und Ingenieure Raum für Problemdefinition, Domänenmodellierung und wirkungsvolle Trade-offs – und formen kontinuierlich eine stimmige *realisierte Architektur* in Produktion.

---

# **Kapitel 1: Warum Softwarearchitektur im agentischen Zeitalter wichtiger ist als je zuvor**

### **1.1 Der Branchenwandel: Von Continuous Delivery zu agentischer Geschwindigkeit**

Moderne Softwareentwicklung baut auf Continuous Architecture, agiler Auslieferung und DevOps auf. Autonome Coding-Agenten markieren nun den nächsten Wendepunkt: Implementierungszyklen, die früher Wochen dauerten, schrumpfen auf Minuten. Damit verschiebt sich der zentrale Engpass in der Entwicklung weg vom Schreiben von Syntax hin zur Bewahrung systemweiter Kohärenz und eines gemeinsamen menschlichen Verständnisses.

Der Kernauftrag der Softwareentwicklung bleibt unverändert. Stakeholder erwarten weiterhin frühzeitigen, kontinuierlichen Geschäftswert auf ständig vernetzten Systemen, und Software scheitert nach wie vor, wenn zentrale Qualitätsattribute vernachlässigt werden. Verändert haben sich Volumen, Tempo und die probabilistische Natur der Code-Erzeugung. Solange Implementierung ausschließlich im menschlichen Tempo stattfand, konnten informelle Teamgewohnheiten und implizites Wissen fehlende Architekturgrenzen vorübergehend abfedern. Unter agentisch beschleunigter Auslieferung vervielfacht ungesteuerte Code-Generierung strukturellen Drift schneller, als manuelle Inspektion ihn eindämmen könnte.

Dieser Wandel ist kein Plädoyer dafür, Codebasen allein für Maschinen zu optimieren. Ohne klare Grenzen und präzisen Kontext versinken Entwicklerinnen und Entwickler rasch in übergroßen Diffs, spröden Abstraktionen und ständigem Kontextwechsel. Fundierte Architektur schafft wieder kognitiven Spielraum – sie fängt wiederkehrende Strukturprüfungen ab, damit sich Menschen auf Problemdefinition, Domänenmodellierung und zentrale Design-Trade-offs konzentrieren können.

### **1.2 Softwarearchitektur im agentischen Kontext definieren**

Auch in einer agentischen Umgebung behält Softwarearchitektur ihren zeitlosen Zweck: die frühzeitige und kontinuierliche Bereitstellung von Geschäftswert zu ermöglichen und sicherzustellen, dass ein System entscheidende Qualitätsattribute erfüllt – darunter **Evolvierbarkeit (Modifizierbarkeit)**, Sicherheit, Skalierbarkeit, Performance und Resilienz.

Für begriffliche Klarheit müssen zwei Bedeutungen von „agentisch“ getrennt werden, die in der Praxis häufig verschwimmen:

> * **Agentic Delivery:** Der Einsatz autonomer Coding-, Test- und Review-Agenten im gesamten Software-Engineering-Lebenszyklus zum Planen, Generieren, Verifizieren und Weiterentwickeln von Systemen. Die Kapitel 1 bis 8 konzentrieren sich primär auf die Architekturpraxis im Kontext von Agentic Delivery.
> * **Agentische Systeme:** Produktive Softwareprodukte, die Foundation Models und autonome Laufzeitagenten einbetten, welche zur Laufzeit Schlussfolgerungs- und Tool-Aufruf-Schleifen auf Live-Zuständen ausführen. Kapitel 9 bündelt die spezifischen Architekturmuster für solche Laufzeitsysteme.

Über beide Bereiche hinweg wirkt Architektur als zentrale Ingenieursdisziplin und geteilte Kompetenz – nicht bloß als formaler Jobtitel. Ob durch eine dedizierte Architektin oder direkt durch ein Teammitglied ausgeübt, stützt sich wirksame Architekturarbeit auf sechs grundlegende Fähigkeiten:

> * **Design:** Gestaltung sowohl technischer Strukturen als auch der soziotechnischen Arbeitsabläufe, in denen Menschen und Agenten gemeinsam bauen.
> * **Technische Führung:** Klare technische Orientierung geben und das ingenieurwissenschaftliche Urteilsvermögen über Einflussbereiche hinweg stärken.
> * **Stakeholder-Fokus:** Mehrdeutige Geschäftsziele in explizite Rahmenbedingungen übersetzen, Risiken früh sichtbar machen und unterschiedliche Stakeholder abstimmen.
> * **Systemweites Denken:** Über Komponentengrenzen und Ende-zu-Ende-Ausführungsflüsse hinweg argumentieren, statt Module isoliert zu optimieren.
> * **Begleitung über den gesamten Lebenszyklus:** Verantwortung von der ersten Exploration über Build, Test, Deployment und Betrieb bis hin zur Ablösung tragen.
> * **Abwägen von Trade-offs:** Zielkonflikte navigieren, für die es keine einzelne richtige Antwort gibt, und bewusste Kompromisse zwischen Kosten, Geschwindigkeit und Qualitätsattributen treffen.

Was sich im agentischen Zeitalter wandelt, ist das Medium, über das diese Fähigkeiten wirken. Klassische Architektur balancierte sechs miteinander verknüpfte Elemente; sobald Coding-Agenten Implementierungen laufend verändern, verlieren statische Vorab-Artefakte nahezu augenblicklich an Genauigkeit und müssen sich in lebendige, versionierte Äquivalente verwandeln, die kontinuierlich die **realisierte Architektur** in Produktion prägen:

| Traditionelles Architekturelement | Umsetzung in Agentic Architecture |
|---|---|
| **Systemkontext** | Prägnante Systemkontext-Sicht innerhalb der lebendigen textuellen Architekturbeschreibung |
| **Architekturrelevante funktionale Anforderungen** | Just-in-Time-Pläne kombiniert mit Architectural Decision Records (ADRs) für irreversible Weichenstellungen |
| **Treibende Qualitätsattribute** | Messbare Qualitätsattribut-Szenarien, verankert in automatisierten Fitness Functions |
| **Designentscheidungen** | Kompakte ADRs direkt beim Code – von KI entworfen, von Menschen verantwortet |
| **Blueprints** | Lebendige textuelle Architekturbeschreibungen und Struktursichten, synchron zum Code gepflegt |
| **Ausführbarer Code** | Die realisierte Architektur in Produktion, kontinuierlich abgesichert durch deterministische Guardrails |

### **1.3 Aktuelle Herausforderungen in der Architekturpraxis**

Agentic Coding erfindet keine völlig neuen Fehlermuster; es verstärkt bestehende Schwächen und bringt zugleich neue Formen strukturellen Risikos hervor:

> * **„Vibe Architecting“ und implizite Entscheidungen:** Coding-Agenten wählen Bibliotheken, führen modulübergreifende Kopplungen ein und verändern Datenflüsse in Sekunden. Ohne explizite Grenzen entstehen folgenreiche Architekturentscheidungen implizit in flüchtigen Prompt-Sitzungen – unbegutachtet, undokumentiert und für den Rest der Organisation unsichtbar.
> * **Beschleunigte technische Schulden und Kontextverfall:** Agenten sind stark in lokaler Optimierung. Bei unscharfen Domänengrenzen dupliziert ein Agent Geschäftslogik, umgeht saubere Schnittstellen oder konstruiert überkomplexe Abstraktionen für eine einzelne Aufgabe – und untergräbt die systemweite **konzeptionelle Integrität** rapide. Gleichzeitig verschlechtern veraltete Architekturdokumente sowohl das menschliche Onboarding als auch das Modellverhalten, indem sie widersprüchliche Annahmen in Kontextfenster einspeisen.
> * **Engpässe beim menschlichen Review:** Zeilenweise Code-Inspektion und periodische Architecture Review Boards halten mit parallelen Strömen generierter Änderungen nicht Schritt. Jedes rohe Diff manuell zu prüfen bremst die Auslieferung; übergroße Diffs aus Ermüdung durchzuwinken lässt subtile Fehler und Sicherheitslücken direkt in die Produktion gelangen.
> * **Elfenbeinturm-Gatekeeping und Technologiefixierung:** Organisatorische Reibung entsteht immer dort, wo Governance fernab der Auslieferung operiert. Wer sich ohne Geschäftskontext auf Technologieentscheidungen versteift oder signalarme Freigabezeremonien erzwingt, die nur Verzögerung bringen, ohne Review-Qualität zu erhöhen oder echtes Risiko zu senken, provoziert Teams und ihre Agenten dazu, Architektur vollständig zu umgehen.

### **1.4 Das Konzept von Agentic Architecture**

Agentic Architecture ist ein konzeptionelles Rahmenwerk und Denkmodell – bewusst entkoppelt von konkreten Foundation Models, Agent-Harnesses oder Verifikationsbibliotheken. So wie Continuous Architecture die Lücke zwischen ungesteuertem Emergent Design und mehrjährigen Enterprise-Blueprints schloss, schlägt Agentic Architecture die Brücke zwischen ungesteuertem „Vibe Coding“ und starren, spezifikationslastigen Wasserfällen. Das Rahmenwerk schreibt keine Liefermethode vor – es funktioniert mit Scrum, Kanban, SAFe oder ganz ohne Rahmenmethode. Vorausgesetzt wird lediglich ein Satz befähigender Praktiken: konsequente Versionskontrolle, Continuous Integration mit automatisierter Verifikation sowie häufige, kleine Releases. Wo diese fehlen, ist ihr Aufbau der erste Architekturschritt.

Im Zentrum steht **lebendiger Kontext**: eine prägnante textuelle Architekturbeschreibung, explizite Domänenglossare und Verträge (Contracts), ein aktives Log aus ADRs sowie ein **Technical-Debt-Register**, die gemeinsam mit dem Code in der Versionskontrolle liegen. Teams nutzen KI, um diese Artefakte im selben Änderungssatz wie den Implementierungscode aktuell zu halten – und schaffen so für Menschen wie Coding-Agenten eine verlässliche, geteilte Wissensbasis.

Damit Teams diese Disziplin reibungslos übernehmen können, stellt die Architekturrolle eine **anpassbare agentische Baseline** bereit: ein schlankes, im Repository verankertes Starterpaket, mit dem ein Team vom ersten Tag an sicher und produktiv mit Coding-Agenten arbeiten kann – bestehend aus Agenten-Instruktionsdateien, Coding- und Architekturkonventionen, Vorlagen und Scaffolding, Standard-Guardrail-Konfigurationen sowie Voreinstellungen für Qualitätsattribute.[^baseline-note] Als Service bereitgestellt, wird diese Baseline vom jeweiligen Lieferteam innerhalb seiner **Bounded Contexts** verantwortet und angepasst und entwickelt sich kontinuierlich weiter, indem lokale Verbesserungen in den gemeinsamen Baukasten zurückfließen.

[^baseline-note]: Vergleichbar im Grundgedanken mit dem *Architectural Runway* aus SAFe oder *Golden Paths* im Platform Engineering, unterscheidet sich eine anpassbare agentische Baseline durch Eigentümerschaft und Medium: Sie liegt direkt im Repository des Teams als agentenlesbarer Kontext und ausführbare Guardrail-Voreinstellung, die das Lieferteam selbst pflegt und anpasst.

Das Rahmenwerk verbindet Absicht und Umsetzung über drei Ebenen: **Prinzipien** (*Warum*), **Pfeiler** (*Was*) und **Fokusbereiche** (*Wo*).

#### **Die sechs Prinzipien von Agentic Architecture (Warum)**

Die Anpassung der sechs Prinzipien aus Continuous Architecture legt die leitenden Überzeugungen und Abwägungen für KI-gestütztes Engineering fest:

> 1. **P1 – Lebendige Architektur:** Geteiltes Verständnis ist nur so lange wertvoll, wie es zur realisierten Architektur passt – deshalb muss sich Architekturkontext kontinuierlich mit dem Code weiterentwickeln, und strukturelle Schulden müssen sichtbar bleiben. *(Adaptiert von Prinzip 1: Architect products.)*
> 2. **P2 – Qualitätsattribute zuerst:** Da Agenten die funktionale Umsetzung drastisch beschleunigen, konzentriert sich architektonisches Urteil auf übergreifende Qualitätsattribute und explizite Grenzen statt auf Routinesyntax. *(Adaptiert von Prinzip 2: Focus on quality attributes.)*
> 3. **P3 – Just-in-Time-Entscheidungen:** Triff reversible Entscheidungen schnell und irreversible genau rechtzeitig – mit KI als Sparringspartner unmittelbar vor verbindlichen One-Way-Doors. *(Adaptiert von Prinzip 3: Delay design decisions until necessary.)*
> 4. **P4 – Power of Small:** Kleine, lose gekoppelte Bounded Contexts – gepaart mit kleinen Aufgaben und kleinen Änderungen – begrenzen den Schadensradius, fokussieren den Agentenkontext und bewahren menschliche Nachvollziehbarkeit. *(Adaptiert von Prinzip 4: Leverage the „power of small“.)*
> 5. **P5 – Vollständiger agentischer Lebenszyklus:** Architekturverantwortung umfasst den gesamten Lebenszyklus – wie Menschen und Agenten planen, generieren, verifizieren, ausrollen, betreiben und Produktionserkenntnisse wieder ins Design einspeisen. *(Adaptiert von Prinzip 5: Architect for build, test, deploy, and operate.)*
> 6. **P6 – Teams spiegeln Domänen:** Soziotechnische Lieferteams und ihre Agenten-Workflows richten sich an Domänengrenzen aus, damit kohärente Kontexte ohne Abstimmungsengpässe zwischen Teams wachsen können. *(Adaptiert von Prinzip 6: Model teams after system design.)*

#### **Die acht konzeptionellen Pfeiler (Was)**

Acht werkzeugneutrale, überprüfbare Praktiken übersetzen die Prinzipien in die tägliche Entwicklungsarbeit:

> 1. **Architektur gemeinsam mit dem Code weiterentwickeln:** Halte die textuelle Architekturbeschreibung und ADRs im Repository und aktualisiere sie in derselben Änderung wie den Code.
> 2. **Teams und Agenten mit passgenauer Planung unterstützen:** Stimme betroffene Grenzen, Contracts und Qualitätsanforderungen just in time vor nicht-trivialen Änderungen ab – ohne schwergewichtige Vorab-Zeremonien.
> 3. **Eine anpassbare agentische Baseline bereitstellen:** Etabliere und entwickle in jedem Bounded Context eine teameigene anpassbare agentische Baseline, damit Coding-Agenten mit soliden Konventionen und Guardrail-Standards starten.
> 4. **Grenzen mit automatisierten Guardrails durchsetzen:** Formuliere Abhängigkeitsregeln, Contracts und **Fitness Functions** als deterministische Prüfungen, die bei jeder Änderung laufen, Verstöße sofort abfangen und Agenten vor dem Review zur Selbstkorrektur bringen. Beginne mit wenigen wirkungsvollen Checks und baue sie aus, indem stabile Leitlinien in Guardrails überführt werden.
> 5. **KI-Sparring bei irreversiblen Entscheidungen einsetzen:** Nutze KI vor jeder One-Way-Door-Entscheidung, um Annahmen zu hinterfragen, versteckte Kopplungen aufzudecken und Trade-offs zu bewerten – und halte das Ergebnis in einem von Menschen verantworteten ADR fest.
> 6. **Dokumentation und Schulden mithilfe von KI aktuell halten:** Delegiere Routineaktualisierungen von Architektursichten, ADRs und dem Technical-Debt-Register an KI – verifiziert über dieselbe Review-Pipeline wie Code.
> 7. **Autonomie in internen Agenten-Reviews und Feedbackschleifen verankern:** Lasse deterministische Prüfungen und interne Agent-zu-Agent-Review-Schleifen laufen, bevor Menschen benachrichtigt werden, und schließe den Kreis durch Produktionstelemetrie.
> 8. **Sauber abgegrenzte Domänen für Teams und Agenten gestalten:** Schneide Software und Teamverantwortung entlang klarer Bounded Contexts und expliziter Domänen-Contracts, damit Entwicklerinnen, Entwickler und parallele Coding-Agenten innerhalb klarer kognitiver und kontextueller Grenzen arbeiten.

#### **Zuordnung von Prinzipien, Pfeilern und wesentlichen Aktivitäten**

| Prinzip (*Warum*) | Unterstützende Pfeiler (*Was*) | Wesentliche Aktivität in Kapitel 2 |
|---|---|---|
| **P1 – Lebendige Architektur** | ① Architektur gemeinsam mit dem Code weiterentwickeln<br>⑥ Dokumentation und Schulden mithilfe von KI aktuell halten | §2.1 Lebendige Artefakte<br>§2.5 Technische & Verständnisschulden |
| **P2 – Qualitätsattribute zuerst** | ③ Eine anpassbare agentische Baseline bereitstellen<br>④ Grenzen mit automatisierten Guardrails durchsetzen | §2.3 Qualitätsattribute & Baselines |
| **P3 – Just-in-Time-Entscheidungen** | ② Teams und Agenten mit passgenauer Planung unterstützen<br>⑤ KI-Sparring bei irreversiblen Entscheidungen einsetzen | §2.2 Architekturentscheidungen mit KI vorantreiben |
| **P4 – Power of Small** | ⑧ Sauber abgegrenzte Domänen für Teams und Agenten gestalten | §2.4 Soziotechnische Grenzen & Brownfield-Einzäunung |
| **P5 – Vollständiger agentischer Lebenszyklus** | ④ Grenzen mit automatisierten Guardrails durchsetzen<br>⑦ Autonomie in internen Agenten-Reviews und Feedbackschleifen verankern | §2.6 Feedbackschleifen, interne Reviews & Guardrails |
| **P6 – Teams spiegeln Domänen** | ⑧ Sauber abgegrenzte Domänen für Teams und Agenten gestalten | §2.4 Soziotechnische Grenzen & Brownfield-Einzäunung |

#### **Die vier Fokusbereiche (Wo)**

Die Kapitel 3 bis 9 wenden diese Prinzipien und Pfeiler auf vier architektonische Fokusbereiche an:

> * **Domänenverantwortete Daten und geteilte Semantik** (Kapitel 3)
> * **Übergreifende Qualitätsattribute** – Evolvierbarkeit, Sicherheit, Skalierbarkeit, Performance und Resilienz (Kapitel 4–7, wobei Evolvierbarkeit alle strukturellen Nähte durchzieht)
> * **Architekturgeführte Technologieeinführung** (Kapitel 8)
> * **Architektur agentischer Systeme** – Steuerung autonomer Laufzeitagenten im Produkt (Kapitel 9)

### **1.5 Governance und Betriebsdynamiken**

Agentic Architecture vermeidet sowohl zentrale Engpässe als auch unkoordinierte Zersplitterung, indem es systemweite Gesamtverantwortung von der täglichen Umsetzung in den Domänen trennt.

„Die Architektin“ bzw. „der Architekt“ bezeichnet eine Rolle, keinen zwingenden Stellen- oder Karrieretitel. In einem einzelnen Team kann sie von einer erfahrenen Entwicklerin parallel zur Feature-Arbeit wahrgenommen werden; in größeren Organisationen von dedizierten Architektinnen, einem kleinen Architekturteam oder einer Community of Practice. Entscheidend ist, dass die Verantwortung für systemweite konzeptionelle Integrität explizit zugewiesen ist – niemals bloß stillschweigend angenommen – und alle übrigen Teammitglieder Architektur innerhalb ihrer Grenzen aktiv mittragen. Mit wachsender Organisation skaliert die Rolle föderiert: Domänen- oder Teamarchitekten verantworten ihre jeweiligen Bounded Contexts, während eine schlanke übergreifende Rolle die gemeinsame anpassbare agentische Baseline, domänenübergreifende Contracts und systemweite Qualitätsattribute hütet. Auf jeder Ebene verantwortet die Architekturrolle den Architekturprozess, definiert knappe übergreifende Leitlinien und wirkt als **Servant Leader** und **Architect-as-a-Service** statt als verpflichtende Genehmigungsinstanz.

Drei Betriebsdynamiken steuern die tägliche Zusammenarbeit zwischen Menschen und autonomen Agenten:

> * **Probabilistische Leitlinien gepaart mit deterministischen Guardrails:** **Probabilistische Leitlinien** werden von Agenten und Menschen *gelesen und interpretiert* und prägen, *wie* man sich einem Problem nähert. Sie können übersehen oder fehlinterpretiert werden. **Deterministische Guardrails** werden *ausgeführt und blockieren*: Sie entscheiden mit immer gleichem Ergebnis, *was* ausgeliefert werden darf. Viele Artefakte übernehmen beide Rollen: Ein OpenAPI-Contract leitet die Implementierung des Agenten an und speist zugleich den Contract-Test, der einen Verstoß abweist. Reife Teams **überführen** wichtige Leitlinien gezielt in Guardrails, sobald sie stabil sind (*„Was wichtig ist und geprüft werden kann, wird zu einem automatisierten Check“*):
>   * *Leitlinien:* lebendige textuelle Architekturbeschreibung, ADRs, Agenten-Instruktionsdateien und Konventionen, Just-in-Time-Pläne sowie das Glossar der **Ubiquitous Language**.
>   * *Guardrails:* Fitness Functions, Architektur- und Abhängigkeitstests, Contract-Tests, Schemavalidierung, Sicherheits- und Lizenz-Scans sowie Quality Gates in der Pipeline.
>   * *Artefakte mit Doppelrolle:* Schnittstellen-Contracts, versionierte Schemata und typisierte Domänenmodelle.
> * **Menschliches Review mit hohem Signalanteil, verdiente Autonomie:** Menschliche Aufmerksamkeit ist die knappste Ressource in Agentic Delivery. Deterministische Guardrails und interne Agenten-Review-Schleifen (§2.6) bereiten jede Änderung so weit auf, bis nur noch Fragen übrig bleiben, die echtes Urteilsvermögen erfordern – begleitet von einer knappen Zusammenfassung zu Absicht, berührten Entscheidungen, Risiko und offenen Punkten. Wie tief ein Mensch noch prüfen muss, ist ein bewusstes „Es kommt darauf an“, bestimmt durch drei Faktoren: **Reversibilität** (`P3 – Just-in-Time-Entscheidungen`), **Schadensradius** (Blast Radius) und **Verifikationsreife** der Codebasis. Risikoarme Änderungen in einer gut abgesicherten Domäne dürfen bei grünem Pipeline-Status direkt gemergt werden; **One-Way-Doors** – Identitäts- und Zugriffsrichtlinien, öffentliche Contracts, Schemamigrationen, irreversible Aktionen – erfordern ein sorgfältiges, gegebenenfalls mehrköpfiges Review. Werden mehr Leitlinien in deterministische Guardrails überführt, steigt die Verifikationsreife unmittelbar und erweitert die **verdiente Autonomie**. Autonomie wird durch Nachweise verdient, nicht pauschal gewährt, und bei wachsender Testreife oder nach Vorfällen neu kalibriert. Zeremonien ohne Signalgewinn werden abgeschafft.
>
>   | Review-Faktor | Gering → leichtes oder kein menschliches Review | Hoch → tiefes menschliches Review |
>   |---|---|---|
>   | Reversibilität (`P3 – Just-in-Time-Entscheidungen`) | **Two-Way-Door** (leicht rückbaubar oder refaktorierbar) | One-Way-Door (kostspielige oder irreversible Festlegung) |
>   | Schadensradius (Blast Radius) | Auf einen einzelnen Bounded Context begrenzt | Domänenübergreifend, externer Contract oder sicherheitskritisch |
>   | Verifikationsreife | Starke Fitness Functions, Contract-Checks und Tests | Dünne, veraltete oder unzuverlässige Testabdeckung |
>
> * **Klare Grenzen statt Mikromanagement:** Architektinnen und Architekten entwerfen Grenzen, statt Implementierungsdetails zu mikromanagen. Scharf geschnittene Bounded Contexts, explizite Contracts und messbare Qualitätsschwellen geben Teams wie Coding-Agenten großen Spielraum innerhalb einer Domäne und schützen gleichzeitig das Gesamtsystem vor ungewollter Kopplung.

---

# **Kapitel 2: Agentic Architecture in der Praxis: Wesentliche Aktivitäten**

### **2.1 Die Architekturrolle ausfüllen und lebendige Artefakte pflegen**

Um dem in §1.3 beschriebenen Kontextverfall und der Elfenbeinturm-Reibung entgegenzuwirken, konzentriert sich die tägliche Architekturarbeit darauf, Lieferteams zu befähigen und den geteilten Kontext synchron zur realisierten Architektur zu halten (`P1 – Lebendige Architektur`).

Im Alltag umfasst die Rolle des Architect-as-a-Service (§1.5) vier konkrete Aufgaben: die gemeinsame anpassbare agentische Baseline anhand von Team-Feedback weiterentwickeln, domänenübergreifende Contracts und systemweite Invarianten hüten, strukturierte Trade-off-Gespräche bei One-Way-Doors moderieren und Entwicklerinnen wie Entwickler coachen, damit architektonische Urteilskraft in jedem Lieferteam wächst.

Lebendiger Kontext ersetzt schwergewichtige Vorab-Blueprints durch einen schlanken Satz im Repository gepflegter Artefakte (in Anhang B konkret illustriert, hier bewusst werkzeugneutral gehalten): eine Systemkontext-Sicht, zentrale Struktursichten, ein ADR-Log, ein Domänenglossar sowie die Agenten-Instruktionen und Konventionen der Team-Baseline. Damit diese Artefakte auch beim Wachstum einer Codebasis wirksam bleiben, braucht es zwei Disziplinen:

> * **Progressive Disclosure durch hierarchischen Kontext:** Selbst bei sehr großen Modell-Kontextfenstern verschlechtert das Laden sämtlicher Architekturdokumente und historischen Protokolle in jede Agentensitzung die Schlussfolgerungsqualität, erhöht die Latenz und verschwendet Tokens. Teams strukturieren lebendigen Kontext hierarchisch: Eine knappe Systemübersicht auf oberster Ebene bildet Bounded Contexts, globale Invarianten und Verweise ab; domänenspezifischer Kontext innerhalb jedes Bounded Contexts hält lokale Ubiquitous Language, eigene Contracts und lokale Regeln bereit; und historische ADRs oder Schuldeneinträge sind prägnant indexiert, sodass Menschen und Agenten vollständige Datensätze erst bei Bedarf laden, wenn eine betroffene Grenze berührt wird.
> * **KI-gepflegte Dokumentation wie Code prüfen:** Teams delegieren Routineaktualisierungen an KI, damit Architektursichten und ADRs im selben Änderungssatz wie Codeanpassungen gepflegt werden. Da ein fehlerhaftes KI-Dokumentations-Update jede nachfolgende Agentensitzung still in die Irre führt – eine selbst verursachte Form von Context Poisoning (§4.2) –, durchlaufen Dokumentations-Diffs exakt dieselben automatisierten Checks und denselben Review-Funnel (§2.6) wie Anwendungscode.

### **2.2 Architekturentscheidungen mit KI vorantreiben**

Um den impliziten „Vibe Architecting“-Entscheidungen aus §1.3 entgegenzuwirken, behandeln Teams explizite Architekturentscheidungen – bewusste Festlegungen zu Trade-offs zwischen konkurrierenden Qualitätsattributen – als kleinste Arbeitseinheit der Architektur.

Nach `P3 – Just-in-Time-Entscheidungen` trennen Teams schnelle, umkehrbare Weichenstellungen von folgenreichen Festlegungen:

> * **Two-Way-Doors vs. One-Way-Doors:** Da Coding-Agenten lokale Code-Erzeugung und Refactorings günstig machen, werden reversible Two-Way-Doors (interne Klassenstrukturen, lokale Hilfsfunktionen, räumlich begrenzte Umbauten innerhalb eines Bounded Contexts) zügig getroffen und bei neuem Wissen ohne bürokratischen Ballast revidiert. Irreversible oder teure One-Way-Doors – Domänendatenmodelle, öffentliche API- und Event-Contracts, Persistenztechnologien, übergreifende Sicherheits- und Vertrauensgrenzen – lösen dagegen eine bewusste Just-in-Time-Planung, ein KI-Entscheidungssparring und ein dokumentiertes ADR unmittelbar vor der Festlegung aus.
> * **KI-Sparring und menschliche Verantwortung:** Bevor ein One-Way-Door geschlossen wird, nutzen Ingenieurinnen und Ingenieure KI als kritischen Sparringspartner, um Alternativen zu durchdenken, versteckte Kopplungen aufzudecken, Annahmen zu prüfen und Optionen gegen treibende Qualitätsattribute zu testen. Wesentliche Entscheidungen landen in knappen ADRs mit Kontext, Rahmenbedingungen, geprüften Alternativen, akzeptierten Trade-offs, Auswirkungen auf Qualitätsattribute, verantwortlicher Person und Zeitstempel. KI entwirft und verlinkt Kandidaten-ADRs aus Planungssitzungen oder Diffs, während die ausdrückliche menschliche Freigabe klare Verantwortung sichert.
> * **Kontinuierlicher Fluss statt signalarmer Stapelprüfung:** Statt Entscheidungen für periodische Review-Board-Termine aufzustauen, die Verzögerung ohne Kontext erzeugen, steuern Teams Architekturentscheidungen als sichtbaren, kontinuierlichen Arbeitsfluss parallel zur Feature-Auslieferung – und lassen KI warnen, sobald eine vorgeschlagene Codeänderung einem aktiven ADR widerspricht.

### **2.3 Fokus auf Qualitätsattribute und anpassbare Baselines**

Um vagen, nicht überprüfbaren Anforderungen entgegenzuwirken, die Agenten zu lokalen Abkürzungen verleiten (§1.3), übersetzen Teams treibende Qualitätsattribute in konkrete Vorgaben (`P2 – Qualitätsattribute zuerst`).

Neben den operativen Laufzeitattributen – Sicherheit, Skalierbarkeit, Performance und Resilienz – rückt Agentic Architecture Evolvierbarkeit (Modifizierbarkeit) sowie **Kosten- und Ressourceneffizienz (FinOps)** in den Vordergrund. Während die Kapitel 4 bis 7 die operativen Laufzeitattribute einzeln vertiefen, bildet Evolvierbarkeit den verbindenden strukturellen roten Faden durch die Fitness Functions dieses Kapitels, die Contract-Evolution in Kapitel 3 und die austauschbaren Technologieadapter in Kapitel 8.

Teams machen Qualitätsattribute über drei verknüpfte Praktiken handhabbar:

> * **Messbare Qualitätsattribut-Szenarien:** Treibende Anforderungen werden als testbare **Qualitätsattribut-Szenarien** mit drei Elementen formuliert: einem **Stimulus** (das Ereignis oder die Bedingung, die auf das System trifft), einer **Reaktion** (das geforderte beobachtbare Verhalten) und einer **Messgröße** (der quantifizierbare Schwellenwert für Erfolg – einschließlich FinOps-Obergrenzen für CI-/Token-Kosten in der Delivery-Schleife oder Laufzeitkosten pro Transaktion). Die Priorisierung der wenigen architekturprägenden Szenarien – häufig über Utility Trees – hält den Fokus auf jenen Trade-offs, die Systemgrenzen wirklich formen.
> * **Trade-off-bewusste Architekturtaktiken:** Priorisierte Szenarien werden mithilfe bewährter **Architekturtaktiken** erfüllt – gezielter Designmechanismen zur Steuerung eines bestimmten Qualitätsverhaltens –, wobei Nebenwirkungen auf andere Attribute explizit abgewogen werden, etwa höhere Latenz und Kosten durch stärkere Verschlüsselung oder synchrone Validierung.
> * **Qualitätsschwellen in die Baseline kodieren:** Teams übertragen priorisierte Szenarien und gewählte Taktiken direkt in ihre anpassbare agentische Baseline (§1.4), sodass Coding-Agenten Ziel-Timeouts, Sicherheitsstandards und Ressourcenbudgets automatisch einhalten, während domänenspezifische Schnittstellen-Contracts im jeweiligen Bounded Context bleiben (§2.4).

### **2.4 Soziotechnische Grenzen gestalten und Brownfield-Systeme einzäunen**

Um modulübergreifender Kopplung und Kontextüberladung entgegenzuwirken (§1.3), bringen Teams Softwaregrenzen, Teamtopologien und Ausführungsbereiche von Agenten zur Deckung (`P4 – Power of Small`, `P6 – Teams spiegeln Domänen`).

In Agentic Delivery fungieren soziotechnische Teamgrenzen zugleich als Kontextgrenzen für Agenten. Ein System in kleine Bounded Contexts zu schneiden – von denen jeder eigenen Code, eigene Daten, Domänen-Contracts und lokalen Kontext besitzt –, bringt drei sich gegenseitig verstärkende Vorteile: Es begrenzt den Schadensradius probabilistischer Programmierfehler, hält den Kontext klein genug für präzises Agenten-Reasoning und hält Module so überschaubar, dass sie in das menschliche Arbeitsgedächtnis passen.

Die Koordination parallel arbeitender Coding-Agenten über diese Grenzen hinweg stützt sich auf zwei soziotechnische Gewohnheiten im Sinne von `P4 – Power of Small` (ergänzt um Merge-Queue-Prüfungen in §5.4):

> * **Contract-first Branching:** Berührt ein Vorhaben mehrere Bounded Contexts, einigen sich Teams vorab auf die geänderte Schnittstellen- oder Schemadefinition – eine grenzüberschreitende Festlegung – und committen sie, *bevor* parallele Implementierungsagenten auf Produzenten- und Konsumentenseite gestartet werden.
> * **Bewusste Work-in-Progress-(WIP-)Disziplin:** Agentische Geschwindigkeit verlagert den Engpass in Richtung Integration und menschliches Verstehen. Kleine Aufgaben, kleine Diffs und begrenzte gleichzeitige WIP-Bestände stellen sicher, dass paralleler Agenten-Output niemals schneller wächst, als das Team ihn verifizieren und durchdringen kann.

#### **Brownfield-Einführung: „Erst einzäunen, dann freigeben“**

Die wenigsten Unternehmen starten auf der grünen Wiese; meist treffen Coding-Agenten auf gewachsene Monolithen voller undokumentierter Kopplungen, deren Anti-Patterns Agenten bereitwillig kopieren. Teams modernisieren Bestandssysteme sicher über ein dreistufiges Muster:

> 1. **KI als Archäologin (erst erfassen, dann umbauen):** Bevor Strukturen verändert werden, kartiert KI reale Code- und Datenabhängigkeiten, überführt implizite Invarianten in eine erste textuelle Architekturbeschreibung und erzeugt Charakterisierungstests, die das bestehende Verhalten absichern.
> 2. **Ratchet-Guardrails („Blutung stoppen“):** Führe deterministische Architektur- und Abhängigkeitstests ein, die eine explizite Ausnahmeliste bestehender Altverstöße einfrieren. Diese Sperrklinke (Ratchet) erlaubt den schrittweisen Abbau alter Kopplungen und blockiert konsequent jede *neue* Grenzverletzung.
> 3. **Erst einzäunen, dann freigeben:** Schotte eine gezielte Nahtstelle hinter einem expliziten Domänen-Contract und einer lokalen anpassbaren agentischen Baseline ab (ein agentischer Strangler Fig), bevor Agenten dort mehr Autonomie erhalten – passgenau zur verdienten Autonomie aus §1.5, bei der geringe Verifikationsreife im Altbestand zunächst enge menschliche Aufsicht verlangt.

### **2.5 Technische Schulden und Verständnisschulden bei agentischem Tempo managen**

Um der raschen Anhäufung von Abkürzungen und Kontextverfall entgegenzuwirken (§1.3), machen Teams strukturelle Verbindlichkeiten laufend sichtbar (`P1 – Lebendige Architektur`). Technische Schulden beschreiben die Lücke zwischen der aktuellen realisierten Architektur und jener Struktur, die künftige Änderungen reibungsarm trägt. Unter Agentic Delivery entstehen Schulden in fünf Dimensionen:

> * **Code-Schulden:** Lokale Duplikation, verworrene Logik und suboptimale Konstrukte innerhalb einer einzelnen Komponente.
> * **Architekturschulden:** Komponentenübergreifende Kopplung, erodierte Bounded Contexts und umgangene Abstraktionen – einmal verfestigt, am teuersten zu beheben.
> * **Produktionsinfrastruktur-Schulden:** Fragile Pipelines, manuelle Release-Schritte und blinde Flecken im Monitoring, die Verifikation und Wiederherstellung ausbremsen.
> * **Kontext- und Prompt-Schulden:** Veraltete Architektursichten, widersprüchliche ADRs und aufgeblähte Agenten-Instruktionen, die das Modellverhalten verschlechtern.
> * **Verständnisschulden (Comprehension Debt):** Kognitive Entfremdung, bei der Code, automatisierte Tests und selbst KI-gepflegte Dokumentation sauber und grün bleiben, jedoch kein Mensch im Team mehr ein zutreffendes mentales Modell davon besitzt, wie das System tatsächlich funktioniert – was bei neuartigen Produktionsausfällen oder tiefgreifenden Architekturwechseln blind macht.

Ungebremst treibt schnelle Code-Generierung das System auf eine **Technical-Debt-Singularität** zu, an der die gesamte Entwicklungskapazität nur noch für das Umschiffen spröder Abstraktionen und fehlenden Systemverständnisses draufgeht. Verständnisschulden beugen Teams gezielt durch `P4 – Power of Small` und WIP-Disziplin (§2.4), aktives menschliches Sparring bei One-Way-Door-ADRs (§2.2), fokussierte Reviews an strukturellen Nähten (§1.5) sowie regelmäßige Architektur- und Postmortem-Walkthroughs (§7.3) vor. Über alle fünf Dimensionen hinweg pflegen Teams ein gemeinsames Technical-Debt-Register, das jeden Punkt mit betroffenen Qualitätsattributen, Geschäftsrisiko und Abbauplan verknüpft – unterstützt durch KI, die Diffs, Abhängigkeitsgraphen und Dokumentationsdrift scannt, sodass Schuldenabbau transparent neben der Feature-Auslieferung eingeplant wird.

### **2.6 Kontinuierliche Feedbackschleifen, interne Agenten-Reviews und Guardrails**

Um den menschlichen Review-Engpässen aus §1.3 zu begegnen, wird jede Architekturentscheidung fortlaufend gegen die realisierte Architektur validiert (`P5 – Vollständiger agentischer Lebenszyklus`) – über einen vierschrittigen Regelkreis: **Messwerte erfassen** aus Pipelines und Produktion, Ergebnisse gemeinsam gegen Qualitätsattribut-Szenarien (§2.3) **bewerten**, Anpassungen **einplanen** und strukturelle Verfeinerungen **umsetzen**.

Die Betriebsdynamiken aus §1.5 greifen in der Delivery-Pipeline über drei verbundene Mechanismen:

> * **Mehrstufige deterministische Guardrail-Ausführung:** Schnelle Strukturprüfungen – Linting, Typprüfung, Abhängigkeits- und Schichten-Fitness-Functions sowie Schemavalidierung – laufen lokal oder vor dem Commit, sodass Coding-Agenten in Sekunden eindeutige Fehlersignale erhalten und sich selbst korrigieren. Umfassende Contract-Suiten, Sicherheits- und Lizenz-Scans sowie Integrationstests laufen in CI und Pre-Merge-Queues.
> * **Interne Agent-zu-Agent-Review-Schleifen vor dem menschlichen Review:** Deterministische Werkzeuge können nicht jede Architekturfrage prüfen – etwa ob Geschäftslogik in einen Adapter gesickert ist, ob eine Umsetzung dem Geist eines ADR folgt oder ob Benennungen die Ubiquitous Language verzerren. Bevor ein Mensch überhaupt benachrichtigt wird, prüfen unabhängige Reviewer-Agenten die Änderung in einer automatisierten Innenschleife gegen lebendigen Kontext, ADRs und Qualitätskriterien und spielen Befunde direkt an den Coding-Agenten zurück. Menschen werden erst einbezogen, wenn deterministische Guardrails und interne Agenten-Reviews bestanden sind (oder wenn Agenten einen ungelösten Zielkonflikt eskalieren), und erhalten so das in §1.5 definierte Review mit hohem Signalanteil.
> * **Produktionstelemetrie schließt den Kreis:** Laufende Betriebsdaten – Latenz, Durchsatz, Fehlerbudgets, Ressourcen- und Kostenmetriken – fließen als reale Evidenz in kommende Architekturentscheidungen zurück.

```mermaid
flowchart LR
  A["Änderung durch Coding-Agent"] --> B["Deterministische Guardrails: Build, Tests, Fitness Functions, Contracts, Security-Scans"]
  B --> C["Interne Reviewer-Agenten: ADR-Treue, Ubiquitous Language, Architekturdrift"]
  C --> D["Risikoproportionales Human Review: Urteil bei Trade-offs & One-Way-Doors"]
  B -. "blockiert: Agent korrigiert" .-> A
  C -. "Befund: Korrektur in Innenschleife" .-> A
```

#### **Architekturgesundheit statt Schein-Geschwindigkeit messen**

Eine Agentic-Architecture-Praxis an reinen Volumenkennzahlen zu messen – etwa generierten Codezeilen oder geöffneten Pull Requests pro Woche –, ist ein Anti-Pattern, das Aufblähung, Zersplitterung und Verständnisschulden belohnt. Teams verfolgen stattdessen ergebnisorientierte Gesundheitsindikatoren:

> * **Change-Failure- und Rollback-Rate:** Ob beschleunigte Auslieferung die Produktionsstabilität wahrt.
> * **Selbstkorrekturrate in der Innenschleife vs. durchgerutschte Defekte:** Wie wirksam Guardrails und interne Reviewer-Agenten Grenz- oder Contract-Verstöße abfangen, bevor Menschen oder die Produktion betroffen sind.
> * **Review-Durchlaufzeit und Diff-Größe (`P4 – Power of Small`):** Ob Änderungen klein, verständlich und schnell prüfbar bleiben.
> * **Trend domänenübergreifender Kopplung:** Entwicklung von Abhängigkeitsverstößen und eingefrorenen Altlasten (§2.4) über die Zeit.
> * **Aktualität des lebendigen Kontexts:** Übereinstimmung zwischen aktivem Code, Architektursichten und ADRs.

---

# **Kapitel 3: Daten, Semantik und Grenzen**

### **3.1 Daten als gemeinsame Bedeutung und maschinenlesbarer Kontext**

Anwendungen und Implementierungs-Frameworks wechseln regelmäßig, während Unternehmensdaten über Systemgenerationen hinweg bestehen bleiben und an Wert gewinnen. Weil Coding-Agenten das Innenleben einzelner Services rasch neu erzeugen können (`P4 – Power of Small`), werden Domänenmodellierung und semantische Präzision zu entscheidenden Architekturfähigkeiten: Sauberer interner Code rettet kein System, das auf mehrdeutiger Datensemantik aufbaut.

Rohdaten – unstrukturierte Bits und Bytes – gewinnen erst Wert, wenn sie über die **DIKW-Hierarchie** zu strukturierten **Informationen**, handlungsleitendem **Wissen** und systemischer **Weisheit** aufsteigen. Ohne explizite Domänensemantik verleiten überladene Entitätsnamen und mehrdeutige Felder sowohl Menschen als auch Coding-Agenten zu Fehlinterpretationen fachlicher Absichten und zu stiller domänenübergreifender Kopplung.

**Domain-Driven Design (DDD)** begegnet diesem Risiko, indem jeder Bounded Context (§2.4) an einer expliziten Ubiquitous Language ausgerichtet wird, die Fachexpertinnen, Entwickler und Coding-Agenten teilen. Werden Domänenglossare, typisierte Schemata und Invariantenregeln direkt in der Versionskontrolle abgelegt, verwandelt sich implizites Domänenwissen in maschinenlesbaren lebendigen Kontext (`P1 – Lebendige Architektur`) – sodass Coding-Agenten fachliche Invarianten bei Umsetzung und Refactoring wahren.

### **3.2 Polyglotte Datenhaltung und Interaktionsparadigmen**

Moderne verteilte Systeme passen selten in ein einziges Speicher- oder Transportmodell. Die Wahl, wie Daten persistiert, gestreamt und ausgetauscht werden, richtet technische Paradigmen anhand von Zugriffsmustern und Qualitätsattribut-Szenarien (§2.3) über drei Dimensionen aus:

> * **Persistenz (Daten im Ruhezustand):** Kombination relationaler Datenbanken (für ACID-Transaktionen und relationale Integrität) mit spezialisierten Speichern – Key-Value-, Dokument-, Wide-Column-, Graph- sowie Vektor- und semantischen Speichern –, passend zu Abfrageform, Skalierung und Retrieval-Bedarf.
> * **Messaging und Streaming (asynchrone Bewegung):** Nutzung dauerhafter Event-Logs, Pub/Sub-Broker und Queues, um Produzenten von Konsumenten zu entkoppeln und Lastspitzen abzufedern.
> * **Request-getriebene und Echtzeitprotokolle (synchrone und interaktive Bewegung):** Einsatz von Request-Response- und bidirektionalen Protokollen wie HTTP, gRPC und WebSockets, wo niedrige Abfragelatenzen oder interaktive Sitzungen erforderlich sind.

Das Verteilen von Zuständen über polyglotte Datenspeicher bringt grundlegende Zielkonflikte mit sich – Konsistenz wird während Netzwerkpartitionen gegen Verfügbarkeit (**CAP-Theorem**) und im Normalbetrieb gegen niedrige Latenz (**PACELC**) abgewogen. Wo strenge Nachvollziehbarkeit oder maßgeschneiderte Lesesichten gefragt sind, protokolliert **Event Sourcing** jede Zustandsänderung als unveränderliche Folge von Domänen-Events statt Datensätze vor Ort zu überschreiben – häufig kombiniert mit **Command Query Responsibility Segregation (CQRS)**, um Schreibvalidierung von optimierten Leseprojektionen zu trennen. Nach `P3 – Just-in-Time-Entscheidungen` schieben Teams irreversible Festlegungen auf dedizierte Data Lakes oder spezialisierte Sekundärindizes hinaus, bis messbare Lastszenarien deren Betriebsaufwand rechtfertigen.

### **3.3 Dateneigentum, Unveränderlichkeit und Contract-Evolution**

Klare Semantik und passende Speicher-Engines scheitern dennoch, sobald Services gemeinsame Tabellen teilen oder Zustände über Grenzen hinweg verändern. Nachhaltige Evolvierbarkeit (§2.3) erfordert strikte Disziplin bei Eigentümerschaft, Unveränderlichkeit und Weiterentwicklung von Verträgen:

> * **Single-Writer-Eigentum, Unveränderlichkeit und aussagekräftige Metadaten:** Jede fachliche Kernentität hat genau eine verantwortliche Komponente, die ihre Invarianten und ihren Lebenszyklus durchsetzt. Andere Services und Agenten verändern diese Entität niemals direkt, sondern ausschließlich über die Domänenschnittstelle der Eigentümerin. Bevorzuge Unveränderlichkeit, wo immer praktikabel: Modelliere Domänen-Events, Value Objects und grenzüberschreitende Kopien unveränderlich und ziehe Append-Only-Zustandsübergänge direkten Überschreibungen vor. Daten dürfen über Grenzen hinweg repliziert werden – als CQRS-Projektionen, Read Replicas oder Event-getragener Zustand –, doch bleiben solche Kopien schreibgeschützt, eventual consistent und auf ihre Eigentümerin rückführbar. Wo ein Konsument lediglich auf eine Entität verweisen muss, übergibt er eine stabile Kennung statt einer Payload. Unveränderlichkeit macht parallele Agentenarbeit sicher, verwandelt viele Änderungen in umkehrbare Schritte (`P3 – Just-in-Time-Entscheidungen`) und hinterlässt eine prüfbare Historie; wo gesetzliche Löschpflichten gelten, lösen Verfahren wie Crypto-Shredding diesen Zielkonflikt. Kombiniert mit expliziten **Metadaten** (Schemastruktur, Lineage, Herkunft, Aktualität und Sensitivität) entsteht automatisierbare Governance über Pipelines hinweg.
> * **Eigentumsregeln in deterministische Guardrails überführen:** Ein Coding-Agent, der auf eine lokale Read Replica oder einen gemeinsamen Datenbankcluster blickt, gerät leicht in Versuchung, abkürzend direkt in fremde Tabellen zu schreiben. Gemäß dem Überführungsprinzip aus §1.5 kodieren Teams die Single-Writer-Regel als automatisierten Architektur- und Abhängigkeitstest, der Schreibzugriffe auf nicht eigene Tabellen, Schemata oder Event-Topics blockiert.
> * **Sichere Schema- und Contract-Evolution:** Speicherschemata, API-Spezifikationen und Event-Payloads dienen als Artefakte mit Doppelrolle (§1.5), die gemeinsam mit dem Code versioniert werden. Teams wahren Rückwärtskompatibilität nach dem **Postel-Gesetz** (konservativ beim Senden, tolerant beim Empfangen) und setzen Breaking Changes sicher über das **Expand-and-Contract**-Muster um – neue Felder parallel ergänzen, Konsumenten schrittweise migrieren und Altstrukturen erst nach Verifikation entfernen. Consumer-Driven Contract Tests in der CI erzwingen diese Regeln bei jeder Änderung deterministisch.

Kapitel 9 (§9.1) überträgt diese Disziplinen zu Dateneigentum, Metadaten und unveränderlichen Event-Logs auf Produktionssysteme, in denen Laufzeitagenten Live-Zustände abfragen und verändern.

---

# **Kapitel 4: Sicherheit als Architekturaufgabe**

### **4.1 Sicherheit in Agentic Delivery und Shift-Left**

Ständige Vernetzung, strenge Datenschutzgesetze und wachsende regulatorische Vorgaben machen Sicherheit zu einer grundlegenden Architekturverantwortung. Eine belastbare Sicherheitsarchitektur verlangt bewusste Abwägungen innerhalb der **CIA-Triade** – **Vertraulichkeit** (autorisierter Datenzugriff), **Integrität** (gültige, autorisierte Zustandsänderungen) und **Verfügbarkeit** (verlässlicher Betrieb trotz Angriffen oder Fehlern) – im Spannungsfeld zu Nutzbarkeit, Latenz, Skalierbarkeit und Kosten.

Hohe Code-Generierungsgeschwindigkeit macht späte Sicherheits-Audits kurz vor dem Release unhaltbar. Shift-Left-Sicherheit folgt aus `P2 – Qualitätsattribute zuerst` und `P5 – Vollständiger agentischer Lebenszyklus` – sowie aus `P3 – Just-in-Time-Entscheidungen`, weil Vertrauensgrenzen, Identitätsmodelle und kryptografische Grundlagen One-Way-Doors sind, die frühzeitige, sorgfältige Aufmerksamkeit verlangen:

> * **Messbare Sicherheitsszenarien:** Vertraulichkeits-, Integritäts- und Verfügbarkeitsvorgaben werden als testbare Qualitätsattribut-Szenarien (§2.3) statt als vage Wunschlisten formuliert.
> * **Explizite Zugriffsmatrizen und Vertrauensgrenzen:** Klare Festlegung, welche menschlichen Rollen, Services und Delivery-Pipelines über Bounded Contexts hinweg lesen, schreiben oder sensitive Operationen auslösen dürfen.
> * **Sicherheitshygiene in der anpassbaren agentischen Baseline:** Verankerung etablierter Prüfnormen – etwa des **OWASP Application Security Verification Standard (ASVS)** – in der anpassbaren agentischen Baseline (§1.4), damit Coding- und Reviewer-Agenten sichere Standards vom ersten Prompt an als verbindliche Leitplanke behandeln.
> * **Herkunftsnachweis, IP-Sicherheit und Compliance in der Auslieferung:** Regulierte Unternehmen müssen bei Agentic Delivery menschliche Verantwortung und Integrität der Lieferkette nachweisen. Teams kombinieren von Menschen verantwortete ADRs (§2.2) und Commit-/Pull-Request-Provenance (Dokumentation von Agentenbeteiligung samt ausdrücklicher menschlicher Freigabe) mit deterministischen **Software-Bill-of-Materials-(SBOM-)** und Open-Source-Lizenz-Scannern in CI-Guardrails, um Lizenzkontamination vorzubeugen und Prüfanforderungen zu erfüllen.

### **4.2 Kontinuierliches Threat Modeling über Anwendungs- und Delivery-Flächen**

Vor der Auswahl einzelner Schutztechnologien untersuchen Teams systematisch mögliche Angriffsszenarien in einem iterativen Vierschritt-Zyklus – **verstehen, analysieren, mindern und validieren** –, der kontinuierlich bei sich wandelnden Grenzen statt nur einmalig zu Beginn läuft. Bedrohungen werden strikt nach **Eintrittswahrscheinlichkeit** und **potenziellem Schaden** priorisiert, damit Schutzmaßnahmen zuerst die größten Risiken adressieren.

Die Kombination komplementärer Perspektiven verhindert blinde Flecken: Bottom-up-Analysen mittels **STRIDE** (*Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege*) legen Schwachstellen in Schnittstellen und Datenflüssen offen, während Top-down-**Angriffsbäume (Attack Trees)** Angreiferziele in konkrete Ausnutzungspfade zerlegen. Ergänzt werden diese Kerntechniken durch strukturierte Rahmenwerke und Taxonomien – darunter **PASTA**, **VAST**, **OCTAVE**, **CAPEC**, **NIST SP 800-30** und **NIST SP 800-154**, die **OWASP Top 10 for LLM Applications** sowie die **OWASP Agentic AI threat taxonomy**.

In Agentic Delivery umfasst Threat Modeling sowohl die externen Schnittstellen der Anwendung als auch die KI-gestützte Entwicklungs-Pipeline selbst:

> * **Prompt Injection in der Delivery-Pipeline:** Nicht vertrauenswürdige Texte in Issue-Trackern, Pull-Request-Kommentaren oder Drittcode, die einen Coding- oder Review-Agenten dazu verleiten, Build-Skripte zu manipulieren oder Workspace-Daten auszuleiten.
> * **Context Poisoning im Repository:** Bösartige oder ungeprüfte Änderungen an lebendigen Architekturbeschreibungen oder Baseline-Instruktionen, die nachfolgende Code-Generierung auf unsichere Muster lenken – ein weiterer Grund, warum §2.1 Dokumentations-Diffs durch den vollen Review-Funnel schickt.
> * **Supply-Chain-Risiken bei Abhängigkeiten:** Kompromittierte Bibliotheken oder halluzinierte Paketnamen („Slopsquatting“), die bei schneller Paketauswahl eingeschleust werden.
> * **Überprivilegierte Delivery-Zugangsdaten:** Coding-Agenten oder CI-Runner mit breit gefächerten Entwickler- oder Cloud-Admin-Tokens, die weit über die konkrete Aufgabe hinausreichen.

Produktive Anwendungen, die autonome Laufzeitagenten gegenüber Endnutzereingaben und externen Tools exponieren, erweitern dieses Bedrohungsmodell in §9.2.

### **4.3 Zero Trust, Delivery-Abschottung und echte Sicherheit statt Theater**

Klassische perimeterbasierte **Vertrauenszonen** – die Akteure innerhalb eines Firmen- oder privaten Cloud-Netzes pauschal für sicher halten – versagen in verteilten Cloud-Strukturen wie in agentischen Workflows. Wirksame Eindämmung erfordert **Zero Trust**: Netzwerke grundsätzlich als feindselig betrachten und jeden Service, jede Entwicklerin und jeden Coding-Agenten bei jeder Interaktion explizit authentifizieren, autorisieren und begrenzen.

Vier Architektur-Taktiken sichern Anwendungskomponenten wie Delivery-Umgebungen gleichermaßen:

> * **Starke Authentifizierung und eng begrenzte Autorisierung:** Kombination starker Identitätsprüfung (SSO, Multi-Faktor-Authentifizierung) mit feingranularer rollen- oder attributbasierter Zugriffskontrolle (**RBAC/ABAC**). Coding- und CI-Agenten erben niemals die unbeschränkten Arbeitsplatz-Zugangsdaten von Entwickelnden, sondern arbeiten mit kurzlebigen, aufgabenbezogenen Least-Privilege-Tokens.
> * **Isolierte Sandbox-Ausführung und zentrales Secrets-Management:** Coding-Agenten und automatisierte Prüfungen laufen in abgeschotteten Sandboxes mit streng begrenztem Netzwerk-Egress. Geheimnisse werden zentral verwaltet und erst an Laufzeit- oder Pipeline-Grenzen injiziert, sodass rohe Credentials niemals in Modell-Kontextfenster, Prompt-Logs oder generierten Code gelangen.
> * **Verschlüsselung, Auditierung und Nichtabstreitbarkeit:** Schutz sensibler Daten bei Übertragung und Speicherung durch starke Kryptografie, flankiert von digitalen Signaturen und manipulationssicheren Audit-Logs, die Zustandsänderungen und Deployments verantwortlichen Akteuren zuordnen.
> * **Verfügbarkeit und Ressourcenbegrenzung:** Abwehr von Denial-of-Service, Ransomware und außer Kontrolle geratenen Automatisierungsschleifen durch Rate Limiting, CI-/Token-Quoten, elastische Skalierung und unveränderliche Backups.

Nachhaltige Sicherheit im Betrieb (`P5 – Vollständiger agentischer Lebenszyklus`) verbindet kontinuierliche Sicherheitstelemetrie und Vorfallsübungen mit risikoproportionaler menschlicher Aufsicht. Bei One-Way-Doors mit großem Schadensradius – Änderungen an Identitäts- und Zugriffsregeln, produktiven Schemamigrationen sowie kryptografischer oder finanzkritischer Logik – erzwingen Teams eine mehrköpfige Prüfung (**Vier-Augen-Prinzip**), die das obere Ende der in §1.5 beschriebenen Skala verdienter Autonomie bildet und Automatisierungsfehlern wie **Social Engineering** entgegenwirkt.

Umgekehrt bauen Architektinnen aktiv **Security Theater** ab – statische Tabellen, entkoppelte Abnahmeschleifen und veraltetes **organisatorisches Narbengewebe**, die signalarme Bürokratie anhäufen, ohne Risiken zu senken. Deterministische Pipeline-Guardrails (statische Analyse, Secret-Scanning, SBOM-/Abhängigkeitsprüfung) und die interne Agenten-Review-Schleife (§2.6) halten den Fokus menschlicher Sicherheits-Reviews konsequent auf wesentlichen architektonischen Bedrohungen, während §9.2 Zero-Trust-Abschottung auf Laufzeitagenten im Endnutzerbetrieb überträgt.

---

# **Kapitel 5: Skalierbarkeit als Architekturaufgabe**

### **5.1 Grundlagen der Skalierbarkeit und Kräfte zwischen Angebot und Nachfrage**

Skalierbarkeit beschreibt die Fähigkeit eines Systems, steigende oder fallende Lasten durch proportionale Anpassung von Ressourcen und Kosten zu bewältigen. Sie steht in unmittelbarem Trade-off zu Latenz, Verfügbarkeit, Konsistenz und FinOps-Effizienz (§2.3). Ständig vernetzte Systeme treffen ohne menschliche Puffer auf plötzliche Lastspitzen, weshalb Skalierbarkeit von Beginn an architektonisch verankert wird.

Architektinnen bewerten Skalierbarkeit durch den Abgleich von **Nachfragetreibern** – gleichzeitigen Nutzenden, aktiven Sitzungen, Transaktionen und asynchronen Events – mit **Angebotsressourcen** über Rechenleistung, Arbeitsspeicher, Speicher-I/O, Software-Nebenläufigkeit und Betriebskapazität. Teams verbinden **vertikale Skalierung** (mehr CPU, RAM oder I/O auf einzelnen Knoten – einfach, aber durch Hardware- und Kostengrenzen limitiert) mit **horizontaler Skalierung** (Lastverteilung über zustandslose Instanzen). Cloud-Plattformen automatisieren zwar das Bereitstellen von Ressourcen, doch Cloud-Elastizität kann kein unskalierbares Anwendungsdesign retten.

### **5.2 Kerntaktiken: Daten, Caching und Entkopplung**

Da zustandsbehaftete Persistenzschichten schwerer horizontal skalieren als zustandslose Rechenknoten, adressieren Skalierungstaktiken zunächst Datenengpässe, bevor verteilte Komplexität hinzugefügt wird:

> * **Replikation in der Datenschicht vor Sharding:** Gemäß `P3 – Just-in-Time-Entscheidungen` entschärfen Teams Datenbankengpässe, indem sie transaktionale Schreibzugriffe über Read Replicas und CQRS-Projektionen (§3.2) von Leselasten trennen – und irreversible Festlegungen auf **Partitionierung und Sharding** erst treffen, wenn einfachere Verteilungsoptionen ausgeschöpft sind.
> * **Mehrstufiges Caching:** Das Beantworten wiederkehrender Lesezugriffe aus schnellem Speicher entlastet Datenbanken und Rechenkerne über drei Stufen: **Datenbank-Objektcaches** (häufige Abfrageergebnisse), **Anwendungs-Objektcaches** (aufwendige Zwischenberechnungen) sowie **Proxy- oder Edge-Caches** (statische und cachebare HTTP-/API-Antworten).
> * **Zustandslose Ausführung:** Das Auslagern von Sitzungs- und Workflow-Zuständen in verteilte Caches oder Datenspeicher hält Rechenknoten **zustandslos**, sodass Load Balancer Anfragen frei ohne Sticky-Session-Hotspots verteilen können.
> * **Asynchrone Entkopplung und granulare Einheiten:** Das Ersetzen blockierender Aufrufketten durch dauerhafte Queues und Event-Streams nach dem Prinzip **Smart Endpoints and Dumb Pipes** entkoppelt Produzentenspitzen vom Durchsatz der Konsumenten. Das Zerlegen volatiler Domänen in kleine Services oder Serverless Functions (`P4 – Power of Small`) ermöglicht unabhängiges Skalieren von Hot Paths unter Abwägung von Kaltstartzeiten und Betriebsaufwand.

### **5.3 Betriebliche Sichtbarkeit und Überlastungsbegrenzung**

Mehr Kapazität allein verhindert keine Kaskadenausfälle, sobald eine nachgelagerte Abhängigkeit langsam wird. Im Sinne von `P5 – Vollständiger agentischer Lebenszyklus` kombinieren Teams laufende Sättigungstelemetrie – Durchsatz, Warteschlangentiefe, Tail-Latenz und Verbindungsauslastung – mit **sieben** komplementären Laufzeitmechanismen zur Überlastbegrenzung:

> 1. **Autoscaling und Health-Checks:** Dynamisches Hinzufügen oder Entfernen von Recheninstanzen anhand realer Lastsignale bei strikter Traffic-Lenkung auf nachweislich gesunde Knoten.
> 2. **Throttling und Load Shedding:** Durchsetzung von Rate Limits je Mandant oder Client sowie gezieltes frühzeitiges Verwerfen niedrig priorisierter Überlast, damit Kernabläufe unter Spitzenlast stabil bleiben.
> 3. **Bulkheads und Fail-Fast-Timeouts:** Trennung von Thread-Pools, Verbindungspools und Rechenkontingenten je Abhängigkeit kombiniert mit kurzen Timeouts, sodass hängende Aufrufe Ressourcen sofort freigeben.
> 4. **Circuit Breaker:** Erkennung erhöhter Fehler- oder Timeout-Raten nachgelagerter Dienste mit temporärem Öffnen des Schutzschalters – Rückgabe schneller Fallbacks, während beeinträchtigte Dienste sich erholen.
> 5. **Backpressure:** Nutzung begrenzter Queues und Flusssteuerungssignale, um vorgelagerte Produzenten bei Sättigung der Konsumenten gezielt auszubremsen und unbegrenztes Speicherwachstum zu verhindern.
> 6. **Retries mit exponentiellem Backoff, Jitter und Idempotenz:** Gestaffelte Wiederholungsversuche mit zufälligem Jitter gegen idempotente Endpunkte, damit kurze Störungen sich nicht zu synchronisierten Retry-Stürmen aufschaukeln.
> 7. **Graceful Degradation und Feature Toggles:** Dynamisches Abschalten nicht kritischer Funktionen (wie Empfehlungen oder aufwendiger Analysen) unter akuter Last zum Schutz geschäftskritischer Transaktionen.

Da diese Mechanismen und die Taktiken aus §5.2 mehreren Qualitätsattributen zugleich dienen, greifen die Kapitel 6 und 7 sie gezielt aus Latenz- und Fehlerisolationsperspektive auf, statt sie neu zu definieren:

| Architekturmechanismus | Skalierbarkeit (Kap. 5) | Performance (Kap. 6) | Resilienz (Kap. 7) |
|---|---|---|---|
| **Zustandslose horizontale Skalierung & Autoscaling** | ● Primär | ○ Unter Last | ● Failover-Kapazität |
| **Mehrstufiges Caching** | ● Entlastet Datenschicht | ● Senkt Latenz | ○ Stale-Cache-Fallback |
| **Asynchrone Queues & Entkopplung** | ● Federt Spitzen ab | ○ Entlastet Hot Path | ● Puffert Ausfälle |
| **Throttling, Load Shedding & Backpressure** | ● Begrenzt Spitzenlast | ○ Verhindert Sättigung | ● Stoppt Überlastkaskaden |
| **Bulkheads & Fail-Fast-Timeouts** | ○ Schützt Pools | ○ Begrenzt Wartezeit | ● Isoliert Schadensradius |
| **Circuit Breaker & Backoff-/Jitter-Retries** | ○ Stoppt Retry-Stürme | ○ Fail-Fast bei Stau | ● Ermöglicht Erholung |
| **Graceful Degradation & Feature Toggles** | ● Wirft teure Arbeit ab | ○ Reduziert Antwortarbeit | ● Bewahrt Kernflüsse |

### **5.4 Skalierung von Architektur und Pipeline für parallele Coding-Agenten**

Unter Agentic Delivery betrifft Skalierbarkeit auch das Engineering-System selbst – damit parallel arbeitende Coding-Agenten über domänenorientierte Teams hinweg (`P4 – Power of Small`, `P6 – Teams spiegeln Domänen`) laufend Änderungen ohne Integrationsstau zusammenführen können. Aufbauend auf dem Bounded-Context-Zuschnitt, Contract-first Branching und WIP-Disziplin aus §2.4 beseitigen Teams Engpässe in der Verifikations-Pipeline:

> * **Horizontale CI-Kapazität und Merge-Queue-Verifikation:** Parallele Ströme generierter Änderungen überlasten sequenzielle Build-Server rasch – und zwei Branches, die isoliert alle Tests bestehen, können beim Zusammenführen dennoch geteilte Invarianten verletzen (**semantische Merge-Konflikte**). Teams skalieren Test-Runner horizontal und setzen **Merge Queues** ein, die deterministische Guardrails und Contract-Suiten auf dem *kombinierten Zielzustand* vorgemerkter Änderungen ausführen, bevor diese auf den Hauptbranch gelangen, während der Review-Funnel aus §2.6 menschliche Review-Schlangen schlank hält.

Die Skalierung asynchroner Laufzeitagenten und Multi-Provider-Inferenzkapazitäten in Produktion behandelt Kapitel 9 (§§9.3–9.4).

---

# **Kapitel 6: Performance als Architekturaufgabe**

### **6.1 Performance-Grundlagen, Validierung und Kerntaktiken**

Performance misst, wie zuverlässig ein System seine zeitlichen Anforderungen – **Antwortzeit (Latenz)**, **Durchlaufzeit** und **Durchsatz** – mit verfügbaren Ressourcen unter erwarteter Last erfüllt. Architektonisch folgt sie einem Ressourcenkonkurrenz-Modell: Antwortzeiten bleiben annähernd flach, solange die Auslastung komfortabel unter der Kapazitätsgrenze liegt, und steigen dann bei Annäherung an die Sättigung scharf und nicht-linear an.

Weil Zeitvorgaben mit Modifizierbarkeit, Konsistenz, Skalierbarkeit und FinOps-Kosten abgewogen werden müssen, vermeiden Teams verfrühte Mikrooptimierungen (`P3 – Just-in-Time-Entscheidungen`) und verankern das Design in messbaren Qualitätsattribut-Szenarien (§2.3). Verteilte Bewertungen berücksichtigen insbesondere synchrone Kommunikation zwischen zu feingranularen Services, Serverless-Kaltstarts, Cloud-Netzwerkhops sowie den PACELC-Zielkonflikt zwischen niedriger Latenz und strikter Konsistenz im Normalbetrieb (§3.2).

Im Sinne von `P5 – Vollständiger agentischer Lebenszyklus` erkennen Teams Engpässe früh über schlanke Performance-Modelle, automatisiertes **Continuous Performance Testing** in Liefer-Pipelines und verteiltes Tracing. Zeigen Messwerte Engpässe, greifen Taktiken an drei Latenzhebeln an (ergänzend zu den gemeinsamen Caching- und Flusssteuerungsmechanismen aus der Matrix in §5.3):

> * **Aufwand je Anfrage reduzieren:** Verlagerung nicht kritischer synchroner Schritte in asynchrone Queues; Zusammenlegen übermäßig gesprächiger interner Service-Aufrufe sowie Optimierung heißer Algorithmen, Serialisierungsformate und Speicherallokationen.
> * **Blockierende Wartezeiten eliminieren:** Maximierung nicht-blockierender I/O und nebenläufiger Ausführung unabhängiger Downstream-Aufrufe, kombiniert mit §5.2-Caching gezielt zur Vermeidung wiederholter Netzwerk- und Plattenzugriffe.
> * **Datenzugriffsstrukturen angleichen:** Ausrichtung physischer Speicherung auf heiße Abfragen durch gezielte Indizes, materialisierte Sichten, selektive Denormalisierung von Lesemodellen (§3.3), spezialisierte Storage-Engines, Volltextsuche und gebündelte Schreibvorgänge.

### **6.2 Performance der Agentic-Delivery-Schleife**

In Agentic Delivery wird die Entwicklungsgeschwindigkeit von der Latenz des Generieren-und-Verifizieren-Zyklus sowie der Informationsdichte des Agentenkontexts bestimmt:

> * **Lokale Feedbackschleifen unter einer Minute:** Coding-Agenten iterieren am schnellsten, wenn deterministische Guardrails (§2.6) binnen Sekunden klares Pass/Fail-Feedback liefern. Träge Builds und monolithische Testläufe bremsen Selbstkorrektur aus und verbrennen Rechenbudgets. Teams optimieren Build-Caching, inkrementelle Kompilierung und zielgerichtete Testauswahl betroffener Module für schnelle lokale Schleifen, während vollständige Ende-zu-Ende-Suiten in parallelisierter CI (§5.4) laufen.
> * **Schlanker Kontext für schnelles, präzises Reasoning:** Aufgeblähte Instruktionsdateien und ausufernde Dokumentation verlängern die Prompt-Verarbeitungszeit und verwässern die Modellaufmerksamkeit. Hierarchischer Kontext nach Progressive Disclosure (§2.1) hält Prompt-Payloads kompakt und verbessert sowohl Antwortzeit als auch Codequalität.

Laufzeit-Latenzbudgets für Inferenz, Time-to-First-Token (TTFT), Streaming und hybrides Retrieval in produktiven agentischen Systemen behandelt §9.3.

---

# **Kapitel 7: Resilienz als Architekturaufgabe**

### **7.1 Resilienz-Grundlagen und Wiederherstellungs-Trade-offs**

Komplexe verteilte Systeme erleben laufend Hardware-, Netzwerk- und Softwarestörungen. Resilienz verschiebt den Fokus von reiner Fehlervermeidung hin zur Fähigkeit, unvermeidliche Störungen früh zu antizipieren, abzufangen und sich rasch davon zu erholen. Ein **Fault (Defekt)** ist eine lokale Störung oder Anomalie in einer Komponente; ein **Failure (Ausfall)** tritt ein, sobald dieser Defekt zu einer für Nutzende sichtbaren Unfähigkeit des Systems eskaliert, seine Funktion zu erfüllen.

Weil vollständige Fehlerfreiheit wirtschaftlich unmöglich ist, optimieren resiliente Architekturen **Mean Time to Recover (MTTR)** vor **Mean Time Between Failures (MTBF)**. Geschäftliche Wiederherstellungsziele werden über **Recovery Point Objective (RPO)** – maximal tolerierbares Datenverlustfenster – und **Recovery Time Objective (RTO)** – maximal tolerierbare Ausfallzeit – festgelegt. Das Definieren von RPO und RTO folgt `P2 – Qualitätsattribute zuerst`, während die Wahl der zugrundeliegenden Disaster-Recovery-(DR-)Topologie `P3 – Just-in-Time-Entscheidungen` folgt: Aktiv-Aktiv-Replikation über mehrere Regionen hinweg ist ein kostspieliger One-Way-Door, der erst dann eingegangen wird, wenn geschäftliche Szenarien den Preis und die Komplexität rechtfertigen.

Teams prüfen Resilienz über Qualitätsattribut-Szenarien (§2.3) entlang von fünf aufeinanderfolgenden Fähigkeiten:

> * **Erkennen:** Anomalien, schleichende Verschlechterung oder hängende Abhängigkeiten schnell über Health-Checks und Watchdogs detektieren.
> * **Isolieren:** Defekte innerhalb begrenzter Schadensradien halten, damit eine beeinträchtigte Komponente keine geteilten Ressourcen erschöpft.
> * **Schützen:** Gesunde vor- und nachgelagerte Services während der Erholungsphase vor Überlastkaskaden abschirmen.
> * **Abmildern:** Zentrale Nutzerpfade über Graceful Degradation, zwischengespeicherte Fallbacks oder kompensierende Abläufe aufrechterhalten.
> * **Beheben:** Sollkapazität wiederherstellen und Zustände sauber abgleichen, sobald die Ursache behoben ist.

### **7.2 Schadensradius-Begrenzung und verteilte Zustandswiederherstellung**

Auf Ausführungsebene komponiert Resilienz die sieben Laufzeitmechanismen aus §5.3 – und betrachtet Bulkheads, Fail-Fast-Timeouts, Circuit Breaker, Backpressure, Load Shedding, idempotente Jitter-Retries und Graceful Degradation gezielt als Schutzschotte gegen Ausbreitung über Servicegrenzen hinweg.

Ausführungsisolation allein genügt nicht, wenn Teilausfälle persistente Daten korrumpieren. Aufbauend auf den Konsistenzmodellen aus Kapitel 3 meiden resiliente Architekturen verteilte **Two-Phase-Commits** – die dienstübergreifend Sperren halten und bei Partitionen Verfügbarkeit opfern – zugunsten **Verteilter Sagas (Distributed Sagas)**. Eine Saga zerlegt einen domänenübergreifenden Ablauf in aufeinanderfolgende lokale Transaktionen; scheitert ein nachgelagerter Schritt, machen explizite **Kompensationstransaktionen** vorangegangene Schritte fachlich rückgängig und stellen Eventual Consistency wieder her. Unterhalb der Anwendungsschicht schützen zonenübergreifende Replikation, automatische Prüfsummen- und Integritätskontrollen sowie unveränderliche, manipulationsgeschützte Backups vor schleichendem Bit Rot, Bedienfehlern und Angriffen.

### **7.3 Chaos Engineering, Betriebsbereitschaft und Erholung von Coding-Regressionen**

Ungetestete Wiederherstellungspfade versagen im Ernstfall regelmäßig. Unter `P5 – Vollständiger agentischer Lebenszyklus` prüfen Teams Resilienz fortlaufend durch frühzeitige Fehlerinjektion und **Chaos Engineering** – indem sie kontrolliert Latenz, Paketverlust, Ausfälle von Abhängigkeiten und Instanzabbrüche injizieren, um zu beweisen, dass Schutzschalter auslösen, Fallbacks greifen und MTTR-Ziele halten.

Technische Redundanz steht und fällt mit organisatorischer Vorbereitung: der Ausrichtung von DR-Topologien an RPO/RTO-Zusagen, klaren Runbooks und Eskalationspfaden sowie **schuldzuweisungsfreien Postmortems (Blameless Postmortems)**. In Agentic Delivery erfüllen Postmortems eine doppelte Architekturfunktion: Sie übersetzen betriebliche Überraschungen in neue deterministische Guardrails (§1.5) und erneuern gezielt geteilte mentale Modelle gegen Verständnisschulden (§2.5).

Schließlich erstreckt sich Resilienz auch auf die Erholung von subtilen, probabilistischen Regressionen in agentisch generiertem Code:

> * **Generierte Diffs als Hypothesen behandeln (`P4 – Power of Small`):** Selbst nach starken internen Review-Schleifen (§2.6) können nicht-deterministische Codeänderungen subtile Randfall-Regressionen einschleusen. Kleine Änderungen innerhalb eines einzelnen Bounded Contexts, Auslieferung hinter Feature Toggles mit schrittweisen Canary-Rollouts und automatisierter Sofort-Rollback bei Telemetrie-Abweichungen stellen sicher, dass durchgerutschte Fehler binnen Minuten isoliert und zurückgenommen werden.

Resilienzmechanismen gegen nicht-deterministische Denkschleifen von Laufzeitagenten, fehlerhafte Tool-Aufrufe und externe Zustandsmutationen erläutert §9.4.

---

# **Kapitel 8: Softwarearchitektur und neue Technologien**

### **8.1 Architekturgeführte Einführung und Trade-off-Bewertung**

Neue Technologien – von fortgeschrittenen KI-Fähigkeiten über verifizierbare Vertrauensregister bis hin zu Edge-Autonomie und Post-Quanten-Kryptografie – erzeugen erheblichen Handlungsdruck. Ohne Architekturdisziplin pendeln Organisationen zwischen endloser theoretischer Bewertung und dem übereilten Produktivsetzen fragiler Experimente.

Agentic Coding verschärft dieses Risiko, weil sich funktionale Prototypen und Minimum Viable Products (MVPs) mühelos in wenigen Stunden zusammensetzen lassen. Eine an einem Nachmittag entstandene Demo weckt die trügerische Illusion von Produktionsreife, blendet jedoch Qualitätsattribute, Domänengrenzen und Betriebskontrollen aus – und erzwingt kostspielige Komplettneuentwicklungen unter realer Last. Ein architekturgeführter Ansatz begreift frühe Experimente als strukturierte Exploration unter Führung von vier Prinzipien:

> * **Experimente in Szenarien verankern (`P2 – Qualitätsattribute zuerst`):** Neue Technologien anhand messbarer Qualitätsattribut-Szenarien (§2.3) bewerten – Latenz, Durchsatz, Prüfbarkeit, Sicherheit und Stückkosten – statt allein nach funktionaler Neuheit.
> * **Irreversible Bindung vertagen (`P3 – Just-in-Time-Entscheidungen`):** Zeitlich begrenzte Architektur-Spikes und explizite Reifekriterien nutzen, um Annahmen zu prüfen, bevor Kernprozesse an unreife Abhängigkeiten gebunden werden.
> * **Neues hinter sauberen Nähten kapseln (`P4 – Power of Small`):** Experimentelle Komponenten hinter schmalen, domänenverantworteten Schnittstellen isolieren, sodass volatile Implementierungen ohne Dominoeffekte getauscht oder entfernt werden können.
> * **Volle Lebenszyklus-Tauglichkeit einfordern (`P5 – Vollständiger agentischer Lebenszyklus`):** Automatisierte Verifikation, Deployment-Pipelines und Produktionstelemetrie von Anfang an als Abnahmekriterien für Spikes einbeziehen.

Architektinnen übersetzen zudem Markteuphorie für Fachbereiche in transparente systemische Trade-offs. Die Einführung dezentraler Konsens-Ledger, spezialisierter Hardware oder neuer Protokolle hat konkrete Folgen für Latenz, Durchsatz, Compliance und Betriebsaufwand; das Festhalten vereinbarter Grenzen und Trade-offs in von Menschen verantworteten ADRs (§2.2) stimmt alle Beteiligten ab, bevor Kapital gebunden wird.

### **8.2 KI-Toolchain- und Ökosystem-Wandel abfedern**

Nirgendwo dreht sich der technologische Wandel schneller als bei Foundation Models, Coding-Agent-Harnesses, Retrieval-Engines und Agenten-Interoperabilitätsprotokollen, deren Fähigkeiten und Preise sich monatlich verschieben. Enge Kopplung an ein einzelnes Anbieter-Harness oder Modell-API wird rasch zur unmittelbaren Evolvierbarkeits-Hypothek (§2.3).

Teams isolieren sowohl ihren Auslieferungs-Workflow als auch ihre Softwareprodukte über zwei Praktiken gegen Fluktuation im KI-Ökosystem:

> * **Agentic Delivery anbieterneutral halten:** Weil lebendiger Kontext, anpassbare agentische Baselines, Domänen-Contracts und deterministische Guardrails in standardisierten, versionierten Dateien und portablen CI-Pipelines liegen (§1.4, §2.1) statt im proprietären Speicher eines einzelnen Tools, können Teams Coding-Agent-Harnesses oder zugrundeliegende Modelle wechseln, ohne Architekturgedächtnis oder Prüfschärfe zu verlieren.
> * **KI-Integrationen hinter Domänenadaptern kapseln (`P4 – Power of Small`):** Wo Produkte KI-Fähigkeiten konsumieren, stehen Foundation Models und externe Protokolle hinter austauschbaren, von der Domäne verantworteten Adapter-Schnittstellen – gestützt auf Dateneigentum, versionierte Schemata und Lineage-/Herkunfts-Metadaten aus Kapitel 3. Sobald ein leistungsfähigeres Modell oder ein neuer Protokollstandard erscheint, tauschen Teams den Adapter und verifizieren Konformität über automatisierte Contract-Tests, ohne fachliche Kernlogik umzuschreiben.

Sobald solche KI-Integrationen über zustandslose Einzelabfragen hinausgehen und als autonome Laufzeitagenten mehrstufige Aktionen in Produktion planen und ausführen, greifen die dedizierten Architekturmuster aus Kapitel 9.

---

# **Kapitel 9: Architektur agentischer Systeme**

Während sich die Kapitel 1 bis 8 auf *Agentic Delivery* konzentrieren – also wie Menschen und Coding-Agenten Software bauen –, betten viele moderne Produkte heute zusätzlich Foundation Models und autonome **Laufzeitagenten** direkt im produktiven System ein. Laufzeitagenten planen dynamisch, rufen Unternehmenskontext ab und führen im Auftrag von Nutzenden externe Tools aus – und bringen damit probabilistisches Verhalten, spürbare marginale Stückkosten sowie neuartige Angriffsflächen in den Live-Betrieb. Wer die Prinzipien von Agentic Architecture auf Laufzeitprodukte anwendet, hält probabilistische Autonomie sicher innerhalb eines deterministischen Systemdesigns eingehegt.

### **9.1 Die Nahtstelle zwischen deterministischen Domänen und probabilistischen Agenten**

Eine Grundregel beim Entwurf agentischer Systeme (`P4 – Power of Small`) ist die strikte Trennung deterministischer Domäneninvarianten von probabilistischem Reasoning. Kern-Geschäftslogik, Zustandsinvarianten und Dateneigentum bleiben in deterministischen Bounded Contexts (Kapitel 3); Laufzeitagenten operieren außerhalb dieses Kerns als Orchestratoren und Adapter und greifen ausschließlich über autorisierte, streng typisierte Domänen-Contracts zu – niemals direkt auf fremde Datenspeicher unter Umgehung von Service-APIs.

Drei Datendisziplinen aus Kapitel 3 machen das Verhalten von Laufzeitagenten verlässlich und prüfbar:

> * **Maschinenlesbare Semantik:** Das Bereitstellen von Domänenglossaren, typisierten Tool-Schemata und expliziten Invariantenregeln liefert Laufzeitagenten eindeutige Fachbegriffe statt roher, überladener Feldnamen.
> * **Vertrauenswürdige Retrieval-Metadaten:** Single-Writer-Dateneigentum kombiniert mit reichhaltigen Metadaten – Lineage, Herkunft, Aktualität und Sensitivität – stellt sicher, dass Retrieval-Augmented-Generation-(RAG-) und Kontext-Pipelines Agenten ausschließlich maßgebliche, rechtegefilterte Fakten liefern.
> * **Unveränderliche Aktionsprotokolle:** Das Erfassen jeder autonomen Zustandsänderung und jedes Tool-Aufrufs in einem Append-Only-Event-Log oder Event-Sourcing-Stream (§3.2) ermöglicht deterministische Zustandsrekonstruktion, Replay-Debugging und eine prüfbare Audit-Spur autonomen Handelns.

### **9.2 Laufzeit-Bedrohungsflächen und On-Behalf-Of-Zero-Trust-Identität**

Werden autonome Agenten Live-Traffic ausgesetzt, verlagern sich die agentischen Bedrohungskategorien aus Kapitel 4 (§4.2) – Prompt Injection, Context Poisoning, Supply-Chain-Kompromittierung und überprivilegierte Zugangsdaten – in eine offene, mandantenfähige Laufzeitumgebung. Gestützt auf die OWASP Top 10 for LLM Applications und die OWASP Agentic AI threat taxonomy fokussiert Laufzeit-Threat-Modeling auf drei produktionsspezifische Verstärker:

> * **Grenzüberschreitende indirekte Injection und Memory Poisoning:** Nicht vertrauenswürdige externe Inhalte (E-Mails, Webseiten, hochgeladene Dokumente, Payloads fremder APIs), die Laufzeitziele kapern, oder manipulierte Einträge, die geteilte Retrieval-Indizes und sitzungsübergreifenden Speicher über Mandantengrenzen hinweg vergiften.
> * **Dynamische Tool- und Plugin-Exposition:** Laufzeit-Tool-Discovery oder fremde Tool-Gateways, die manipulierte Rückgaben liefern oder unbeabsichtigte Seiteneffekte auslösen.
> * **Confused-Deputy-Rechteausweitung:** Verkettete Laufzeit-Tool-Aufrufe, deren kombinierte Reichweite die Berechtigungen der auslösenden Endnutzerin übersteigt.

Aufbauend auf den Zero-Trust-Maßnahmen aus §4.3 – isolierte Tool-Sandboxes, begrenzter Egress und Gateway-Secret-Injection außerhalb von Kontextfenstern – erzwingt Laufzeitidentität strikte Nutzerdelegation:

> * **On-Behalf-Of-Token-Schnittmenge:** Laufzeitagenten laufen niemals unter statischen Superuser-Service-Accounts; jede Aufgabe erhält ein kurzlebiges RBAC/ABAC-Token, das auf die strikte Schnittmenge aus den Rechten der auslösenden Person und der eng begrenzten Aktion zugeschnitten ist.
> * **Doppelte Nichtabstreitbarkeit:** Manipulationssichere Audit-Trails erfassen bei jedem Tool-Aufruf und jeder Zustandsänderung sowohl die auslösende menschliche Identität als auch den handelnden Laufzeitagenten.

### **9.3 Unit Economics (FinOps), asynchrone Skalierung und Inferenzlatenz**

Anders als klassische Microservices, bei denen eine zusätzliche Anfrage nahezu null Grenzkosten verursacht, verbrauchen Laufzeitagenten pro Nutzeraktion erhebliche Inferenzleistung und Token-Budgets. In agentischen Systemen werden **Unit Economics – das Abwägen von marginalen Kosten pro Transaktion gegen Genauigkeit und Latenz** – zu einem erstrangigen Architektur-Trade-off neben verteilten Konsistenzabwägungen wie CAP und PACELC (§3.2). Eine Architektur, die funktionale und Latenz-Szenarien erfüllt, kann dennoch wirtschaftlich scheitern, wenn mehrstufige Denkschleifen die Stückmarge aufzehren.

Architektinnen steuern Laufzeitskalierung, Kosten und Reaktionsfähigkeit gemeinsam über zwei strukturelle Ebenen:

> * **Asynchrone Ausführung für Schleifen variabler Dauer:** Mehrstufige Planungs- und Tool-Schleifen dauern zwischen wenigen hundert Millisekunden und mehreren Minuten, was synchrone HTTP-Verarbeitung unter Lastspitzen brüchig macht. Produktive Architekturen entkoppeln Agenten-Orchestrierung über dauerhafte asynchrone Queues mit zustandslosen Workern und ausgelagertem Workflow-Zustand (§5.2) – flankiert von Multi-Provider-Lastverteilung und exponentiellem Backoff mit Jitter (§5.3), um Retry-Stürme bei Provider-Störungen zu verhindern.
> * **TTFT und Ende-zu-Ende-Trajektorienlatenz sauber trennen:** Latenzoptimierung in agentischen Systemen unterscheidet zwei getrennte Engpässe. Große System-Prompts, aufgeblähte Retrieval-Chunks und weitschweifige Tool-Schemata erhöhen die **Time-to-First-Token (TTFT)** pro einzelner Inferenz – beherrscht durch knappe Tool-Definitionen, begrenzten Retrieval-Kontext und das Wiederverwenden statischer Präfixe per **Prompt Caching**. Umgekehrt summieren sich sequenzielle **Agenten-Übergaben und mehrstufige Reasoning-Schritte** zur **Ende-zu-Ende-Workflow-Latenz** – beherrscht durch explizite Ende-zu-Ende-Latenzbudgets, Vermeiden unnötiger Multi-Agenten-Absprachen, paralleles Ausführen unabhängiger Tool-Aufrufe und Teilaufgaben, die Kombination schneller Index- oder Volltextsuchen mit Vektorsuche (**hybrides Retrieval**), statt einfache Suchen über schwere Modelle zu routen, das Wiederverwenden gleichwertiger Antworten via **Semantic Caching** sowie das Lenken von Routine-Klassifikation oder -Formatierung auf kleinere, schnellere Modelle, während Frontier-Modelle schwerem Reasoning vorbehalten bleiben. Wo mehrsekündiges Nachdenken unvermeidbar bleibt, wahrt das **Streaming** von Teilantworten und Fortschrittsereignissen die gefühlte Reaktionszeit.

### **9.4 Konsolidierter Laufzeit-Kontrollkatalog, Zustandssicherheit und zweidimensionale Governance**

Die Zusammenführung von §§9.2–9.3 mit harten Ressourcenlimits und Ausgabeverifikation ergibt eine einheitliche Kontrollschicht rund um jede Agentenschleife, in der jede Maßnahme mehrere Qualitätsattribute zugleich stärkt:

| Kontrollkategorie zur Laufzeit | Konkrete Architekturmechanismen | Bediente Qualitätsattribute |
|---|---|---|
| **Budgets & harte Obergrenzen** | Aufgabenbezogene Token-, Kosten-, Schritt-/Iterations- und Laufzeitlimits; mandantenbezogene Rate-Quoten | Skalierbarkeit, Resilienz, FinOps-Kosten |
| **Isolation & Least Privilege** | On-Behalf-Of-Token-Schnittmenge, Tool-Sandboxes mit beschränktem Egress, Gateway-Secret-Injection (§9.2) | Sicherheit, Resilienz |
| **Validierung & deterministische Fallbacks** | Strikte Schema-Validierung von Ausgaben und Tool-Argumenten, Konfidenzschwellen, Zweitmodell-Fallbacks, deterministische regelbasierte Ausweichpfade, agentische Circuit Breaker | Resilienz, Integrität |
| **Routing & mehrstufiges Caching** | Adaptives Modell-Routing (klein vs. Frontier), statisches Prompt Caching, Semantic Response Caching, hybrides Retrieval (§9.3) | Performance, Skalierbarkeit, FinOps-Kosten |
| **Checkpoints & Trajektorien-Observability** | Risikoproportionale menschliche Freigabe-Checkpoints, doppelte Audit-Logs, verteiltes Trajektorien-Tracing | Sicherheit, Prüfbarkeit, Performance |

Verändern Laufzeitagenten externe Zustände über mehrere APIs oder Bounded Contexts hinweg, greift zusätzlich die Zustandssicherung aus Kapitel 7:

> * **Idempotente Schreibzugriffe, Sagas und menschliche Checkpoints:** Jeder schreibende Tool-Endpunkt muss idempotent sein und in kompensierende Verteilte Sagas (§7.2) eingebettet werden, damit partielle Fehler sauber zurückgerollt werden. Bei irreversiblen oder weitreichenden Laufzeitaktionen – externen Zahlungen, destruktiven Datenoperationen, Rechteänderungen – pausieren Orchestratoren an expliziten menschlichen Freigabe- oder Eskalations-Checkpoints und wenden so das obere Ende der risikoproportionalen Skala aus §1.5 zur Laufzeit an.
> * **Zweidimensionale Qualitäts-Governance (`P2 – Qualitätsattribute zuerst`, `P5 – Vollständiger agentischer Lebenszyklus`):** Anders als rein deterministische Software erfordern agentische Systeme fortlaufende Qualitätsattribut-Szenarien (§2.3) und Produktionstelemetrie über zwei Dimensionen zugleich: **statistische und Verhaltensqualität** (Aufgabengenauigkeit, Precision, Recall, Halluzinationsrate, Richtlinientreue und Reasoning-Drift) sowie **Laufzeit-Systemverhalten** (`p50-, p95- und p99-Latenz` über Prompt-Aufbau, Inferenz und Tool-Aufrufe; Durchsatz; Fehlerraten; und marginale Token-Kosten pro gelöstem Vorgang). Vor dem Produktivgang autonomer Workflows – und laufend danach – prüfen Teams mittels adverser Fehlerinjektion (fehlerhafte Tool-Antworten, Provider-Timeouts, abgeschnittener Kontext, Prompt-Injection-Payloads), ob Guardrails und deterministische Ausweichpfade unter Stress standhalten.

---

# **Kapitel 10: Fazit**

### **10.1 Was sich verändert hat und was gleich geblieben ist**

Der zeitlose Zweck von Softwarearchitektur bleibt unverändert: frühzeitigen, kontinuierlichen Geschäftswert durch bewusste Trade-offs über Qualitätsattribute, Domänengrenzen, Designentscheidungen und strukturelle Schulden hinweg zu ermöglichen – ganz gleich, ob Code von Menschen geschrieben oder von Agenten erzeugt wird. Komponenten existieren niemals isoliert, und jede explizite wie implizite Entscheidung materialisiert sich in der realisierten Architektur in Produktion.

Verändert haben sich die Ökonomie der Code-Generierung, das Tempo struktureller Drift und der Einzug probabilistischer Akteure sowohl in der Liefer-Pipeline als auch im Laufzeitprodukt. Abgekoppelte Dokumentation und periodische Review Boards können parallele Ströme maschinell erzeugter Änderungen nicht steuern. Architektonische Absicht bleibt nur dann wirksam, wenn lebendiger Kontext (§1.4, §2.1) gemeinsam mit dem Code versioniert und durch automatisierte Verifikation abgesichert wird, sodass Menschen die Systemgestaltung sicher in der Hand behalten.

### **10.2 Das Agentic-Architecture-Modell im Überblick**

Als Weiterentwicklung von Continuous Architecture baut Agentic Architecture auf den Praktiken von Continuous Delivery, DevOps und DevSecOps auf und verknüpft sechs leitende Prinzipien, acht überprüfbare Pfeiler und vier architektonische Fokusbereiche. Über alle vier Fokusbereiche hinweg kombinieren Teams probabilistische Leitlinien und deterministische Guardrails (§1.5) mit internen Agenten-Review-Schleifen und Produktionsfeedback (§2.6), sodass Auslieferungstempo langfristige Evolvierbarkeit stärkt, statt Entropie zu beschleunigen.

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
    L1["1. Architektur mit dem Code weiterentwickeln"]
    L2["2. Passgenaue Just-in-Time-Planung"]
    L3["3. Anpassbare agentische Baseline"]
    L4["4. Automatisierte deterministische Guardrails"]
    L5["5. KI-Sparring bei One-Way-Doors"]
    L6["6. KI-gepflegte Doku & Debt-Register"]
    L7["7. Interne Agenten-Reviews & Feedbackschleifen"]
    L8["8. Sauber abgegrenzte Team- & Agentengrenzen"]
  end

  subgraph F["Vier Fokusbereiche (Wo)"]
    F1["Domänendaten & Semantik (Kap. 3)"]
    F2["Übergreifende Qualitätsattribute (Kap. 4–7)"]
    F3["Architekturgeführte Technologieeinführung (Kap. 8)"]
    F4["Architektur agentischer Systeme (Kap. 9)"]
  end

  P1 --> L1 & L6
  P2 --> L3 & L4
  P3 --> L2 & L5
  P4 --> L8
  P5 --> L4 & L7
  P6 --> L8
  L --> F
```

### **10.3 Architektur heute praktizieren: Urteilskraft und menschliche Verantwortung**

Die Automatisierung von Routinesyntax und Dokumentationspflege verringert die Distanz zwischen Architektur und Implementierung und macht architektonisches Urteilsvermögen zu einer täglichen Kernkompetenz in jedem Produktteam – gestützt durch eine föderierte Architekturrolle (§1.5).

Foundation Models, Agent-Harnesses und Ökosystemprotokolle werden sich weiterhin rasant wandeln, doch der Kern von Softwarearchitektur bleibt unersetzlich menschlich. Das richtige Problem zu schneiden, Stakeholder mit widerstreitenden Prioritäten auszurichten, echtes Teamverständnis zu bewahren und persönlich für folgenreiche Trade-offs einzustehen lässt sich nicht an probabilistische Maschinen delegieren. Wenn Entwicklungsorganisationen lebendigen Kontext, deterministische Guardrails und bewusste menschliche Verantwortung verbinden, wird agentische Geschwindigkeit von einer Quelle struktureller Fragilität zu einem dauerhaften Wettbewerbsvorteil.

---

# **Anhang A: Glossar zentraler Begriffe**

> * **Agentic Delivery:** KI-gestützte Softwareentwicklung, bei der Coding-, Test- und Review-Agenten menschliche Teams beim Bauen und Weiterentwickeln von Systemen unterstützen (§1.2).
> * **Agentische Systeme:** Produktive Softwareprodukte, deren Laufzeitverhalten Foundation Models und autonome Tool-Aufruf-Agenten einbettet (§1.2, Kapitel 9).
> * **Anpassbare agentische Baseline:** Das vom Team angepasste, im Repository liegende Starterpaket aus Agenten-Instruktionen, Konventionen, Vorlagen und Guardrail-Voreinstellungen, bereitgestellt als Service durch die Architekturrolle (§1.4).
> * **Architect-as-a-Service:** Befähigende Governance-Haltung, in der eine föderierte Architekturrolle Domänenteams über Baselines, Pflege übergreifender Contracts, Coaching und Entscheidungssparring statt über Genehmigungsschlangen unterstützt (§1.5).
> * **Deterministische Guardrails:** Automatisierte, ausführbare Prüfungen – Fitness Functions, Abhängigkeitsregeln, Contract-Tests, Schemavalidatoren sowie Sicherheits- und Lizenz-Scans –, die wiederholbare Pass/Fail-Ergebnisse liefern und regelwidrige Änderungen am Ausliefern hindern (§1.5).
> * **Fitness Function:** Objektiver, automatisierter Test oder Metrik-Check, der verifiziert, ob eine Implementierung eine definierte Architekturgrenze oder Qualitätsschwelle einhält (§1.4, §2.6).
> * **Konzeptionelle Integrität:** Systemweite Stimmigkeit von Designprinzipien, Domänengrenzen und Interaktionsmustern über ein gesamtes Softwareprodukt hinweg (§1.3, §1.5).
> * **Lebendiger Kontext:** Im Repository liegende textuelle Architektursichten, Domänenglossare, Contracts, ADRs und Schuldenregister, die mithilfe von KI synchron zum Code gepflegt und durch dieselbe Review-Pipeline geprüft werden (§1.4, §2.1).
> * **One-Way-Doors vs. Two-Way-Doors:** Unterscheidung zwischen teuren oder irreversiblen Architekturfestlegungen (One-Way-Doors, die Just-in-Time-Planung, KI-Sparring und von Menschen verantwortete ADRs erfordern) und kostengünstigen, leicht rückbaubaren Umsetzungsdetails (Two-Way-Doors, die zügig entschieden werden) (`P3 – Just-in-Time-Entscheidungen`, §2.2).
> * **Probabilistische Leitlinien:** Natürlichsprachliche und strukturierte Artefakte – lebendige Architekturbeschreibungen, ADRs, Agenten-Instruktionen, Glossare und Pläne –, die von Menschen und Agenten gelesen und interpretiert werden, um *wie* gearbeitet wird zu lenken (§1.5).
> * **Progressive Disclosure (hierarchischer Kontext):** Strukturierung von Repository-Kontext von einer knappen Systemübersicht bis zu domänenspezifischen Details im Bounded Context und bedarfsweise geladenen historischen Aufzeichnungen, sodass Agenten und Menschen nur hochrelevanten Kontext laden (§2.1).
> * **Realisierte Architektur:** Die tatsächliche Struktur und das Verhalten der produktiv laufenden Software im Gegensatz zu abgekoppelten Vorab-Diagrammen (§1.2).
> * **Verdiente Autonomie:** Skalierung der erforderlichen menschlichen Review-Tiefe proportional zu Entscheidungsreversibilität, Schadensradius und automatisierter Verifikationsreife statt starrer manueller Pflichtgates (§1.5).
> * **Verständnisschulden (Comprehension Debt):** Verlust menschlichen Systemverständnisses, obwohl Code, automatisierte Tests und Dokumentation weiterhin sauber und grün sind (§2.5).

---

# **Anhang B: Exemplarische Repository-Struktur**

> **Hinweis:** Agentic Architecture schreibt *Artefaktrollen* vor, keine verbindlichen Dateinamen oder werkzeugspezifischen Ordnerkonventionen (§2.1). Das folgende anbieterneutrale Beispiel illustriert eine praxistaugliche Möglichkeit, hierarchischen lebendigen Kontext, eine anpassbare agentische Baseline, Domänen-Contracts mit Doppelrolle und deterministische Guardrails gemeinsam in der Versionskontrolle zu organisieren.

```text
repo-root/
├── ARCHITECTURE.md                 # Knappe Systemübersicht: Systemkontext, Bounded-Context-Karte, globale Invarianten
├── AGENTS.md                       # Wurzel-Baseline: globale Konventionen, Workflow- & Guardrail-Regeln
├── docs/
│   ├── adr/
│   │   ├── index.md                # Schlanker ADR-Übersichtsindex (zuerst geladen; Details erst bei Bedarf)
│   │   └── 0014-order-events.md    # Knappes, von Menschen verantwortetes ADR für ein One-Way-Door
│   └── debt-registry.md            # Sichtbare Technik- und Verständnisschulden samt Qualitätsbezug
├── domains/
│   ├── ordering/                   # Bounded Context in Verantwortung eines einzelnen Domänenteams (P4, P6)
│   │   ├── CONTEXT.md              # Domänen-Ubiquitous-Language-Glossar, lokale Invarianten & Team-Baseline
│   │   ├── contracts/              # Artefakte mit Doppelrolle: OpenAPI- / AsyncAPI- / Schemadefinitionen
│   │   └── src/                    # Domänenimplementierung (Single-Writer-Eigentum über Ordering-Zustand)
│   └── billing/
│       ├── CONTEXT.md
│       ├── contracts/
│       └── src/
└── tests/
    ├── architecture/               # Deterministische Guardrails: Abhängigkeits-, Schichten- & Single-Writer-Checks
    └── contracts/                  # Consumer-Driven-Contract-Prüfung in CI und Merge Queues
```
