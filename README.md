# Ocean Racer
Ocean Racer is een top-down racegame waarin je met een speedboot tegen AI-tegenstanders racet over een scrollend waterparcours; je bestuurt gas, rem en stuur via toetsduur, moet binnen de tijd als eerste finishen en ziet positie en timer in beeld. De game is ontwikkeld als school project.

# Features
  - AI tegenstanders in verschillende moeilijkheidsgraden
  - AI brein, ontwijkings mechanisme van obstacles
  - Tijdens gameplay is de rank continu zichtbaar in de UI
  - Automatisch scrollende camera die de player raceboot bijhoudt
  - Bij de finish zijn de tijden te zien van alle racers
  - Race parkour uniek voor elke moeilijkheids graad

# Objectgeoriënteerd ontwerp (OOP, UML, SOLID)

![Class diagram](https://github.com/user-attachments/assets/28cdc207-5da2-491a-bb3d-ae8ceb004dab)  
Klassendiagram

![SOLID extensibility](https://github.com/user-attachments/assets/6be3e93f-83c0-419c-868b-29e15111d176)  
SOLID diagram

Er is een baseclass RaceWay die gedeeltelijk abstract is en de gemeenschappelijke logica bevat, zoals het toevoegen van start- en finishblokken. Door deze opzet hoef je alleen een child class te dupliceren en aan te passen om een nieuwe moeilijkheidsgraad toe te voegen bijvoorbeeld RaceWayExtreme. Deze refactor heeft gezorgd voor een schone structuur zonder een brij aan if-else-statements. Bestaande code hoeft nauwelijks aangepast te worden en het systeem is nu extendable: nieuwe varianten kunnen worden geïntroduceerd zonder de huidige logica te verstoren.



# Sprint planning

<img width="1591" height="761" alt="image" src="https://github.com/user-attachments/assets/328927c1-a039-43ba-ae8c-9933dae9c404" />

<img width="449" height="481" alt="image" src="https://github.com/user-attachments/assets/0022961d-c202-48bb-bf59-6e163c6c1919" />


# Test Driven Development (TDD)
wij hebben test driven developt door de testen te schrijven voor de implementatie. Daardoor konden wij meteen testen of de geschreven code correct werkt. Ook kwamen de testen handig van pas bij het mergen. Door de testen kon je snel ziet of de functionaliteiten nog werkten.
