# Bill of materials (electrical and wiring parts)

Parts ordered for the electrical build of the machine (power supply, controller wiring, load-cell amplifiers).
Prices, shops and who ordered what are left out on purpose.
3D-printed parts are listed per module under `hardware/`.

## Electronics and wiring

| Part | Qty | Specification / use |
| --- | ---: | --- |
| Mean Well LRS-150-24 power supply (24 V, 6.5 A, 150 W) | 1 | Set the input selector to 230 V before the first power-on |
| Mean Well terminal cover plate RS-150 / LRS-150 (TBC-07) | 1 | Covers the 230 V terminals |
| C14 mains inlet with switch and 5x20 fuse holder (K&B 59JR101-1FR-LR) | 1 | 6.3 mm faston tabs |
| Fuse 5x20 mm, 2 A, 250 V, slow-blow (T) | 1 | For the C14 inlet; slow-blow because of the PSU inrush current |
| Mains cord C13, 3x0.75 mm², 2 m | 2 | 1x mains cord; 1x cut for internal 230 V wiring (L, N, PE green-yellow) |
| Inline fuse holder for blade (ATO) fuses | 1 | In the 24 V line |
| Emergency stop push button, NO/NC, latching | 1 | Use the NC contact; enclosure is 3D-printed |
| HX711 load-cell amplifier | 4 | One per weighing bucket |
| Female pin header, 40 pins | 4 | Sockets for the Raspberry Pi Pico 2 H and the HX711 modules |
| Male pin header, 40 pins | 1 | Servo headers |
| Diode set (contains 10x 1N5819 Schottky) | 1 | 1N5819 for Pico VSYS |
| Prototyping board, double-sided, 10 x 15 cm | 2 | Check FR4 and plated holes on arrival |
| XT60 connector set, male and female | 1 | Lab PSU to XT60 cable (self-made) |
| Banana plug set, black and red | 1 | Lab PSU to XT60 cable (self-made) |
| Silicone cable, very flexible, 1.5 mm² (1 m red + 1 m black) | 2 | Power wiring (24 V, servo rails, 5 V) |
| Silicone wire, flexible, 26 AWG (red, black, yellow, green, white) | 1 each | Signal wiring (load cells, HX711, UART); fits JST-XH (22-28 AWG) |
| JST-XH compatible crimp connector and housing set | 1 | Signal connectors |
| Bootlace ferrule 0.75 mm², insulated | 10 | 230 V wires into the LRS screw terminals |
| Bootlace ferrule 1.5 mm², insulated | 10 | 24 V wires into the LRS screw terminals |
| Female disconnect lug 0.5-1.5 mm², 6.3x0.8 mm, insulated | 5 | For the C14 inlet tabs (incl. spares) |
| Ring cable lug 0.5-1.5 mm², M4 | 2 | PE to the metal frame; not insulated, add heat-shrink |

## Load cells and vibration motor (earlier orders)

| Part | Qty | Specification / use |
| --- | ---: | --- |
| Load cell, 1 kg (bar) | 5 | Weighing buckets (2 in the first order, 3 in the second) |
| Load cell, 50 kg | 1 | Crate weighing |
| HX711 load-cell amplifier | 2 | First order, for the first weighing-bucket tests |
| Vibration motor, 24 V DC, 0.35 A | 1 | Divider vibration |
| Motor controller PWM, 6-28 V, 3 A | 1 | Speed control of the vibration motor |
| DC socket 5.5 x 2.1 mm to screw terminal | 1 | Power input of the motor controller |

## Mechanical

| Part | Qty | Specification / use |
| --- | ---: | --- |
| Hose clamp, steel, bundle Ø 10-16 mm (GARDENA 07190-20, pack of 2) | 3 | Hose connections |
| Hose clamp, steel, bundle Ø 12-20 mm (GARDENA 07191-20, pack of 2) | 1 | Hose connections |
| Servo TD-8130MG (30 kg) | - | Servo option for the weighing-bucket doors; see the manufacturer's datasheet for TD-8130MG (not included in this repository) |

## Tools

| Tool | Qty | Use |
| --- | ---: | --- |
| Crimping tool for insulated cable lugs (ratchet) | 1 | Fastons and ring lugs |
| Square crimping tool for bootlace ferrules | 1 | Bootlace ferrules |
| SN-28B crimping tool, 28-18 AWG | 1 | JST-XH crimps |
