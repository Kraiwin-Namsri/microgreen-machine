# Literatuurnotities

## Bucket weighing
Dit is een direct paper over de optimalisatie van zo'n bucket weighing machine. Hieruit zouden we kunnen afleiden wat de loss-function zou moeten zijn voor algoritmes die dit nodig hebben. Of voor het evalueren van de machine. (Gelijk testbaarheid.)
https://www.sciencedirect.com/science/article/pii/S0377221716308505
## Subset selection problem (SSP), knapsack problem right?
Problem description 
- A Classification-Based Algorithm for Deterministic Item Packing in Multihead Weighers: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6760518
- A Requirement for the Number of Items in a Package Produced by Multi-headWeighers: https://ieeexplore.ieee.org/abstract/document/8571541
- Heuristic algorithms on a multihead weigher machine setup problem https://www.politesi.polimi.it/handle/10589/91785

Belangrijk is dat dit soort algoritmes eigenlijk alleen interessant worden bij een grote hoeveelheid heads. Dan is het namelijk niet meer mogelijk om alle opties te checken. 2^n aantal buckets opties. (wel of niet openen)
Hier ACO toegepast op 0/1 knapsack! (Het exacte probleem wat hier bioinspired opgelost kan worden!)
- https://ieeexplore.ieee.org/abstract/document/4097820
Dit paper is heel interessant, omdat het continuous metaheuristics kan vertalen naar discrete binary problemen, zoals het SSP. Veel bio-inspired/mimetic algoritmes zijn continuous? Dit opent dan research naar een hele hoop algoritmes.
https://www.mdpi.com/2313-7673/11/8/540

Wat hier ook belangrijk is is dat het eigenlijk alleen echt waardig is om te implementeren bij een groot aantal buckets. Anders kan een computer namelijk gewoon alle combinaties testen en de beste selecteren.


## Cool ideas (Non bucket weighing)
- when assuming uniform density, Laser-based machine vision and volume segmentation algorithm for equal weight portioning of poultry and fish: https://peerj.com/articles/cs-3377/
	- Wanneer is dit van toepassing? We moeten hiervoor weten hoe erg de dichtheid van microgreens verschilt over een heel krat microgreens. Als dat binnen de marge van 11-15g valt dan zou dit nog eens best een optie kunnen zijn. Nog niet echt biomimicry tho.
- Using camera's for portioning could make machines more generalizable, better business potential.: https://www.sciencedirect.com/science/article/pii/S2772566926000169

Vragen die we met behulp van literatuuronderzoek kunnen beantwoorden:
- Wat zijn de voordelen van een weighing bucket, subset selection problem? Waarom is dit zo'n veelgebruikte techniek in de industrie
	- Fundamenteel begrijp ik waarom deze techniek wordt gebruikt, maar ik begrijp nog niet zo goed waarom het niet zonder kan?
- Wat zijn de algoritmes die hier vaak voor worden gebruikt?
	- Ik denk dat in de subsetselection een heel grote mogelijkheid ligt voor biomimicry. denk aan evolution based algorithms, enzovoort. Hier wil ik nog wat extra searchterms voor hebben.

# Vibratory feeding:
- Met de zoektermen kan ik nog niet iets vinden dat van toepassing is op entangled biomass.

## 

Optioneeel!


1. grof voeren
2. fijn voeren
3. Vullen met 11g


A. Slurf -> Vertakking -> non-SSP buckets -> Opzetstuk


Buckets uitleg
- Wegen & legen

# Slurf 
