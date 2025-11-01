# Ocean Racer
Ocean Racer is een top-down racegame waarin je met een speedboot de strijd aangaat tegen AI-tegenstanders op een scrollend waterparcours. Je bestuurt je boot met het toetsenbord om gas te geven en te sturen. Het doel is om binnen de tijd als eerste de finish te bereiken. Tijdens het racen zie je je huidige positie en een timer in beeld. Na de finish worden de tijden van jou en de andere racers één voor één getoond.

[hier is een video van hoe het spel eruit ziet](https://youtube.com/shorts/3m7pKCtcfYo)


# Installatie (Windows & macOS)

Volg deze stappen om het project lokaal te installeren en uit te voeren.

## Vereisten
- **Python 3.13** moet geïnstalleerd zijn.  
  Download: [https://www.python.org/downloads/](https://www.python.org/downloads/)

### 1. Ga naar de projectmap

### 2. Virtuele omgeving aanmaken
#### Windows
```bash
python -m venv venv
```

#### macOS
```bash
python3 -m venv venv
```



### 3. Activeer de virtuele omgeving

#### Windows (PowerShell)
```bash
.\venv\Scripts\Activate
```

#### macOS / Linux
```bash
source venv/bin/activate
```

Na activatie zie je `(venv)` vooraan in je terminal.

### 4. Installeer vereisten
```bash
pip install -r requirements.txt
```

### 5. Start de applicatie
```bash
python main.py
```

of op macOS:
```bash
python3 main.py
```

---

# Features
  - AI tegenstanders in verschillende moeilijkheidsgraden
  - AI brein, ontwijkings mechanisme van obstacles
  - Tijdens gameplay is de rank continu zichtbaar in de UI
  - Automatisch scrollende camera die de player raceboot bijhoudt
  - Bij de finish zijn de tijden te zien van alle racers
  - Race parkour uniek voor elke moeilijkheids graad

---

# Objectgeoriënteerd ontwerp (OOP, UML, SOLID)

![Class diagram](https://github.com/user-attachments/assets/28cdc207-5da2-491a-bb3d-ae8ceb004dab)  
Klassendiagram

![SOLID extensibility](https://github.com/user-attachments/assets/6be3e93f-83c0-419c-868b-29e15111d176)  
SOLID diagram

Er is een baseclass RaceWay die gedeeltelijk abstract is en de gemeenschappelijke logica bevat, zoals het toevoegen van start- en finishblokken. Door deze opzet hoef je alleen een child class te dupliceren en aan te passen om een nieuwe moeilijkheidsgraad toe te voegen bijvoorbeeld RaceWayExtreme. Deze refactor heeft gezorgd voor een schone structuur zonder een brij aan if-else-statements. Bestaande code hoeft nauwelijks aangepast te worden en het systeem is nu extendable: nieuwe varianten kunnen worden geïntroduceerd zonder de huidige logica te verstoren.

---

# Sprint planning

<img width="1591" height="761" alt="image" src="https://github.com/user-attachments/assets/328927c1-a039-43ba-ae8c-9933dae9c404" />

<img width="449" height="481" alt="image" src="https://github.com/user-attachments/assets/0022961d-c202-48bb-bf59-6e163c6c1919" />

---

# Test Driven Development (TDD)
Wij hebben test driven development toegepast door testen te schrijven tijdens het schrijven van de implementatie. konden wij meteen testen of de geschreven code correct werkte. Ook kwamen de testen handig van pas bij het mergen. Door de testen kon je snel zien of de functionaliteiten nog werkten.
Een voorbeeld daarvan zijn deze twee testen ze kijken beiden naar een andere difficulty van de map. En of die klopt met de gekozen difficulty. Om dit elke keer te testen zou veel tijd kosten. Dus is het waard geweest om de tijd te invensteren in het maken van de testen.

<img width="736" height="429" alt="image" src="https://github.com/user-attachments/assets/db289328-b3e6-4dcd-a382-b0fed6ecd766" />


---

# Procesgang en samenwerking
<img width="1324" height="747" alt="Screenshot 2025-11-01 121251" src="https://github.com/user-attachments/assets/8c19d8df-f0a2-474b-b212-6e40b7fe6bc2" />

Met pull requests hebben we goed samengewerkt. In elke PR beschreven we duidelijk waarom de verandering nodig was, wat er precies is aangepast en hoe dit getest kan worden (bijvoorbeeld met test_valid_race_way_created). Dit zorgde voor overzicht, makkelijke reviews, geen grote merge conflicts en een stabiele codebase.

<img width="1222" height="560" alt="image" src="https://github.com/user-attachments/assets/0dabff52-5ef6-4886-968e-52aa0aeb74c9" />

We hebben samengewerkt met andere groepen door hen te vragen onze pull requests te reviewen. We hebben bijvoorbeeld Noortje gevraagd om feedback te geven. Dit leverde een aantal suggesties op zoals het aanpassen van de countdown. Door deze reviews is de code beter geworden.

# Innovatie en uitbreiding van de basisopdracht
Voor deze werkplaats hebben wij de casus uitgevoerd en nog meer, je kan de moeilijkheidsgraat kiezen, hier door worden de levels moeilijker en 
de ai worden slimmer, van willekurige bewegingen naar actief na denken over hoe ze een obstakel kunnen ontwijken. Je huidige positie wordt nu continue aangegeven, en nadat je over de finsihlijn bent word de leaderboard getoond met tijden van alle racers.

Ook hebben wij niet alleen unit-tests, maar ook integratietests voor gameplaycomponenten.
Voorbeelden: test_valid_race_way_created, tests voor physics-respons, AI-gedrag en racelogica.
Dit zorgt voor betrouwbare code, snelle debugging en veilige merges tijdens samenwerking.
Iedere feature werd geïmplementeerd via een pull request met duidelijke beschrijving en testuitleg.
Andere teamleden en soms externe studenten (zoals Noortje) hebben code gereviewd.
