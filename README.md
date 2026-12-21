# Voluma

I made Voluma so I could turn down Discord without leaving a game or opening the Windows volume mixer. The three sliders control Discord, Spotify and Firefox from top to bottom. The three keys control play/pause, next track and Windows/Super + Shift + S.

## Hardware
- Xiao RP2040
- Cree CLV1A-FKB common-anode RGB LED
- 3 Cherry MX switches
- 3 Bourns PTA4543-2015DPB103 10 kΩ slide potentiometers

## BOM

Quantities are for one board. Costs are in USD before tax.

| Reference | Part | Qty | Cost basis | Line cost |
|---|---|---:|---|---:|
| U1 | [Seeed Studio XIAO RP2040](https://www.lcsc.com/product-detail/C22184628.html) | 1 | C22184628 without headers | $7.40 |
| D1 | [Cree CLV1A-FKB common-anode RGB LED](https://www.lcsc.com/product-detail/C5345899.html) | 1 | minimum order | $0.77 |
| R3 | [680 Ω 0603](https://www.lcsc.com/product-detail/C23228.html) | 1 | minimum order | $0.20 |
| R4, R5 | [330 Ω 0603](https://www.lcsc.com/product-detail/C23138.html) | 2 | minimum order | $0.14 |
| RV1, RV2, RV3 | [Bourns PTA4543-2015DPB103 10 kΩ](https://www.lcsc.com/product-detail/C17444183.html) | 3 | C17444183 at $3.4309 each | $10.29 |
| SW2, SW3, SW4 | [PCB-mount MX switches](https://www.aliexpress.com/item/1005007891400560.html) | 3 | One pack  | $6.50 |
| PCB | [Voluma PCB order](https://jlcpcb.com/) | 1 | One batch of 5 bare boards | $2.00 |
| Case | PLA base and lid | 1 | 85 g at $20/kg | $1.70 |
| H1 to H4 | M3 × 6 mm thread-forming screws for plastic | 4 | $0.25 each | $1.00 |
| Lid | Thin double-sided tape | 1 | Short strips | $0.20 |
| Shipping | All orders combined | 1 | LCSC $13.27 + JLCPCB $1.50 + AliExpress ~$2.50 | ~$17.27 |
| | **Estimated total** | | | ~**$47.47** |

## Features
- Slide potentiometers for volume controls
- Keyboard Switches for Macros/Shortcuts
- RGB LED

## Build Guide
1. Order the pcbs from wherever, using the fabrication files inside the project. Order the parts from the BOM aswell. https://github.com/willybilly31/Voluma/blob/main/Voluma/production/Voluma.zip
2. Download the case files and import into slicer of choice to then send to your printer to 3d print. https://github.com/willybilly31/Voluma/blob/main/CAD/VolumaCase.step
3. Solder the board. Everything should be hand solderable with a regular soldering iron.
4. Follow the [CircuitPython and Windows setup guide](Voluma%20Firmware/README.md) while the XIAO buttons are accessible. Test everything to make sure they all work.
5. Unplug the cable and push the board down in the case untill the screw holes are touching the standoffs. Then screw the board into the screw holes.
6. Lower the lid over the base of the case while making sure its aligned with the rest of the components, and the little tabs on the lid and the base. Secure the lid with double thin double sided tape.

## Changing the controls

Edit [config.yaml](Voluma%20Firmware/Windows/config.yaml) to choose apps. Edit [voluma_config.py](Voluma%20Firmware/CIRCUITPY/voluma_config.py) to change the keys, slider calibration or LED colours.

## Screenshots
<img width="440" alt="image" src="https://github.com/user-attachments/assets/d341d573-3cef-4b31-ae89-aba104dc8983" />
<img width="440" alt="image" src="https://github.com/user-attachments/assets/1b9b4983-0671-47ba-9ddd-90399f06d1f4" />
<img width="440" alt="image" src="https://github.com/user-attachments/assets/f8029614-6a08-4f27-a2e7-1ae37004c51c" />
