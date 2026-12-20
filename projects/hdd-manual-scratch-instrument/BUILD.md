# HMSI Bill of Materials and Assembly

## 1. Parts

| Part | Quantity | Source / notes |
|---|---:|---|
| Old HDD with intact actuator arm | 1 | Donor drive; must be unpowered |
| Arduino Nano / Uno-compatible board | 1 | Existing board preferred |
| 10 kΩ linear fader or linear potentiometer | 1 | Salvage from audio equipment if possible |
| USB cable | 1 | Data-capable |
| Thin insulated wire | as needed | Salvaged low-voltage wire |
| Scrap wood / acrylic / thick cardboard | as needed | Base and sensor bracket |
| Small screws, cable ties, washers | as needed | Mechanical mounting |
| Soft foam / rubber | 2 pieces | External travel stops |
| Optional 10 kΩ resistor + 100 nF capacitor | 1 each | Optional analog input noise filter |
| Computer with audio output | 1 | Host sample-scrub engine |

No purchase is required if the user already has an HDD, MCU, fader and wire. Do not buy a VCM driver for v0.1.

## 2. Tools

- Screwdrivers and pliers.
- Multimeter.
- Soldering iron (optional if using secure temporary connections).
- Hot glue only for brackets / cable restraint, never on the head suspension.
- Eye protection when opening the HDD enclosure.

## 3. Mechanical assembly

1. Disconnect the HDD from all power and data cables.
2. Open the enclosure carefully; edges and magnets may be sharp or strong.
3. Keep the actuator pivot, arm and magnet assembly intact.
4. Remove or secure loose platters so the head slider cannot scrape or catch on them. Do not touch the slider or flexure.
5. Mount the drive base to a scrap-wood or acrylic plate.
6. Add a lightweight finger tab to the robust actuator arm body, not the head gimbal.
7. Mount the linear fader parallel to the desired linkage path.
8. Connect the arm to the fader using a light pushrod / thread linkage with a pivot at each end.
9. Add padded external stops so the fader and arm do not hit their hard endpoints.
10. Move the arm by hand slowly. Stop if the linkage binds, bends the arm or loads the fader sideways.

## 4. Wiring

For a 5 V Arduino Nano / Uno-style board:

- Fader terminal A → 5V
- Fader terminal B → GND
- Fader wiper → A0
- MCU → computer over USB

For a 3.3 V-only board, use 3.3 V on the fader and confirm the analog input is not 5 V tolerant. Never power the sensor from 5 V if its wiper is connected to a 3.3 V-only ADC.

Optional filter: 1 kΩ series between wiper and A0 and 100 nF from A0 to GND. Start without it; add only if measured noise requires it.

**Do not connect either VCM coil terminal to 5V, GND, A0, an audio jack or a speaker amplifier.** Leave the coil electrically isolated.

## 5. Initial power-up

1. Check for shorts between 5V and GND before USB connection.
2. Verify fader voltage range with a multimeter.
3. Connect the MCU to USB.
4. Open serial monitor at 115200 baud.
5. Sweep the arm slowly and verify ADC readings change smoothly.
6. If readings jump, inspect wiper wiring, ground and mechanical linkage before adding filtering.

## 6. Minimum-cost build strategy

First salvage the fader from an old mixer, radio, equalizer or audio console. Reuse an existing Arduino-compatible board. Make the base and brackets from scrap wood or plastic. Use the computer as the audio engine so no DAC, amplifier or speaker module is required for the first functional demonstration.
