University of Amsterdam

**Microgreens Portioning and Packaging Robot for Vertical Farms**

Project Proposal

Cover image (not included, third-party): *Vertical Farming Has Found Its Fatal Flaw*, WIRED.

**Minor Science, Technology and Innovation: Biomimicry**\
\
Amora van Deursen\
Kars Koopmanschap\
Veerle Langeveld\
Kraiwin Namsri

16 October 2026

# 2. Abstract 

Vertical farms automate most of their growing process, but portioning and packaging harvested microgreens is often still manual. At our stakeholder Growy, an Amsterdam vertical farm, about 20% of hand-packed trays need rework, mainly because of deviating weight and protruding twigs. According to Growy, existing packaging machines are not easily adapted to their production chain. This project therefore aims to design and build a proof of concept machine that turns a crate of harvested microgreens into filled trays of at least 11 g, without damaging the product.

The design is inspired by two organisms. The suction trunk, which picks up tufts layer by layer with continuous suction, is based on how elephants lift food with their trunk. A passive branching channel, inspired by a tree’s trunk, dimensioned with da Vinci’s rule, divides each portion by gravity over four weighing buckets. Each bucket releases its content into a tray once it holds the required weight. As an extension, nature-inspired optimization algorithms can be used to combine buckets, which we evaluate in simulation.

The machine is modular and built in phases, starting with the weighing and filling system before integrating the suction trunk. We aim for at least 80% of trays to be filled correctly on the first attempt, which equals the current manual process, with a clean sealing rim and minimal plant damage. The modular design also offers business potential. Only the spout attachment depends on the packaging. Parts of the design can later be adapted to other products and customers.

# 3. Introduction

# **3.1 Introduction**

Vertical farms are a form of agricultural practice that can grow sustainable crops in a multi-layer indoor environment in an efficient manner (Al-Kodmany, 2018; Oh & Lu, 2022)\[kn1.1\]. The growing process is fully automated, which saves water and energy and allows the farm to operate year-round increasing crops yield. Additionally, the automated growing process and indoor environment combined makes vertical farms independent of weather conditions and sterile, resulting in crops that is herbicide and pesticide free. Moreover, vertical farms can produce crops locally, also in urban environments, decreasing transport emissions from the vertical farm to the consumers compared to regular farms. Whilst vertical farms produce more sustainable crops, there are challenges that need to be overcome in automation amongst other things (Van Delden et al., 2021). Continuously, within the vertical farm industry there is demand for research and development of vertical farms. Biomimicry takes inspiration from nature for innovation, which could lead to novel ideas and concepts that can aid the development of the vertical farm industry (Laurie-Luke, 2014).

## 3.2 Problem Statement

Currently, accurately portioning and packaging harvested crops is still done manually in Growy’s vertical farm (L. van de Kreek, personal communication, 15 sept. 2026). We define packaging as the process of getting the desired proportioned amount of crops into the packaging. Existing machines for portioning and packaging crops lack adaptability to fit the processing chain or packaging of vertical farms (L. van de Kreek, personal communication, 15 sept. 2026). Automatizing this last step of the processing chain of vertical farms could decrease processing costs and packaging errors and increase scalability of vertical farms (Van Delden et al., 2021). Therefore, there is demand for vertical farms for a robot that will automize the portioning and packaging step of their crops production process that is able to be adapted to the portioning and packaging requirements of their vertical farm (L. van de Kreek, personal communication, 15 sept. 2026).

## 3.3 Objectives

Furthermore, we aim to create a robot that can automatically proportion and package crops. Specifically, microgreens. Our robot will consist of four different subsystems. First, an elephant trunk inspired suction trunk, that will hover over the microgreens and can reproportion the microgreens by sucking up small amounts of microgreens at once. Inside the hose, air flow will declutter the microgreens whilst transporting them to the second subsystem. The second subsystem is wide chamber in which the air slows down so much that the microgreens are no longer carried along and drop out of the air stream into the third subsystem. This subsystem is a divider that will divide the microgreens through a da Vinci’s rule inspired branched system and using gravity. Lastly, the third subsystem will consist of weighing buckets that can accurately weigh the amount of microgreens inside the weighing bucket. Subsequently, this system will transport the microgreens into their packaging when the desired amount of microgreens has filled the weighing bucket.\
In addition, our project has two different add-ons. The first add-on is aimed to create a robot that can be adapted to a broader range of crops beyond microgreens, such as herbs and lettuce. This will require adaptation of the elephant trunk, so that a variety of air velocities can be achieved for different sizes and weights of crops. The second add-on has the aim of creating a robot that can be adapted to different packaging dimensions. This could be achieved by making interchangeable attachments underneath the weighing buckets with openings that are designed to fit the packaging dimensions.

# 4. Literature Review

## 4.1 Existing Literature Overview

### Automation of leafy green packaging

Automatization of the packaging process is difficult due to the natural variation in shape, size and stiffness of food. Also, crops such as microgreens are soft and can be easily damaged. Wang et al. (2022) identify three open challenges for robotic crops handling: end-effectors that cope with large product variation at low cost, recognition of crops products in cluttered 3D scenes, and a better understanding of the physical properties of crops during handling. Labor shortages and an ageing workforce are a major driver for automation in the food industry (Wang et al., 2022), however the implementation of industrial robots in food manufacturing has remained slow (Bader & Rahimifard, 2018). Specifically, microgreens are small, lightweight, fragile, and easily tangled. This complexifies the packaging process. There seems to be no specific literature that focusses on the automated packaging process of microgreens. Growy illustrated that their manual packaging process results in approximately 20% of the packings need to be reworked. Oftentimes, because of deviating weight, which is a result of the tangled microgreen clumps. The demand for a robot that solves this problem is there, however resources on ways to do so are limited. Subsequently, the gap our project addresses: a portioning machine for small, fragile and tangled products that fits the scale and the sustainability goals of a vertical farm (L. van de Kreek, personal communication, 15 sept. 2026).

### Inclination ramp divider

The system seeks to distribute harvested microgreens into weighing containers through an inclined surface incorporating branching channels. An upstream mechanism is intended to reduce entanglement before the material reaches the ramp. The central question for the distribution stage is whether a branching geometry can provide sufficiently consistent outlet mass delivery without excessive retention or physical damage to the crops. Research on granular transport and natural flow architectures establishes a rationale for investigating this configuration, but its transferability to microgreens requires practical assessment. Pouliquen (1999) examines dense granular flows on rough inclined planes and relates mean flow velocity to inclination and flowing-layer thickness. This work indicates that transport behavior depends on operating conditions as well as surface geometry. For the proposed system, ramp inclination and incoming material loading should therefore be treated as experimental variables rather than fixed design assumptions. However, the study concerns granular material, and its scaling relationships cannot be assumed to predict the behavior of flexible plant tissue. Its principal contribution is to inform the selection of variables for prototype testing, not to establish microgreen-specific operating parameters.

### Lateral confinement and distribution

Jop et al. (2005) demonstrate the importance of sidewall effects in granular surface flows within their experimental configuration. This finding is relevant to the proposed channels because lateral boundaries may influence resistance and material movement rather than function solely as directional guides. Consequently, geometric symmetry alone is insufficient evidence of equal mass delivery. Channel width and boundary conditions should be evaluated alongside inclination and feed rate. Nevertheless, the article does not demonstrate uniform distribution across branching outlets. Its relevance lies in identifying confinement as a potentially design variable.

## 4.2 Biomimicry Aspects

### Elephant trunk inspired suction trunk 

For our subsystem that will suck up the microgreens and transport them to the divider, we will create a suction trunk inspired by an elephant trunk. Elephants are the only alive animal species with an appendage like the trunk, that can manipulate airflow to suck up objects (Schulz et al., 2021). There are three aspects of the elephant trunk that we will take inspiration from. Firstly, elephants have a critical distance where the suction force from the nostril is greater than the weight of the object, resulting in successful suction of the object. This can be calculated according to formulas provided by Schulz et al. (2021). Using these formulas will allow our robot to calculate what critical distance is needed based on the nostril radius, microgreens mass, and air pressure from our suction trunk. Notable is that our suction trunk will have one cavity instead of two nasal cavities an elephant trunk has. Secondly, anatomical changes in the nostril size of an elephant trunk can cause changes in air velocity. Subsequently, the critical distance scales linearly with nostril size. Additionally, the airflow that enters the nostrils is parabolic. Meaning that the further from the nostril center, the longer the distance of travel of the air and object that is sucked up. Also, the lower the mass of the sucked-up object, the greater the critical distance. Combining this knowledge, we can create an add on function that makes the nostril cross-sectional area of our suction trunk adaptable to make the suction trunk suitable for different crops, without needing to adapt to the suction force. Lastly, elephant trunks are very maneuverable. We will imitate the flexibility of the elephant trunk's anatomical structure, to create a maneuverable suction trunk that can hover over crates with crops in a x-, y- and z-plane. This will enable our robot to suck up all the crops from a crate, without the need to suck everything up at once. This way, the suction trunk can pre-proportion our microgreens before they enter the divider. Lastly, the shape of the outlet of the tube will be a

### Da Vinci's rule inspired divider 

The branching system of our microgreen divider will be inspired by Da Vinci's rule. Da Vinci's rule can be used to determine the optimal form of a hydraulic branching system (Carvalho et al., 2017). It assumes that the sum of the total cross-sectional area of a next higher order of branching is equal to the cross-sectional area of the previous branching order. Da Vinci's rule is found back in nature. It can for example predict the scale of the branching networks in conducting regions of phloem and xylem in leaves, such as P. × canescents leaves. These regions are involved in transport of organic components or minerals throughout the plant leaf, respectively. In short, da Vinci's rule based branching networks are found in nature and optimize the transport of particles within a hydraulic network of biological systems. Applying this phenomenon to our divider, microgreens could be seen as the organic components in an air flow instead of hydraulic flow. Therefore, it is expected that by applying Da Vinci's rule the microgreens will be equally distributed amongst the branches of the divider to the weighing buckets.

