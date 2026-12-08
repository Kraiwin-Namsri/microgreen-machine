# Literatuuronderzoek: Bakjes

## Weegbakjes combineren: subset selection problem (SSP)
### Kerninzichten
- Combineren van weegbakjes is een subset selection problem: per bakje een binaire keuze (open of dicht), zodat het totaal tussen 11 en 15 g ligt en de overvulling boven 11 g zo klein mogelijk is. Dit is een variant van het 0/1 knapsack-probleem.
- Industriële multihead weighers lossen precies dit probleem op bij elke verpakkingscyclus. De literatuur daarover is dus direct bruikbaar.
- Loss function: de literatuur (Del Castillo et al.) optimaliseert op de afweging tussen giveaway (product boven het gedeclareerde gewicht) en te lichte verpakkingen. Die twee grootheden gebruiken we zowel als doel voor algoritmes als om de machine te evalueren. Daarmee is het direct testbaar.
- Twee routes openen vrijwel alle bio-geïnspireerde algoritmes:
	- Discreet: ACO (ant colony optimisation) is al toegepast op 0/1 knapsack. Genetische algoritmes werken ook direct op een binaire string van open/dichte kleppen.
	- Continu: swarm-algoritmes zoals PSO, grey wolf en whale optimisation werken in een continue ruimte. Via binarisatie worden ze toepasbaar op SSP (Cisternas-Caneo et al., 2026).
- Schaal: met n bakjes zijn er 2\^n combinaties. Bij onze 4 bakjes zijn dat er 16, die controleer je gewoon allemaal (altijd optimaal). Bij ongeveer 20 heads zijn het er al ongeveer een miljoen per cyclus, bij 40 ongeveer 10\^12. Pas dan zijn bio-geïnspireerde heuristieken echt de moeite waard.
- Gevolg voor de proof of concept: de machine gebruikt volledig doorzoeken (optimaal, uitlegbaar, past bij Growy's wens voor zo weinig mogelijk AI). De bio-geïnspireerde algoritmes vergelijken we in simulatie, met de gelogde bakjesmassa's opgeschaald naar veel meer bakjes. Volledig doorzoeken op kleine configuraties is daarbij de referentie.
- Nog open: bij de begeleiders checken of een bio-geïnspireerd algoritme (in plaats van een biologische vorm of mechanisme) meetelt als biomimicry.
### Bronnen
- Del Castillo, E., Beretta, A., & Semeraro, Q. (2017). Optimal setup of a multihead weighing machine. European Journal of Operational Research, 259(1), 384-393. [https://doi.org/10.1016/j.ejor.2016.10.017](https://doi.org/10.1016/j.ejor.2016.10.017) - Paper over het optimaliseren van een multihead weigher; hieruit leiden we de loss function af.
- Jorda Mora, I., Juan, A. A., & Garrido, N. (2026). A classification-based algorithm for deterministic item packing in multihead weighers. SSRN preprint. [https://doi.org/10.2139/ssrn.6760518](https://doi.org/10.2139/ssrn.6760518) - Probleembeschrijving met een eis op het aantal items per verpakking; simuleert configuraties van 8 tot 40 hoppers.
- Karuno, Y., & Nakahama, O. A requirement for the number of items in a package produced by multi-head weighers. IEEE. [https://ieeexplore.ieee.org/abstract/document/8571541](https://ieeexplore.ieee.org/abstract/document/8571541) - Formuleert de bakjeskeuze als subset selection problem; een typische machine heeft ongeveer twintig hoppers. Jaar en conferentie nog verifiëren.
- Heuristic algorithms on a multihead weigher machine setup problem (Politecnico di Milano, scriptie). [https://www.politesi.polimi.it/handle/10589/91785](https://www.politesi.polimi.it/handle/10589/91785) - Auteur en jaar nog niet geverifieerd.
- Shi, H. (2006). Solution to 0/1 knapsack problem based on improved ant colony algorithm. 2006 IEEE International Conference on Information Acquisition, 1062-1066. [https://doi.org/10.1109/ICIA.2006.305887](https://doi.org/10.1109/ICIA.2006.305887) - ACO toegepast op precies het 0/1 knapsack-probleem.
- Cisternas-Caneo, F., Crawford, B., Mendoza, J., Lanza-Gutiérrez, J. M., Barrera-García, J., & Soto, R. (2026). Chaotic regulation of exploration and exploitation in bio-inspired swarm intelligence for combinatorial optimization. Biomimetics, 11(8), 540. [https://doi.org/10.3390/biomimetics11080540](https://doi.org/10.3390/biomimetics11080540) - Vertaalt continue swarm-metaheuristieken naar binaire problemen, getest op onder andere 0/1 knapsack.
Verwerkt in proposal 5 (Design and Technology), sectie 5.4 Weigh buckets, Biomimicry details.
## Cool ideas (non bucket weighing)
- Laser-based machine vision and volume segmentation algorithm for equal weight portioning of poultry and fish (gaat uit van uniforme dichtheid): [https://peerj.com/articles/cs-3377/](https://peerj.com/articles/cs-3377/)
	- Wanneer is dit van toepassing? We moeten hiervoor weten hoe erg de dichtheid van microgreens verschilt over een heel krat microgreens. Als dat binnen de marge van 11-15 g valt, dan zou dit nog eens best een optie kunnen zijn. Nog niet echt biomimicry though.
- Using cameras for portioning could make machines more generalizable, better business potential: [https://www.sciencedirect.com/science/article/pii/S2772566926000169](https://www.sciencedirect.com/science/article/pii/S2772566926000169)
	- Yang, R., Cai, S., Zhou, L., & Feng, Y. (2026). Intelligent Food Portioning System Using Vision-Language-Action (VLA) Models for Small-Scale Food Operations. Journal of Future Foods. [https://doi.org/10.1016/j.jfutfo.2025.12.047](https://doi.org/10.1016/j.jfutfo.2025.12.047)
- Nog te zoeken: bronnen die onderbouwen waarom we niet kiezen voor computer vision of laser-based portioneren, omdat de aanname van uniforme dichtheid bij microgreens niet opgaat.
## Vragen voor literatuuronderzoek
- Wat zijn de voordelen van een weighing bucket / subset selection problem? Waarom is dit zo'n veelgebruikte techniek in de industrie?
	- Fundamenteel begrijp ik waarom deze techniek wordt gebruikt, maar ik begrijp nog niet zo goed waarom het niet zonder kan.
- Wat zijn de algoritmes die hier vaak voor worden gebruikt?
	- Ik denk dat in de subset selection een heel grote mogelijkheid ligt voor biomimicry, denk aan evolution based algorithms, enzovoort. Hier wil ik nog wat extra search terms voor hebben.
