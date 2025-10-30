


# Objectgeoriënteerd ontwerp (OOP, UML, SOLID)

![Class diagram](https://github.com/user-attachments/assets/28cdc207-5da2-491a-bb3d-ae8ceb004dab)  
Klassendiagram

![SOLID extensibility](https://github.com/user-attachments/assets/6be3e93f-83c0-419c-868b-29e15111d176)  
SOLID diagram

Er is een baseclass RaceWay die gedeeltelijk abstract is en de gemeenschappelijke logica bevat, zoals het toevoegen van start- en finishblokken. Door deze opzet hoef je alleen een **child class** te dupliceren en aan te passen om een nieuwe moeilijkheidsgraad toe te voegen bijvoorbeeld RaceWayExtreme. Deze refactor heeft gezorgd voor een schone structuur zonder een brij aan if-else-statements. Bestaande code hoeft nauwelijks aangepast te worden en het systeem is nu extendable: nieuwe varianten kunnen worden geïntroduceerd zonder de huidige logica te verstoren.