### Bio-inspired optimization for combining weighing buckets

When a machine has several weighing buckets, it can choose which buckets to empty into one tray so that the total is as close as possible to the target weight. This is a subset selection problem (SSP): for each bucket the machine makes a binary choice, open or closed, such that the total weight lies between 11g and 15g, and the overfill above 11g is minimal. It is a variant of the 0/1 knapsack problem, and industrial multihead weighers solve exactly this problem in every packing cycle (Karuno & Nakahama, n.d.). Del Castillo et al. (2017) formulates the optimization as a trade-off between giveaway, the product above the declared weight, and underweight packages.

The number of possible combinations grows as 2 to the power n, where n is the number of buckets. With our four buckets there are only 16 combinations, which can all be checked, so that the optimal combination is always found. With about 20 heads, a typical industrial configuration, there are about one million combinations per cycle, and with 40 heads about 10 to the power 12 (Jorda Mora et al., 2026). At that scale, bio-inspired heuristics become relevant. Two families of algorithms are directly applicable. Discrete algorithms work on a binary string of open and closed flaps: ant colony optimization (ACO) has been applied to the 0/1 knapsack problem (Shi, 2006), and genetic algorithms use the same representation. Continuous swarm algorithms, such as particle swarm, grey wolf and whale optimization, can be applied to binary problems such as the knapsack problem through binarization (Cisternas-Caneo et al., 2026).

## 4.3 Technological Components

### Existing machines

The standard industrial solution for portioning loose, irregular crops products by weight is the multihead weigher, also called a combination weigher. Product is dropped onto a central dispersion table, often a vibrating cone, from which radial feeders spread it over a ring of pool hoppers and weighing hoppers. Each weighing hopper measures its contents, and a computer selects the combination of hoppers whose total is closest to the target weight (Del Castillo et al., 2017; Karuno & Nakahama, n.d.). A typical machine has about twenty hoppers (Karuno & Nakahama, n.d.). Manufacturers offer specialized versions for fresh produce and salads, where wet and sticky leaves, product flow, fast cleaning and seal integrity are explicitly mentioned as challenges. An industrial multihead weigher is not a good match for Growy for three reasons. First, it is built for high throughput with many hoppers, whereas Growy asks for a simple, robust and sustainable machine that does not use expensive or complex technology. Second, the investment cost of such systems is high, which makes them hard to apply for small and medium-sized companies. Third, vibrating feeders are designed for loose product that flows easily, and it has not been established that they can separate tangled microgreens (Ishida Europe, n.d.).

Our design borrows two principles from these machines. The weighing buckets in our machine are a small-scale version of weighing hoppers: each has its own load cell and a flap. The combination logic from section 4.2 is the same selection that multihead weighers perform. The main difference is how product reaches the buckets: instead of vibrating feeders, our machine uses a suction trunk, an expansion chamber and a passive branching driven by gravity.

# 5. Design and Technology

## 5.1 Concept design

### High-level overview

Growy currently packs microgreens and herbs by hand into small cardboard trays that must contain at least 11 g of product. About 20% of the trays need rework, mainly because of deviating weight and protruding twigs. Our concept is a portioning machine that transports a full crate of harvested microgreens and fills packaging trays. Growy asked for a machine that is simple, robust and durable. We start with the simplest version that could work, and we only add complexity when a failure mode actually shows up during testing.

The machine is a chain of eight elements (Figure 5.1):

1.  **Crate on a load cell:** A full crate of loose microgreens. A load cell under the crate measures how much product leaves it.

2.  **Suction trunk on an XYZ gantry:** A suction trunk with low, continuous suction moves over the crate and picks up the product layer by layer. The gentle suction pulls the tangled microgreens apart into small tufts.

3.  **Expansion chamber:** A wide chamber in which the air slows down so much that the microgreens are no longer carried along and drop out of the air stream.

4.  **Passive tipping valve:** A counterweighted flap below the chamber that releases portions of about 4 g, without any actuator.

5.  **Da Vinci branching:** A branching channel that distributes each portion by gravity over four outlets in a 2 x 2 arrangement.

6.  **Weighing buckets:** Four buckets, each with its own load cell and flap, that collect portions until they hold at least 11 g.

7.  **Adapter spout:** An exchangeable 3D-printed funnel per packaging type, so the rest of the machine stays standard.

8.  **Packaging tray:** One tray per weighing bucket, detected by a simple sensor.

    <img src="../assets/project-proposal/image2.png" style="width:6.03125in;height:3.92354in" />

### Figure 5.1. System overview of the portioning machine (proof of concept)

Two phenomena in nature inform the design. The elephant trunk inspires the suction trunk: the distance between mouth and microgreens, maneuverability of the trunk, structural changes that can manipulate air velocity (Schulz et al., 2021). Da Vinci's rule inspired branching. This rule states that the summed cross-section of the branches equals the cross-section of the trunk, which keeps the flow velocity roughly constant through the whole network (Figure 5.2).

<img src="../assets/project-proposal/image3.png" style="width:3.95793in;height:2.96667in" />

Figure 5.2. Branching according to Da Vinci's rule. (a) The sum of the branch cross-sections equals the cross-section of the trunk. (b) Spatial 2 x 2 branching in top view; the narrowest branch d_min is determined with a drop test and scaled back to the trunk using the rule.

The tipping valve under the expansion chamber works like the trickle valve below an industrial cyclone, a machine that separates powder or dust from air (Figure 5.3). The vacuum keeps the valve closed while product accumulates, and as soon as the weight of the portion overcomes the vacuum and the counterweight, the valve opens and then falls closed again. The portion size can be tuned by moving the counterweight.

<figure>
<img src="../assets/project-proposal/image4.png" style="width:6.29921in;height:2.83465in" />
<figcaption><p>Figure 5.3. Working principle of the passive tipping valve. (a) The vacuum Δp and the counterweight keep the valve closed while product accumulates. (b) As soon as the moment of the portion exceeds the closing moment, the valve opens. (c) The valve then falls back closed by itself.</p></figcaption>
</figure>

All modules are driven by a single microcontroller. (Figure 5.4) Because every weight in the machine is logged, the amount of product in transit follows directly from the mass balance: the mass that left the crate minus the sum of the weighing buckets.

<figure>
<img src="../assets/project-proposal/image5.png" style="width:6.29921in;height:3.10961in" />
<figcaption><p>Figure 5.4. Control and logging architecture. A single microcontroller reads five load cells (via HX711) and four sensors and drives the four flaps and the gantry.</p></figcaption>
</figure>

Out of scope for this proof of concept are harvesting and cutting, sealing and transporting the trays, food safety (food-grade materials, cleanability) and throughput. Growy's core problem is the weighing and portioning step, and speed only matters once the machine works consistently.

## 5.2 Suction trunk

### Functions and features

The suction trunk is the feeding module of the machine. It sucks-up loose microgreens out of the crate and delivers them to the expansion chamber in small amounts. The suction trunk will have a square-shaped opening, so it can be maneuvered effectively along the edges and corners of the crates. The suction trunk mounted on a Cartesian XYZ gantry moves over the crate and sucks up the microgreens layer by layer with low, continuous suction force. Because the suction force is low, the tube does not take a whole clump of microgreens at once but pulls small tufts off the surface, so detangling and dosing happen in the same step. This suction force will simultaneously prevent damage to the delicate microgreens during this process. In a first test with a household vacuum cleaner at low power, the tufts were already pulled apart sufficiently. The product is only carried by the air stream, which avoids the crushing and repetitive gripping that made an earlier automation attempt at Growy fail. In the first version the tube empties the crate at fixed heights; the crate load cell is installed from the start, so the trunk can later adjust its height to the measured amount of product without new hardware.

### Biomimicry details

The elements of the elephant trunk will be translated into our design. The critical distance between our suction trunk and microgreens will be calculated with a formula provided in Schulz et al. (2021) that is based on elephant trunk suction. Also, will our trunk be maneuverable inspired by the elephant's trunk. The shape of the opening of the hose will be adjustable, mimicking anatomical changes in the nostril radius in elephant trunks that manipulate air velocity.

### Technical specifications

The suction source is a fan or vacuum unit at a low setting. The hose and mouth must be wider than the smallest opening that tufts can pass without getting stuck (d_min, found with a drop test through 3D-printed hoses of different diameters). The working area covers one crate, provisionally a Euronorm crate of 600 x 400 mm. The final crate dimensions will be checked with Growy before the gantry is built. We will choose the fan and definitive mouth shape based on the suction tests, focusing on picking up small tufts without pulling up too much microgreens at once.

### Failure modes

Between suction and arrival in a bucket there is a delay, so microgreens can still be in transit when the weigh buckets are full. We assume the trunk simply stays in place: with continuous suction it digs a pit and loses contact with the product. If not, we can raise the trunk faster, empty the buckets faster, add buckets or slow down the supply. If the trunk takes up clumps instead of small tufts, we adjust h, the suction and the mouth shape. If the supply differs per layer, we let the trunk adjust its height using the crate load cell. A hose wider than d_min prevents blockages.

## 5.3 Branching

### Functions and features

The branching distributes microgreens from the tipping valve over four weighing buckets with two successive binary splits (Figure 5.2b). The four outlets sit in a 2 x 2 layout around the center, each above a bucket. This keeps the buckets close together, a deliberate choice for the SSP extension, where one common funnel under all four is enough (Section 5.4). Every path from inlet to outlet has the same length, bends and cross-sections, so no outlet is favored by the geometry; equal distribution still has to be confirmed by testing. The part is 3D-printed, which allows cheap changes after the tube drop test. The first version uses gravity only, with a mounting point for a vibration motor from the start. Modular connections allow testing the branching independently by hand-feeding the inlet.

**Biomimicry Details**\
Leonardo da Vinci observed that when a tree branches, the summed cross-sectional area of the daughter branches equals that of the parent branch (Eloy, 2011). Carvalho et al. (2017) show that this rule predicts the networks that transport organic components and minerals through plant leaves. Our microgreens are not a fluid, but they also have to be divided and transported effectively as a bulk flow of particles. If the total cross-section stays constant, the product keeps moving at the same speed through all levels. If it slowed down in the lower branches, product would pile up and could block the channel. A well-known alternative is Murray's law for blood vessels (Murray, 1926), but it is based on the least effort needed to pump a liquid, which does not apply to tufts falling by gravity, and it makes the flow about 21% slower per level. We therefore choose Da Vinci's rule. Unlike a tree, we design from the narrowest branch back to the inlet: d_min follows from the tube drop test and the rule gives all other diameters. Our channels are not perfectly round, so the rule only holds approximately; we check this in testing.

### Technical specifications

The channels are smooth, without steps at the joints, and steeper than the angle at which tufts start to slide on the printed surface (measured with a tilt test). Each outlet receives about 1g per valve portion. The minimum channel width d_min will be determined with the tube drop test, using real microgreens to check when they get stuck. The final channel dimensions, printing material and connections to the other modules will be chosen based on these results and adjusted if blockages occur.

### Evenness and failure modes

Evenness is measured with the four bucket load cells: in phase 2 (Section 5.6) we sprinkle microgreens in by hand and compare how much ends up in each of the four buckets. If microgreens gets stuck, we add the vibration motor to the divider and, if needed, make the channels wider. If one outlet always gets more than the others, we first check that the frame is level and the print has no steps, and otherwise switch to SSP. If air blows back up through the valve, we use a double valve that works as an airlock.

## 5.4 Weighing buckets without SSP

### Functions and features

<img src="../assets/project-proposal/image6.png" style="width:6.35417in;height:3.13681in" />The weighing buckets are the core of the proof of concept, because this is where the product is turned into a portion of the right weight. Each of the outlets ends in its own weighing bucket with a load cell and a flap. A bucket collects portions of about 1 g (one quarter of a 4 g valve portion) until it holds at least 11 g. The flap only opens when the bucket holds 11 g or more, and a packaging tray is present below it (Figure 5.5). The flap then stays open for a fixed time and closes again. If no tray is present, the bucket keeps collecting and acts as a buffer. This assumes the valve releases at most about 4 g per portion and the branching divides it evenly.

Figure 5.5. Control per weighing bucket. (a) Decision logic. (b) Illustrative mass history of one bucket; without a tray the bucket buffers (grey).

In the first version every bucket dumps directly into its own tray (Figure 5.6a): one threshold, one sensor check and one timer per bucket. Because the portions are small, a tray ends between 11 g and roughly one portion above it, within the accepted 11 to 15 g. The design is prepared for combining buckets later (Figure 5.6b). The machine then chooses which buckets to empty together into one tray, so that the total is between 11 and 15 g and as close to 11 g as possible. This is called a subset selection problem (SSP). Switching to SSP only requires one common funnel instead of four spouts, and new software.

<figure>
<img src="../assets/project-proposal/image7.png" style="width:5.88542in;height:2.57576in" />
<figcaption><p>Figure 5.6. (a) Direct dumping in the first version. (b) Combining as a subset selection problem (SSP), prepared as an extension. The masses shown are illustrative.</p></figcaption>
</figure>

**Technical specifications**\
Each bucket has a volume of about 0.35 l, equal to a full Growy tray, so even 15 g of dill fits. The load cells are read through HX711 amplifiers and logged to CSV (target resolution at least 0.1 g). The flap is opened by the microcontroller for a fixed time, and trays are detected with a microswitch or IR sensor. The load cells must be able to measure the weight of the bucket and its contents accurately, including portions above 11 g. The actuator, opening time and tray sensor will be selected and tested to make sure the bucket empties reliably when a tray is present.

**Biomimicry details**\
The bucket hardware is intentionally not biomimetic: a load cell and a flap are the simplest and most robust solution. The biomimicry sits in the decision logic of the SSP extension. For every bucket the machine decides: open or closed. This is a well-known type of puzzle (the knapsack problem), which industrial multihead weighers solve in every packing cycle (Karuno & Nakahama, n.d.; Section 4.2). Algorithms inspired by nature can solve it, for example ant colony optimisation, which copies how ants find the shortest path to food (Shi, 2006), and swarm algorithms based on flocks of birds or schools of fish (Cisternas-Caneo et al., 2026). We score a solution on giveaway (product above 11 g that Growy gives away for free) and on the number of underweight trays (Del Castillo et al., 2017). These algorithms only pay off with many buckets. Our four buckets give 16 possible combinations, which a microcontroller can simply all check in well under a millisecond. An industrial weigher with 20 to 40 heads has between a million and a trillion combinations (Jorda Mora et al., 2026), which is too many to check in time.

For the proof of concept this leads to a clear split. If SSP turns out to be needed, the machine itself checks all 16 combinations. The nature-inspired algorithms are tested in a computer simulation, where the logged bucket weights are used to imitate a machine with many more buckets. For smaller setups, checking all combinations gives the best possible answer, so we can measure how close each algorithm gets to it and from how many buckets it starts to pay off. The physical machine stays simple, while we still show the biomimetic potential of this module and how the concept scales to an industrial number of heads.

### Failure modes

The most important one is too much difference between the buckets, so that fewer than 80% of the trays pass. This decides whether we need SSP, and the logged bucket weights show why it happens. If product stays behind on the flap, we open the flap longer, use smoother surfaces or add a short vibration. If incoming portions disturb the load cell reading, we wait a moment before reading it. If a tray is detected wrongly, we switch to another type of sensor.

The first failure mode is the most important one, because it determines whether we need SSP at all. We do not set a hard limit on the spread in advance. Instead, the trigger is the success criterion itself: if fewer than 80% of the trays pass first time in direct dumping mode, the logged spread between the buckets explains why, and SSP is the prepared next step.

## 5.5 Packaging

**Functions and features\**
The packaging module is the interface between the standard machine and a customer's packaging. The adapter spout is a 3D-printed funnel under the flap of each bucket and the only part that depends on the packaging type: switching to other packaging means printing a different spout. This keeps the machine simple while it can serve different products, as Growy asked, and makes it adaptable to other customers (Section 8). Bags, which Growy is open to, would only need a different adapter but are outside the proof of concept. 

**Technical specifications**\
Growy's tray has an opening of 62 x 175 mm with a folded sealing rim of 8 mm on which no product may land. The spout outlet is therefore rectangular and smaller than the opening, with clearance from the rim, but not much smaller, because bulky dill fills the tray up to the rim before 11 g is reached. The walls are steep and smooth, the spout is low enough that tufts do not bounce over the rim but high enough to place a tray, and the mounting is tool-free. For SSP, one common funnel replaces the four spouts**.** The final outlet dimensions and spout height will be tested with dill, because its bulky shape makes it a useful test for preventing plants from reaching the sealing rim. The spout should be easy to remove and replace, so it can be adapted to other packaging sizes.

**Positioning the trays**\
In the first version trays are placed by hand in a 3D-printed nest under each spout, which positions the tray and supports its light walls; the tray sensor sits in the nest. As an extension, a conveyor belt moves the trays stepwise under the spouts (Plan A, Section 6), stopping when the sensors detect a tray. The flap logic does not change. Four spouts need two lanes, the SSP funnel one. If a conveyor belt is added, empty trays will need to be placed at the start of the belt, while filled trays can be removed at the end for inspection and sealing.

**Failure modes\**
If product lands on the sealing rim, we make the outlet narrower or the spout lower. If a tray deforms, the supporting nest prevents it. If a tray ends up in the wrong place on the conveyor, stops or guide rails keep it in position. If twigs stick out above the rim, we can adjust the spout to guide the microgreens towards the center of the tray. We will test whether this reduces the number of trays that need to be corrected before sealing.

## 5.6 Priority

We build in the order that removes the most risk for Growy first. Their main problem is packaging: about 20% of the trays have to be reworked, mainly because of deviating weight. The weighing bucket solves this, so we start there and work upstream towards the crate. A next module is only added once the previous one has passed its test (Figure 5.7). 

**Phase 1, single weighing bucket**:\
One bucket with an adapter spout fills one Growy tray, fed by hand. The test compares the tray weight with the bucket reading and checks the sealing rim. Even if nothing else works, this delivers a semi-automatic weighing station. 

**Phase 2, branching with four buckets:\**
After the tube drop test sets d_min, we print the branching and sprinkle product in by hand. Here two design decisions are made on data: SSP only if fewer than 80% of trays pass first time, vibration only if product stays behind.

**Phase 3, expansion chamber with tipping valve:\**
The tuft drop gives the settling velocity, which sets the chamber size. We check for consistent portions of about 4 g and no backflow.

**Phase 4, suction trunk with XYZ gantry:**\
The trunk comes last, because it is the most complex and least critical module. If it fails, the machine could still work with manual feeding (Plan C, Section 6).

**In parallel, suction test:\**
The suction test of the trunk, which determines h and the mouth shape, does not depend on the other modules and starts immediately, so its results are ready when phase 4 begins.

**Extension, conveyor belt:\**
Added only after the full chain works, as it adds throughput but does not change the weighing result. The conveyor belt will remain an optional extension until the main system has been tested successfully. We will confirm this priority with the team and keep the timeline in Section 6 consistent with this decision.

<figure>
<img src="../assets/project-proposal/image8.png" style="width:6.29921in;height:2.07134in" />
<figcaption><p>Figure 5.7. Order of development, with the governing test per phase and the success criterion (at least 80% of trays pass first time).</p></figcaption>
</figure>

This order works because the machine is modular: every module has its own mechanical interface, connector, code and test, so a failure in one never blocks testing of the others and pairs can work in parallel. The mechanical interfaces are the tipping valve outlet to the branching inlet (D0), the branching outlets to the weighing buckets, the bucket flap to the adapter spout, and the spout to the tray nest. Section 6 translates this order into a planning.

# 6. Project Planning

## 6.1 Detailed Timeline:

Our goal for our project is to develop a prototype that automates the collection, distribution, weighing and filling of microgreens into containers, while minimizing plant damage and allowing the system to be adapted to different microgreens.

As we’re currently in the 7th week of the minor, we will start our project planning from this week. The project time runs until the final demonstration in week 20. We will build and test the prototype in phases, starting with the weighing system and gradually adding more complex components. This allows us to test each subsystem separately and identify problems early. We will also order components with long shipping times as soon as their requirements are clear.

### Week 7-8: Final design:

- Work on and finalize the prototype design.

- Decide which components and materials we need for the subsystems.

- Plan the four phases: single weighing bucket, four weighing buckets with divider, expansion chamber with tipping valve, and suction trunk.

- Order important components as soon as their requirements are clear.

- Start testing the suction trunk and order important components.

### Week 9-10: Phase 1 - Single weighing bucket

- Build and test one weighing bucket with an adapter spout.

- Feed microgreens into it manually and check the weight and packaging.

- Continue testing the suction trunk.

— Week 11: Exam week 2 —

### Week 12-13: Phase 2 - Divider and four weighing buckets

- Build and test the divider, inspired by Leonardo da Vinci’s rule of trees.

- Connect it to four weighing buckets and feed microgreens into it manually.

- Check whether the microgreens are distributed evenly and whether anything gets stuck.

- Start building the XYZ positioning system and other parts of the suction trunk.

### Week 14: Midterm presentation:

- Present our progress and first test results.

- Check which parts work and which still need improvement.

- Decide whether our original design is still realistic.

### Week 15-16: Phase 3 - Expansion chamber, tipping valve + mock report:

- Build and test the expansion chamber and tipping valve.

- Connect them to the divider and weighing system.

- Test the combined system and document the results for the mock report.

— 2 Week Christmas Break —

### Week 17-18: Phase 4 - Suction trunk

- Build and test the suction trunk and XYZ positioning system.

- Connect the subsystems and test the complete process.

- Fix problems and improve reliability.

- Add the conveyor belt if time allows.

### Week 19: Final report:

- Put the finishing touches on our prototype.

- Finish the report and prepare the final demonstration and pitch.

### Week 20: Final demonstration and pitch

- Prepare for Design Defense Day

- Demonstrate the prototype and explain the design, test results and possible improvements.

## 6.2 Feasibility Checkpoints:

We will regularly check whether our design is realistic and within the available time, budget and technical possibilities.

**Plan A: Complete prototype:**<u>\
</u>A working system in which the suction trunk collects microgreens, the expansion chamber and tipping valve feed the divider, and the weighing buckets measure and release the correct portions. A conveyor belt is added if time allows.

**Plan B: Simplified prototype:**\
If some components are too difficult to build or combine, we will simplify them. For example, we could use a simpler divider or reduce the automation of the XYZ positioning system. Accurate weighing and portioning will remain the main priorities.

**Plan C: Basic working prototype:**\
If the complete system is not possible within the available time, we will focus on dividing, weighing and filling containers. Microgreens can be fed into the system manually, so the core functions can still be tested.

We will check feasibility at these points:

- **Week 8**: Check the design, budget and component availability, and order essential parts.

- **Week 10**: Evaluate the single weighing bucket and the first suction test.

- **Week 13**: Evaluate the branching and four weighing buckets, and check whether the suction trunk components are feasible.

- **Week 14**: Evaluate our progress during the midterm presentation and decide whether Plan A is still achievable or Plan B is needed.

- **Week 16**: Evaluate the combined weighing and distribution system. If the system is still too difficult or unreliable, switch to Plan C.

- **Week 18**: Check that the prototype is ready for the final demonstration.

At each checkpoint, we will look at what works, what still needs improvement, the availability of components and the time remaining for our prototype. We will also check whether our prototype properly meets Growy's main requirements, including portions of 11 to 15 grams, minimal plant damage and a clean sealing area.

# 7. Stakeholder Involvement 

## 7.1 Stakeholder Identification

The main stakeholder in our project is Growy, a vertical farm in Amsterdam that produces fresh herbs and microgreens. Growy is our main stakeholder, because our prototype is designed to improve their current process of portioning and packaging the microgreens after they’ve been harvested. Currently, this is still done manually, and Growy would like it to be automated like the rest of the process.

Besides Growy, other relevant stakeholders include the employees of Growy who work with the plants, technical experts who can advise us on the design and construction of the machine, and consumers who buy the final packaged products. Employees have practical knowledge of the current packaging process and can help identify problems that need to be solved. Technical experts can help us find and improve different technical solutions for our robot. Consumers are indirect stakeholders, because they expect fresh and undamaged products in correctly filled and sealed containers.

Other vertical farms are also potential stakeholders, as they may face similar challenges as Growy when portioning and packaging fresh herbs and microgreens. If our prototype is successful, the design could potentially be adapted to be used in other vertical farms as well.

## 7.2 Relation to Prototype:

Our prototype is designed to automate the process of collecting, portioning and packaging cut herbs and microgreens. Based on our meetings with Growy, the packaging states a minimum weight of 11 grams, which serves as our strict lower limit. From a business and profit perspective, 11 grams is the optimal target: we want to get as close to this 11-gram threshold as possible without ever going under it, thereby minimizing product giveaway and maximizing efficiency.

The machine should also handle the plants carefully, with as little damage as possible, preferably none. It is also important that no plant material gets caught between the container and its seal, as this could prevent the package from closing properly. Lastly, the machine must be food-safe and reliable.

Growy also stated that they prefer a simple, robust and sustainable design that does not use unnecessary energy or expensive and complex technology. Although packaging speed is also relevant, our main priority during the prototype phase is to develop a system that works correctly and consistently. Growy processes different types of herbs and microgreens, such as basil, parsley, dill and seasonal microgreens. Differences in the shape, size and fragility of these plants may affect how well the machine works. Ideally, our design should be suitable for different plant types.

## 7.3 Stakeholder Input

We have already discussed the current packaging process and the company's requirements during our meeting with Growy. This information provides a starting point for our design and helps us decide which features are most important. During the development process, we will focus on meeting Growy’s requirements and testing whether our design is suitable for the task.

During testing, we will measure the weight of each portion of microgreens to check whether it successfully reaches the 11-gram target without dropping below it. We will also check for plant damage, make sure the sealing area remains free of plant material, and evaluate whether the system works reliably and safely. In addition, we will consider energy use, simplicity and the durability of the components when choosing our design. Growy mentioned that the current process has a rejection rate of around 20%. We will therefore also keep track of how many packages do not meet the requirements and aim to reduce this percentage.

If possible, we will share our prototype and test results with Growy to receive feedback on its performance and identify any areas for improvements. Their feedback can help us adjust the design to better match the needs of the company. During the initial testing phase, we will prioritize reliability, correct portion sizes and minimal plant damage. Once our prototype works correctly, we will investigate ways to increase its speed while maintaining product quality and a low rejection rate.

# 8. Business potential 

The proposed system addresses the handling and portioning of entangled microgreens and herbs. Growy is currently the project’s first major stakeholder and provides the initial application context. According to information supplied by Growy products are manually packed into cardboard trays with a minimum target content of 11 g. Approximately 20% of trays require rework, primarily because of weight deviations and stems sticking out of the trey. These observations suggest a potential commercial opportunity. Furthermore, at Growy all production stages are automated except for placing the required product weight into each tray. This is currently performed manually. Automating these remaining tasks could reduce labour costs and the time spent correcting incorrectly filled trays.

**8.1 Commercial Development**\
A possible route to commercialization begins with a pilot at Growy. Performance would be compared with manual packing. If the pilot demonstrates operational value the design could be developed into a commercial machine with suitable food-contact materials, cleanable construction and appropriate safety provisions. Further trials could establish demand among other vertical farms and herb producers. Growy’s involvement provides a development opportunity rather than an existing sales commitment.

Revenue could subsequently arise from machine sales, installation, training, maintenance, and replacement parts. A complementary business model would offer tailored handling and portioning machines adapted to different products, target weights, and packaging formats.

## 8.2 Competing systems

Relevant competing systems include Yamato’s Automatic Diving Funnel (ADF) combined with a leafy-greens weigher, GNA’s multihead weighing and V80-S tray-filling line, and Ishida’s salad weighing and filling solutions. These systems address weighing and tray filling of lightweight leafy products. Yamato explicitly identifies microgreens as an application, so it would be inaccurate to state that none of the competitors is intended to handle microgreens. However, the reviewed descriptions do not establish that these systems can accept a full crate of entangled microgreens and actively separate the clumps and then reliably produce portions meeting the 11 g requirement without upstream preparation or manual intervention. Handling or compressing leafy products during filling is not equivalent to disentangling them before dosing. Performance with Growy’s product, packaging, and degree of entanglement therefore remains unverified in the material reviewed. This uncertainty also affects the cost comparison, since additional feeding or disentangling equipment may be required. Also Public prices for the relevant complete Yamato, GNA, and Ishida configurations have not been established. A defensible comparison therefore requires quotations based on the same specification

## 8.3 Cost estimate 

We estimated the cost of building the proof of concept from a complete bill of materials, priced on 16 October 2026 at Dutch and other EU web shops, including BTW and shipping (Section 14.1). In line with university policy, nothing is bought through Amazon. The minor provides a budget of €800, €200 per team member.

The complete machine (Plan A) costs about €745: €625 for parts, €52 for shipping and a 10% contingency on top. This leaves about €55 of the budget. Spare parts for the components most likely to fail, such as servos, a load cell and the microcontroller, are included in the parts list itself. The core that addresses Growy's main problem, the weighing buckets and the branching fed by hand (Plan C), costs about €534. Adding the expansion chamber and tipping valve (Plan B) brings this to €569 (Table 14.1). Because we build and buy in the order of Section 5.6, the parts for the gantry are only ordered once the core works.

Three choices keep the full machine within budget. First, the motors, controller board, power supply, wheels and belts for the gantry come from a second-hand 3D printer of about €120, while the same parts cost about €205 new. Second, the makerspace provides PLA, a vacuum cleaner, a reference scale and tools, and Growy provides the crate and the packaging trays. Third, simple parts such as the cable chain, belt tensioners and the bypass valve that sets the suction are 3D-printed. Including these donated and reused parts, the prototype has a market value of about €858.

Most of the cost sits in generic parts: the aluminum frame, the gantry and the fasteners (Table 14.2). The weighing principle itself is cheap: the parts bought for the four weighing buckets, namely load cells, amplifiers and servos, cost about €67. The main open risk is whether the university reimburses a second-hand purchase without an invoice. A few small items are not yet priced and are covered by the contingency (Section 14.1).

# 9. Envisioned Test Setup 

## 9.1 Test philosophy

We evaluate the machine only on what it delivers: what ends up in the weigh buckets and in the packaging trays. We do not need a separate test rig, because the design already measures everything we need. Every weight in the machine is logged with a timestamp (Section 5.1), and every module can be fed by hand and tested on its own (Section 5.6). This gives four places where we measure:

- **Bucket load cells:** The main measurement point. These show the portion size and how evenly the branching divides the product.

- **Crate load cell and mass balance:** This shows how much product leaves the crate. Together with the buckets it shows how much product is still on its way.

- **Filled tray:** The final result as Growy sees it: weight, sealing rim, protruding twigs and damage.

- **Difference between tray and bucket:** Not all product necessarily leaves the bucket when it dumps. If the tray weighs less than the bucket reading, product stayed behind on the flap or in the spout. This difference also checks whether the bucket load cells are accurate.

Every test result is linked to a failure mode with a prepared intervention in Chapter 5. A test therefore does not only tell whether a module works, but also which intervention to apply when it does not.

## 9.2 Acceptance criteria

A tray passes when it meets all four criteria:

- **Weight:** The net weight is between 11 and 15 g, measured on an independent reference scale with a resolution of 0.1 g. The bucket reading is never used as the final weight, because not all product may have left the bucket.

- **Sealing rim:** No plant material on the 8 mm sealing rim.

- **Twigs:** No twigs sticking out above the rim, so the tray can go into the sealing machine without rework.

- **Damage:** A damage score below 2 (see below).

The project succeeds when at least 80% of the trays pass first time, which equals Growy’s current manual process, where about 20% of the trays need rework. Giveaway, the mass above 11 g, is reported separately and is not a pass or fail criterion. A weight close to 11 g is better for Growy's margin, but any weight between 11 and 15 g passes.

Damage is scored visually by the team on a three-point scale: 0 means no visible damage, 1 means light damage such as creased leaves and 2 means clear damage such as bruised or broken leaves or visible sap. Only a score of 2 counts as a fail. To keep the scoring consistent, we fill one reference tray by hand on every test day and score it in the same way.

## 9.3 Test levels

We test from small to large. Each level answers a different question:

**Component tests**\
These measure one property that we need to dimension a part, before that part is built. The question is: which size does the part need?

- **Tube drop test**: We drop tufts through 3D-printed tubes of different diameters and see which ones get stuck. The result is d_min, which sets the narrowest branch and the hose diameter. 

- **Tuft drop test**: We measure the settling velocity of a tuft, which is how fast a tuft falls. The result sets the size of the expansion chamber.

- **Tilt test**: We tilt a printed surface until tufts start to slide. The result is the minimum angle of the channels.

- **Suction test**: We measure how much product is picked up at different distances. The result is the nozzle-to-product distance h and the mouth shape. This test starts immediately and does not depend on other modules.

**Module tests**\
These test one built module on its own, fed by hand, on the seam at its output. They follow the phases of Section 5.6, and we only add the next module once the previous one has passed. The question is: does this module do what it should, before we connect the next one?

**Phase 1, single weighing bucket:\**
We check the pass rate of the filled trays and the difference between tray and bucket. Product left behind or on the rim leads to the interventions in Sections 5.4 and 5.5.

**Phase 2, branching with four buckets:\**
We compare the four bucket weights after a fixed amount of input and check the pass rate. If fewer than 80% pass, we simulate SSP on the logged data. If one bucket lags behind, we add the vibration motor.

**Phase 3, expansion chamber with tipping valve:**\
We measure how much the summed bucket weights increase per valve opening. We tune the portion size with the counterweight. If the product moves upward, we add a double valve as airlock.

**Phase 4, suction trunk with XYZ gantry:\**
We check that the crate weight decreases evenly per layer, and how much product is still in transit when the buckets are full. If the supply is uneven, we add height control.

**System test**\
This runs the whole chain from crate to tray (Plan A or B), or from manual feeding to tray (Plan C). We judge it on the acceptance criteria with at least 50 trays per product. The result is the pass rate with a 95% confidence interval, and the project is a success if it is at least 80%.

**End user feedback**\
This collects Growy's opinion throughout the project (Section 9.6).

## 9.4 Sample size and test material

A pass rate measured on a few trays is not very reliable. The uncertainty in a measured fraction p over n trays is about 1.96 · √(p(1 − p)/n)\[kn25.1\]\[kn25.2\] for a 95% confidence interval. At p = 0.8, this is about ±18 percentage points for 20 trays and about ±11 percentage points for 50 trays. To claim with confidence that at least 80% of the trays pass, a test of 50 trays therefore needs a measured pass rate of about 88% or more.

We test at least 20 trays per module test and at least 50 trays per product in the system test, and we always report the pass rate together with its confidence interval. For the evenness of the branching, we report the difference between the four buckets, without a fixed limit in advance. The 80% criterion decides whether we move to SSP.

We test with real Growy products, and with two products that represent the extremes: dill, the bulkiest product and the hardest case for the spout and the sealing rim, and one fine microgreen, the hardest case for accuracy and blockages. Other products are future work.

Fifty trays of at least 11 g need more than 550 g of product per product type. To limit the amount, we pass a smaller batch through the machine several times. This is a limitation of our setup, because repeated passes can damage the product and change how it behaves. We therefore score damage only on the first pass of fresh product, and use reused batches only for weight, sealing rim and distribution. We record the number of passes per batch and replace a batch once it visibly deteriorates.

## 9.5 Data logging

Every test produces two logs that can be linked afterwards:

- **Machine log:** The microcontroller writes all five load cells with a timestamp to a CSV file on a laptop. Every flap opening is logged as an event with the bucket number.

- **Test log per tray:** For every filled tray we record the date and time, tray ID, bucket number, product, batch, number of passes, bucket reading, weight on the reference scale, product on the sealing rim (yes or no), twigs above the rim (yes or no) and damage score

We link each tray to the machine log through its bucket number and flap opening. This lets us analyze afterwards the difference between tray and bucket and between the four buckets, and simulate SSP on the logged weights before we build it.

## 9.6 End user feedback

Growy is the end user of the machine, so their judgement of the results counts as much as our measurements. A physical visit at every checkpoint is not realistic, so we share our results with a video, a photo report and a call. To get feedback early instead of only at the end, the moments follow the order of development and the checkpoints in Section 6:

- **Week 8:** the acceptance criteria and this test plan, together with the open questions on the weight range, the baseline, test product, a crate and packaging trays.

- **Week 10:** a video and photos of phase 1, one weigh bucket filling a real Growy tray. This directly addresses their problem with weight and the sealing rim.

- **Week 14:** the branching with four weighing buckets and the first pass rates, around the midterm presentation.

- **Week 16:** the first tests of the complete chain.

- **Week 20:** an invitation to the final demonstration.

Every feedback point is recorded and linked either to an acceptance criterion, which is then adjusted, or to a failure mode, whose prepared intervention is then applied. Feedback is thus processed by the same mechanism as the measured data: we only change the design when a failure mode shows up, either in the data or in Growy's judgement. At the next checkpoint we report back what we did with each point.

# 10. Conclusion

In conclusion, we aim to create a robot that can accurately proportion and package microgreens, and potentially other crops, after harvest for Growy. To achieve this, our robot consists of four subsystems. Firstly, a suction trunk will systematically suck up tufts of individual microgreens from a crate with low and consistent air velocity. This process is inspired by an elephant’s trunk and will give a consistent supply of microgreens to the next subsystem, whilst decluttering and not damaging the microgreens. The next subsystem is a wide chamber in which the air slows down so that the microgreens drop out of the air stream into the third subsystem. Here, a da Vinci's rule inspired divider will divide the microgreens equally amongst different spouts that lead to weighing buckets. The weighing buckets will weigh the amount of microgreens filling the bucket and open when the desired amount of microgreens is reached. Then, the microgreens that are correctly proportioned will land into the packaging. This robot will completely automize the processing chain from cultivation to packaging for our stakeholder Growy. This can potentially decrease processing costs and increase processing efficiency. Additionally, our robot can contribute to innovation within vertical farming. This is relevant because vertical farms produce local, sustainable, weather and climate independent, pesticide-free food all year round.

## 10.1 Future Directions: 

For our robot to be used by Growy, it needs to be food safe. However, food safety is out of scope for our project. Therefore, different material design choices can be made in the future to make our robot food safe. Another opportunity for development is the scalability of our robot. Our robot currently has four outlets, however upscaling this to more outlets can increase the productivity of our robot. Lastly, when creating this robot, speed is not one of our main priorities. Given this and the low and continuous suction force of our robot, we expect a slow processing speed. Subsequently, there will be gains to be made in increasing the speed of our robot. Upscaling our robot and acceleration processing speed, might aid to upscale the vertical farm too.

# 13. References

- Al-Kodmany, K. (2018). The vertical farm: A review of developments and implications for the vertical city. *Buildings*, 8(2), 24. <https://doi.org/10.3390/buildings8020024>

- Bader, F., & Rahimifard, S. (2018). Challenges for industrial robot applications in food manufacturing. In *Proceedings of the 2nd International Symposium on Computer Science and Intelligent Control (ISCSIC '18)*, Article 37. ACM. <https://doi.org/10.1145/3284557.3284723>

- Baumont de Oliveira, F. J., Ferson, S., Dyer, R. A. D., Thomas, J. M. H., Myers, P. D., & Gray, N. G. (2022). How high is high enough? Assessing financial risk for vertical farms using imprecise probability. *Sustainability*, 14(9), 5676. <https://doi.org/10.3390/su14095676>

- Benke, K., & Tomkins, B. (2017). Future food-production systems: Vertical farming and controlled-environment agriculture. *Sustainability: Science, Practice and Policy*, 13(1), 13-26. <https://doi.org/10.1080/15487733.2017.1394054>

- Carvalho, M. R., Turgeon, R., Owens, T., & Niklas, K. J. (2017). The scaling of the hydraulic architecture in poplar leaves. *New Phytologist*, *214*(1), 145–157. <https://doi.org/10.1111/nph.14385>

- Cisternas-Caneo, F., Crawford, B., Mendoza, J., Lanza-Gutiérrez, J. M., Barrera-García, J., & Soto, R. (2026). Chaotic regulation of exploration and exploitation in bio-inspired swarm intelligence for combinatorial optimization. *Biomimetics*, 11(8), 540. <https://doi.org/10.3390/biomimetics11080540>

- Del Castillo, E., Beretta, A., & Semeraro, Q. (2017). Optimal setup of a multihead weighing machine. *European Journal of Operational Research*, 259(1), 384-393. <https://doi.org/10.1016/j.ejor.2016.10.017>

- Despommier, D. (2010). *The vertical farm: Feeding the world in the 21st century*. Thomas Dunne Books.

- Graamans, L., Baeza, E., van den Dobbelsteen, A., Tsafaras, I., & Stanghellini, C. (2018). Plant factories versus greenhouses: Comparison of resource use efficiency. *Agricultural Systems*, 160, 31-43. <https://doi.org/10.1016/j.agsy.2017.11.003>

- Ishida Europe. (n.d.). *Fresh food weighers*. https://www.ishidaeurope.com/en/products/weighing-machines/specialised-multihead-weighers/fresh-food-weighers/

- Jorda Mora, I., Juan, A. A., & Garrido, N. (2026). A classification-based algorithm for deterministic item packing in multihead weighers. SSRN preprint. https://doi.org/10.2139/ssrn.6760518

- Karuno, Y., & Nakahama, O. (n.d.). A requirement for the number of items in a package produced by multi-head weighers. IEEE. <https://ieeexplore.ieee.org/abstract/document/8571541>

- Kneafsey, M., Venn, L., Schmutz, U., Balázs, B., Trenchard, L., Eyden-Wood, T., Bos, E., Sutton, G., & Blackett, M. (2013). *Short food supply chains and local food systems in the EU: A state of play of their socio-economic characteristics* (JRC Scientific and Policy Reports, EUR 25911 EN). Publications Office of the European Union.

- Kozai, T., Niu, G., & Takagaki, M. (Eds.). (2019). *Plant factory: An indoor vertical farming system for efficient quality food production* (2nd ed.). Academic Press.

- Kyriacou, M. C., Rouphael, Y., Di Gioia, F., Kyratzis, A., Serio, F., Renna, M., De Pascale, S., & Santamaria, P. (2016). Micro-scale vegetable production and the rise of microgreens. *Trends in Food Science & Technology*, 57, 103-115. <https://doi.org/10.1016/j.tifs.2016.09.005>

- Murray, C. D. (1926). The physiological principle of minimum work: I. The vascular system and the cost of blood volume. Proceedings of the National Academy of Sciences, 12(3), 207-214. <https://doi.org/10.1073/pnas.12.3.207>

- Schulz, A. K., Ning Wu, J., Ha, S. Y. S., Kim, G., Braccini Slade, S., Rivera, S., Reidenberg, J. S., & Hu, D. L. (2021). Suction feeding by elephants. Journal of the Royal Society Interface, 18(179), 20210215. <https://doi.org/10.1098/rsif.2021.0215>

- Shi, H. (2006). Solution to 0/1 knapsack problem based on improved ant colony algorithm. In *2006 IEEE International Conference on Information Acquisition* (pp. 1062-1066). <https://doi.org/10.1109/ICIA.2006.305887>

- Turner, E. R., Luo, Y., & Buchanan, R. L. (2020). Microgreen nutrition, food safety, and shelf life: A review. *Journal of Food Science*, 85(4), 870-882. <https://doi.org/10.1111/1750-3841.15049>

- van Delden, S. H., SharathKumar, M., Butturini, M., et al. (2021). Current status and future challenges in implementing and upscaling vertical farming systems. *Nature Food*, 2(12), 944-956. <https://doi.org/10.1038/s43016-021-00402-w>

- Wang, Z., Hirai, S., & Kawamura, S. (2022). Challenges and opportunities in robotic food handling: A review. *Frontiers in Robotics and AI*, 8, 789107. <https://doi.org/10.3389/frobt.2021.789107>

- **Pouliquen, O. (1999).** Scaling laws in granular flows down rough inclined planes. *Physics of Fluids, 11*(3), 542–548. <https://doi.org/10.1063/1.869928>

- **Jop, P., Forterre, Y., & Pouliquen, O. (2005).** Crucial role of sidewalls in granular surface flows: consequences for the rheology. *Journal of Fluid Mechanics, 541*, 167–192. <https://doi.org/10.1017/S0022112005005987>

# 14. Appendices

## 14.1 Bill of materials and cost estimate

This section gives the detailed cost estimate behind Section 8.3. All prices include VAT and were checked on 16 October 2026. The plans follow Section 6.2 and the phases of Section 5.6: Plan C covers phases 1 and 2, Plan B adds phase 3 and Plan A adds phase 4. Totals are cumulative. Market value counts only what physically ends up in the prototype, including donated, reused and printed parts. Tools from the makerspace are not counted.

**Table 14.1.** Cost per plan (cumulative), including shipping and a 10% contingency.

|  | **Plan C (phases 1-2)** | **Plan B (+ phase 3)** | **Plan A (+ phase 4)** |
|----|---:|---:|---:|
| Parts | €458.93 | €471.68 | €625.04 |
| Shipping | €26.07 | €46.02 | €52.01 |
| Subtotal | €485.00 | €517.70 | €677.05 |
| Contingency (10%) | €48.50 | €51.77 | €67.70 |
| **Total** | **€533.50** | **€569.47** | **€744.75** |
| **Remaining of €800 budget** | **€266.50** | **€230.53** | **€55.24** |

Outside these totals: optional failure-mode interventions and the fallback controller board (€47.90), the conveyor belt extension (€26.21, excluding the belt itself, which is not yet priced) and a crimping tool paid from the makerspace budget (€14.50).

**Table 14.2.** Cost to pay and market value per module (Plan A).

| **Module**                          |  **To pay** | **Market value** |
|-------------------------------------|------------:|-----------------:|
| Control and power                   |      €42.25 |           €77.00 |
| Weighing buckets                    |      €67.00 |           €67.00 |
| Packaging (spout and nest)          |      €10.00 |           €10.00 |
| Branching                           |          \- |               \- |
| Expansion chamber and tipping valve |      €12.75 |           €12.75 |
| Suction trunk and gantry            |     €150.47 |          €285.82 |
| Crate                               |      €15.25 |           €30.92 |
| Frame (tower)                       |      €52.84 |           €52.84 |
| Frame (gantry)                      |      €93.40 |           €93.40 |
| Fasteners                           |      €79.75 |           €94.75 |
| Cabling and connectors              |      €72.38 |           €72.38 |
| Printing material                   |          \- |           €61.47 |
| Test material                       |      €28.95 |               \- |
| **Total**                           | **€625.04** |      **€858.33** |

**Table 14.3.** Bill of materials. Source: Buy = bought new; Donor printer = taken from the second-hand 3D printer; 3D-printed = printed in PLA from the makerspace. Plan: the first plan that needs the part.

<table>
<colgroup>
<col style="width: 6%" />
<col style="width: 29%" />
<col style="width: 5%" />
<col style="width: 8%" />
<col style="width: 9%" />
<col style="width: 12%" />
<col style="width: 9%" />
<col style="width: 18%" />
</colgroup>
<thead>
<tr>
<th><strong>ID</strong></th>
<th><strong>Item</strong></th>
<th style="text-align: right;"><strong>Qty</strong></th>
<th style="text-align: right;"><strong>Unit</strong></th>
<th style="text-align: right;"><strong>Total</strong></th>
<th><strong>Source</strong></th>
<th><strong>Plan</strong></th>
<th><strong>Supplier</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td colspan="8"><strong>Control and power</strong></td>
</tr>
<tr>
<td>E1</td>
<td>ESP32 DevKit microcontroller (1 spare)</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">€9.00</td>
<td style="text-align: right;">€18.00</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E11</td>
<td>Power supply (from donor; reference Mean Well LRS-150-24)</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€26.25)</td>
<td>Donor printer</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E12</td>
<td>Step-down converter to 5 V, 5 A (servo rail and logic rail)</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">€3.00</td>
<td style="text-align: right;">€6.00</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E16</td>
<td>Emergency stop button (NC)</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">€5.50</td>
<td style="text-align: right;">€5.50</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E17a</td>
<td>IEC C14 mains inlet with fuse holder</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€2.50)</td>
<td>Donor printer</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E17b</td>
<td>Mains rocker switch</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€0.50)</td>
<td>Donor printer</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E17c</td>
<td>Fuse 5x20 mm, 2 A (1 spare)</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">€0.40</td>
<td style="text-align: right;">€0.80</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E17d</td>
<td>Mains cable Schuko to C13</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€5.50)</td>
<td>Donor printer</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E22</td>
<td>Perfboard 9 x 15 cm</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">€2.50</td>
<td style="text-align: right;">€5.00</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E24</td>
<td>Wago 221 lever connectors</td>
<td style="text-align: right;">6</td>
<td style="text-align: right;">€0.70</td>
<td style="text-align: right;">€4.20</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E25</td>
<td>USB cable (micro-USB)</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">€2.75</td>
<td style="text-align: right;">€2.75</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>P10</td>
<td>Enclosures for controller and gantry board</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td>3D-printed</td>
<td>C</td>
<td></td>
</tr>
<tr>
<td colspan="8"><strong>Weighing buckets</strong></td>
</tr>
<tr>
<td>E2</td>
<td>HX711 load cell amplifier (4 buckets, 1 crate, 1 spare)</td>
<td style="text-align: right;">6</td>
<td style="text-align: right;">€2.00</td>
<td style="text-align: right;">€12.00</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E3</td>
<td>Bar load cell 1 kg (4 buckets, 1 spare)</td>
<td style="text-align: right;">5</td>
<td style="text-align: right;">€5.00</td>
<td style="text-align: right;">€25.00</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E5</td>
<td>MG90S metal-gear micro servo (2 spare)</td>
<td style="text-align: right;">6</td>
<td style="text-align: right;">€5.00</td>
<td style="text-align: right;">€30.00</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>P3</td>
<td>Weighing buckets with flap and servo mount</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td>3D-printed</td>
<td>C</td>
<td></td>
</tr>
<tr>
<td colspan="8"><strong>Packaging (spout and nest)</strong></td>
</tr>
<tr>
<td>E6</td>
<td>IR reflection sensor TCRT5000 (1 spare)</td>
<td style="text-align: right;">5</td>
<td style="text-align: right;">€2.00</td>
<td style="text-align: right;">€10.00</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>G1</td>
<td>Growy packaging trays</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td>Growy</td>
<td>C</td>
<td>Growy</td>
</tr>
<tr>
<td>P4</td>
<td>Adapter spouts per packaging type</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td>3D-printed</td>
<td>C</td>
<td></td>
</tr>
<tr>
<td>P5</td>
<td>Tray nests with IR sensor mount</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td>3D-printed</td>
<td>C</td>
<td></td>
</tr>
<tr>
<td>P6</td>
<td>Common SSP funnel</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td>3D-printed</td>
<td>C</td>
<td></td>
</tr>
<tr>
<td colspan="8"><strong>Branching</strong></td>
</tr>
<tr>
<td>E13</td>
<td>Step-down converter to 12 V (only with a 24 V supply)</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">€3.00</td>
<td style="text-align: right;">€3.00</td>
<td>Buy</td>
<td>Optional</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E14a</td>
<td>MOSFET switch module for vibration motor</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">€2.00</td>
<td style="text-align: right;">€2.00</td>
<td>Buy</td>
<td>Optional</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E14b</td>
<td>Flyback diode 1N4007</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">€0.10</td>
<td style="text-align: right;">€0.20</td>
<td>Buy</td>
<td>Optional</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E15</td>
<td>12 V DC vibration motor</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">open</td>
<td style="text-align: right;">open</td>
<td>Buy</td>
<td>Optional</td>
<td></td>
</tr>
<tr>
<td>P1</td>
<td>Test tubes for the tube drop test</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td>3D-printed</td>
<td>C</td>
<td></td>
</tr>
<tr>
<td>P2</td>
<td>Da Vinci branching, 2 x 2</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td>3D-printed</td>
<td>C</td>
<td></td>
</tr>
<tr>
<td colspan="8"><strong>Expansion chamber and tipping valve</strong></td>
</tr>
<tr>
<td>O1b</td>
<td>Acrylic sheet 500 x 500 x 3 mm, laser-cut</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">€12.75</td>
<td style="text-align: right;">€12.75</td>
<td>Buy</td>
<td>B</td>
<td>Kunststofshop.nl</td>
</tr>
<tr>
<td>O2</td>
<td>Fine stainless steel mesh, about 1 mm</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">open</td>
<td style="text-align: right;">open</td>
<td>Buy</td>
<td>B</td>
<td></td>
</tr>
<tr>
<td>P7</td>
<td>Tipping valve with counterweight (and second valve as airlock)</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td>3D-printed</td>
<td>B</td>
<td></td>
</tr>
<tr>
<td>X1</td>
<td>Acrylic adhesive</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">open</td>
<td style="text-align: right;">open</td>
<td>Buy</td>
<td>B</td>
<td></td>
</tr>
<tr>
<td colspan="8"><strong>Suction trunk and gantry</strong></td>
</tr>
<tr>
<td>D1</td>
<td>Second-hand 3D printer as parts donor (e.g. Creality CR-10S)</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">€120.00</td>
<td style="text-align: right;">€120.00</td>
<td>Buy</td>
<td>C</td>
<td>Marktplaats</td>
</tr>
<tr>
<td>E10</td>
<td>Endstop microswitch module</td>
<td style="text-align: right;">3</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€6.00)</td>
<td>Donor printer</td>
<td>A</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E26</td>
<td>Cable chain</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td>3D-printed</td>
<td>A</td>
<td></td>
</tr>
<tr>
<td>E7</td>
<td>BTT SKR Mini E3 V3 controller (fallback)</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">€33.50</td>
<td style="text-align: right;">€33.50</td>
<td>Buy</td>
<td>Optional</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E8a</td>
<td>NEMA 17 stepper motor</td>
<td style="text-align: right;">3</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€31.50)</td>
<td>Donor printer</td>
<td>A</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E8b</td>
<td>Stepper motor cable</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€10.00)</td>
<td>Donor printer</td>
<td>A</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E9a</td>
<td>NEMA 17 stepper motor, Z axis</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€10.50)</td>
<td>Donor printer</td>
<td>A</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E9b</td>
<td>Lead screw TR8x2, 300 mm</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€10.50)</td>
<td>Donor printer</td>
<td>A</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E9c</td>
<td>Lead screw nut TR8x2</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€2.00)</td>
<td>Donor printer</td>
<td>A</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E9d</td>
<td>Flexible coupling 5 to 8 mm</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€2.50)</td>
<td>Donor printer</td>
<td>A</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>M10</td>
<td>NEMA 17 motor mount for V-slot</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€14.40)</td>
<td>Donor printer</td>
<td>A</td>
<td>GRobotronics</td>
</tr>
<tr>
<td>M4</td>
<td>V-slot gantry plate set with 4 wheels</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€39.60)</td>
<td>Donor printer</td>
<td>A</td>
<td>GRobotronics</td>
</tr>
<tr>
<td>M5a</td>
<td>POM V-wheel with bearings</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€3.20)</td>
<td>Donor printer</td>
<td>A</td>
<td>GRobotronics</td>
</tr>
<tr>
<td>M5b</td>
<td>Eccentric spacer</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€0.80)</td>
<td>Donor printer</td>
<td>A</td>
<td>GRobotronics</td>
</tr>
<tr>
<td>M5c</td>
<td>Shims M5</td>
<td style="text-align: right;">20</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€2.40)</td>
<td>Donor printer</td>
<td>A</td>
<td>GRobotronics</td>
</tr>
<tr>
<td>M6</td>
<td>GT2 timing belt 6 mm, 5 m</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">€12.50</td>
<td style="text-align: right;">€12.50</td>
<td>Buy</td>
<td>A</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M7</td>
<td>GT2 pulley 20T</td>
<td style="text-align: right;">3</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€8.70)</td>
<td>Donor printer</td>
<td>A</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M8</td>
<td>GT2 idler 20T</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€12.80)</td>
<td>Donor printer</td>
<td>A</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M9</td>
<td>Belt tensioner</td>
<td style="text-align: right;">3</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td>3D-printed</td>
<td>A</td>
<td></td>
</tr>
<tr>
<td>O5a</td>
<td>Vacuum cleaner with adjustable suction</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€100.45)</td>
<td>Makerspace</td>
<td>A</td>
<td>Bol.com</td>
</tr>
<tr>
<td>O6</td>
<td>Flexible vacuum hose 32 mm (per m)</td>
<td style="text-align: right;">3</td>
<td style="text-align: right;">€5.99</td>
<td style="text-align: right;">€17.97</td>
<td>Buy</td>
<td>A</td>
<td>mijnOnderdelenhuis.nl</td>
</tr>
<tr>
<td>P8</td>
<td>Trunk mouth and hose couplings</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td>3D-printed</td>
<td>A</td>
<td></td>
</tr>
<tr>
<td>P9</td>
<td>Bypass valve for suction control</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td>3D-printed</td>
<td>A</td>
<td></td>
</tr>
<tr>
<td colspan="8"><strong>Crate</strong></td>
</tr>
<tr>
<td>E4</td>
<td>Bar load cell 10 kg</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">€5.00</td>
<td style="text-align: right;">€5.00</td>
<td>Buy</td>
<td>A</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>O4</td>
<td>Plywood sheet 1220 x 610 x 9 mm (crate scale plate)</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">€10.25</td>
<td style="text-align: right;">€10.25</td>
<td>Buy</td>
<td>A</td>
<td>Hornbach</td>
</tr>
<tr>
<td>O7</td>
<td>Euronorm crate 600 x 400 x 170 mm</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€15.67)</td>
<td>Growy</td>
<td>A</td>
<td>Logistiekconcurrent.nl</td>
</tr>
<tr>
<td colspan="8"><strong>Frame (tower)</strong></td>
</tr>
<tr>
<td>M3a</td>
<td>Slot profile 2020, 1000 mm</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">€6.40</td>
<td style="text-align: right;">€25.60</td>
<td>Buy</td>
<td>C</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M3b</td>
<td>Slot profile 2020, 300 mm</td>
<td style="text-align: right;">12</td>
<td style="text-align: right;">€2.27</td>
<td style="text-align: right;">€27.24</td>
<td>Buy</td>
<td>C</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td colspan="8"><strong>Frame (gantry)</strong></td>
</tr>
<tr>
<td>M1a</td>
<td>V-slot profile 2040, 800 mm</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">€11.70</td>
<td style="text-align: right;">€23.40</td>
<td>Buy</td>
<td>A</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M1b</td>
<td>V-slot profile 2040, 700 mm</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">€10.30</td>
<td style="text-align: right;">€10.30</td>
<td>Buy</td>
<td>A</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M1c</td>
<td>V-slot profile 2040, 500 mm</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">€7.50</td>
<td style="text-align: right;">€30.00</td>
<td>Buy</td>
<td>A</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M2a</td>
<td>V-slot profile 2020, 700 mm</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">€6.10</td>
<td style="text-align: right;">€12.20</td>
<td>Buy</td>
<td>A</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M2b</td>
<td>V-slot profile 2020, 800 mm</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">€6.90</td>
<td style="text-align: right;">€13.80</td>
<td>Buy</td>
<td>A</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M2c</td>
<td>V-slot profile 2020, 400 mm</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">€3.70</td>
<td style="text-align: right;">€3.70</td>
<td>Buy</td>
<td>A</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td colspan="8"><strong>Fasteners</strong></td>
</tr>
<tr>
<td>M11</td>
<td>Corner bracket 2020</td>
<td style="text-align: right;">40</td>
<td style="text-align: right;">€0.70</td>
<td style="text-align: right;">€28.00</td>
<td>Buy</td>
<td>C</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M12</td>
<td>T-nut M5, slot 6</td>
<td style="text-align: right;">100</td>
<td style="text-align: right;">€0.12</td>
<td style="text-align: right;">€12.00</td>
<td>Buy</td>
<td>C</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M13a1</td>
<td>Socket head screw M5 x 8</td>
<td style="text-align: right;">100</td>
<td style="text-align: right;">€0.07</td>
<td style="text-align: right;">€7.00</td>
<td>Buy</td>
<td>C</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M13a2</td>
<td>Socket head screw M5 x 10</td>
<td style="text-align: right;">100</td>
<td style="text-align: right;">€0.07</td>
<td style="text-align: right;">€7.00</td>
<td>Buy</td>
<td>C</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M13a3</td>
<td>Socket head screw M5 x 12</td>
<td style="text-align: right;">100</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€7.00)</td>
<td>Donor printer</td>
<td>C</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M13a4</td>
<td>Socket head screw M5 x 16</td>
<td style="text-align: right;">100</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€8.00)</td>
<td>Donor printer</td>
<td>C</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M13b</td>
<td>Socket head screw M3 x 8</td>
<td style="text-align: right;">100</td>
<td style="text-align: right;">€0.13</td>
<td style="text-align: right;">€13.00</td>
<td>Buy</td>
<td>C</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M14</td>
<td>Heat-set insert M3 (bag of 20)</td>
<td style="text-align: right;">3</td>
<td style="text-align: right;">€2.75</td>
<td style="text-align: right;">€8.25</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>M15</td>
<td>Ball bearing 623ZZ</td>
<td style="text-align: right;">10</td>
<td style="text-align: right;">€0.45</td>
<td style="text-align: right;">€4.50</td>
<td>Buy</td>
<td>C</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M16</td>
<td>Levelling feet</td>
<td style="text-align: right;">8</td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td>3D-printed</td>
<td>C</td>
<td></td>
</tr>
<tr>
<td>M17a</td>
<td>End caps 2020</td>
<td style="text-align: right;">20</td>
<td style="text-align: right;">€0.46</td>
<td style="text-align: right;">€9.20</td>
<td>Buy</td>
<td>Optional</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>M17b</td>
<td>End caps 2040</td>
<td style="text-align: right;">8</td>
<td style="text-align: right;">open</td>
<td style="text-align: right;">open</td>
<td>Buy</td>
<td>Optional</td>
<td></td>
</tr>
<tr>
<td colspan="8"><strong>Cabling and connectors</strong></td>
</tr>
<tr>
<td>E18a</td>
<td>GX12 connector pair, 7-pin</td>
<td style="text-align: right;">5</td>
<td style="text-align: right;">€2.20</td>
<td style="text-align: right;">€11.00</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E18b</td>
<td>GX12 connector pair, 3-pin</td>
<td style="text-align: right;">5</td>
<td style="text-align: right;">€2.00</td>
<td style="text-align: right;">€10.00</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E18c</td>
<td>GX12 connector pair, 4-pin</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">€2.00</td>
<td style="text-align: right;">€4.00</td>
<td>Buy</td>
<td>A</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E18d</td>
<td>GX12 connector pair, 2-pin</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">€2.00</td>
<td style="text-align: right;">€4.00</td>
<td>Buy</td>
<td>A</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E19</td>
<td>JST-XH connector assortment</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">€6.00</td>
<td style="text-align: right;">€6.00</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E21a</td>
<td>8-core signal cable (per m)</td>
<td style="text-align: right;">6</td>
<td style="text-align: right;">€2.29</td>
<td style="text-align: right;">€13.74</td>
<td>Buy</td>
<td>C</td>
<td>Kiwi Electronics</td>
</tr>
<tr>
<td>E21b</td>
<td>4-core cable (per m)</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">€1.56</td>
<td style="text-align: right;">€6.24</td>
<td>Buy</td>
<td>A</td>
<td>Kiwi Electronics</td>
</tr>
<tr>
<td>E21c</td>
<td>3-core cable (per m)</td>
<td style="text-align: right;">5</td>
<td style="text-align: right;">€1.08</td>
<td style="text-align: right;">€5.40</td>
<td>Buy</td>
<td>C</td>
<td>Kiwi Electronics</td>
</tr>
<tr>
<td>E21d</td>
<td>Hook-up wire 0.5 mm2 (per m)</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">€1.00</td>
<td style="text-align: right;">€4.00</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>E23</td>
<td>Heat shrink assortment</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">€8.00</td>
<td style="text-align: right;">€8.00</td>
<td>Buy</td>
<td>C</td>
<td>Tinytronics</td>
</tr>
<tr>
<td colspan="8"><strong>Printing material</strong></td>
</tr>
<tr>
<td>O3</td>
<td>PLA filament 1.75 mm, 1 kg</td>
<td style="text-align: right;">3</td>
<td style="text-align: right;"></td>
<td style="text-align: right;">(€61.47)</td>
<td>Makerspace</td>
<td>C</td>
<td>3DJake</td>
</tr>
<tr>
<td colspan="8"><strong>Test material</strong></td>
</tr>
<tr>
<td>O10a</td>
<td>Test product: sprouts as microgreen proxy, 60 g</td>
<td style="text-align: right;">5</td>
<td style="text-align: right;">€1.99</td>
<td style="text-align: right;">€9.95</td>
<td>Buy</td>
<td>C</td>
<td>Albert Heijn</td>
</tr>
<tr>
<td>O10b</td>
<td>Test product: fresh dill, 15 g</td>
<td style="text-align: right;">20</td>
<td style="text-align: right;">€0.95</td>
<td style="text-align: right;">€19.00</td>
<td>Buy</td>
<td>C</td>
<td>Jumbo</td>
</tr>
<tr>
<td colspan="8"><strong>Conveyor belt (extension)</strong></td>
</tr>
<tr>
<td>O11</td>
<td>Flat conveyor belt</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">open</td>
<td style="text-align: right;">open</td>
<td>Buy</td>
<td>Extension</td>
<td></td>
</tr>
<tr>
<td>O12</td>
<td>12 V DC gear motor, 20 rpm</td>
<td style="text-align: right;">1</td>
<td style="text-align: right;">€10.25</td>
<td style="text-align: right;">€10.25</td>
<td>Buy</td>
<td>Extension</td>
<td>Tinytronics</td>
</tr>
<tr>
<td>O13</td>
<td>Slot profile 2020, 1000 mm</td>
<td style="text-align: right;">2</td>
<td style="text-align: right;">€6.40</td>
<td style="text-align: right;">€12.80</td>
<td>Buy</td>
<td>Extension</td>
<td>Dold Mechatronik</td>
</tr>
<tr>
<td>O14</td>
<td>Ball bearing 608ZZ</td>
<td style="text-align: right;">4</td>
<td style="text-align: right;">€0.79</td>
<td style="text-align: right;">€3.16</td>
<td>Buy</td>
<td>Extension</td>
<td>Dold Mechatronik</td>
</tr>
</tbody>
</table>

Totals in brackets are the market value of parts that are not bought, based on the price of the same part new. Rows marked open are not yet priced.

**Table 14.4.** Shipping per shop.

| **Shop** | **From plan** | **Shipping** | **Note** |
|----|----|---:|----|
| Tinytronics | C | €6.95 | Parcel, plus mandatory insurance above €250 |
| Kiwi Electronics | C | €4.22 | Standard shipping in the Netherlands |
| Dold Mechatronik (DE) | C | €14.90 | DPD parcel up to 1.5 m and 10 kg |
| Hornbach | A | \- | Collected in store |
| Albert Heijn / Jumbo | C | \- | Bought in store on the test day |
| Kunststofshop.nl | B | €19.95 | Upper estimate, based on the rate for tubes |
| mijnOnderdelenhuis.nl | A | €5.99 | Standard shipping |
| Marktplaats (donor printer) | A | \- | Collected in person |
| **Total** |  | **€52.01** |  |

Not yet priced: the stainless steel mesh, the acrylic adhesive, the vibration motor and the conveyor belt. These are covered by the contingency or are optional. Lead times to watch are the T-nuts (available from 24 October 2026) and the 3-pin GX12 connectors (2 to 4 weeks).
