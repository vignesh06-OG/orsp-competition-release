# OPERATING ROOM SAFETY PLATFORM
## PHYSICAL HARDWARE SYSTEMS ARCHITECTURE
### Document Control

| Field | Value |
|-------|-------|
| Document ID | ORSP-HW-ARCH-001 |
| Revision | A |
| Classification | Controlled Design Input / Design Output |
| Audience | FDA/ISO 13485 Design History File; IEC 60601 reviewers; hospital biomedical engineering |
| Author role | Chief Hardware Systems Engineer |
| Scope | Physical subsystems only — no software, no UI, no AI model internals |
| Applicable standards (design intent) | IEC 60601-1, IEC 60601-1-2, IEC 60601-1-6, IEC 62366-1 (use environment), ISO 13485, ISO 14971, ISO 10993 (biocompatibility of patient-adjacent materials), AAMI ST79 (sterile processing context), IP per IEC 60529, UL 60601 / CSA where applicable |

---

# 1. SYSTEM OVERVIEW

## 1.1 Mission

Prevent retained surgical items (RSI), reduce count-related cognitive load, and create a continuous, auditable physical evidence trail of instrument/sponge/sharps flow from sterile field setup through closure—without replacing the nurse’s professional judgment or mandated manual count procedures.

## 1.2 Physical System Boundary

The platform consists of **two primary electromechanical appliances** plus a **shared sensing and infrastructure backbone**:

1. **Smart Shadow Tray (SST)** — sterile-field–adjacent instrument staging and presence surface  
2. **Smart Waste Chute (SWC)** — controlled disposal path for sponges, soft goods, and designated disposable items  
3. **Sensor & Connectivity Backbone** — RFID/UHF, optical, mass, acoustic, environmental  
4. **Power, Mounting, and Facility Interface Kit**

```
                    ┌─────────────────────────────────────────────┐
                    │              OR CEILING / BOOM               │
                    │   (optional power drop / data conduit)       │
                    └───────────────┬─────────────────────────────┘
                                    │
         ┌──────────────────────────┼──────────────────────────┐
         │                          │                          │
         ▼                          ▼                          ▼
┌─────────────────┐      ┌──────────────────┐      ┌──────────────────┐
│ SMART SHADOW    │      │  NURSE STATION   │      │ SMART WASTE      │
│ TRAY (SST)      │◄────►│  EDGE HUB        │◄────►│ CHUTE (SWC)      │
│ Mayo/back table │      │  (sealed IPC)    │      │ Kick-bucket /    │
│ form factor     │      │                  │      │ liner interface  │
└────────┬────────┘      └────────┬─────────┘      └────────┬─────────┘
         │                        │                         │
         │   RFID / mass / vision │  PoE+/isolated AC       │ RFID / mass /
         │   event packets        │  + isolated data        │ optical /
         └────────────────────────┼─────────────────────────┘ acoustic
                                  │
                                  ▼
                    ┌──────────────────────────┐
                    │  HOSPITAL INTEGRATION    │
                    │  (HL7/FHIR gateway HW;   │
                    │   not in this doc scope) │
                    └──────────────────────────┘
```

## 1.3 Design Principles (Hardware)

1. **Fail safe / fail silent to clinical workflow** — hardware failure must never block manual counting or disposal.  
2. **No single point of sterility breach** — all sterile-touch surfaces are either single-use sterile barriers or autoclavable modules with validated cycles.  
3. **Fluid immunity first** — OR is a wet, conductive, chemical environment (blood, saline, betadine, alcohol, hydrogen peroxide vapor residuals).  
4. **Human remains primary counter** — sensors produce evidence and alerts; they do not assert legal count totals as sole authority.  
5. **Service without breaking the sterile field mid-case** when possible (hot-swap batteries, external modules outside sterile zone).

---

# 2. SMART SHADOW TRAY (SST)

## 2.1 Function

Provide a **defined physical “home” geometry** for instruments and countable items on/near the sterile field, continuously sensing:

- Item presence / absence events (not deterministic legal counts)  
- Spatial zone occupancy (quadrants / shadow pockets)  
- Mass delta events  
- Unauthorized removal during critical phases  
- Environmental state (temp, humidity, tilt/shock)

## 2.2 Mechanical Architecture

### 2.2.1 Form factors (SKU family)

| SKU | Intended mount | Working surface | Typical use |
|-----|----------------|-----------------|-------------|
| SST-M | Mayo stand adapter plate | 500 × 350 mm | Immediate field instruments |
| SST-B | Back table overlay / integrated tabletop | 1200 × 600 mm (sectional) | Full set layout / shadow board |
| SST-C | Cart-top cassette | 600 × 400 mm | Mobile specialty sets |

All SKUs share the same **sealed sensor core** and differ by frame and sterile drape kit.

### 2.2.2 Layer stack (top → bottom)

```
[A] Sterile drape / single-use conductive-window film (patient-adjacent)
[B] Autoclavable rigid shadow plate (anodized Al or PPSU) with engraved pockets
[C] IP68 sealed sensor membrane (silicone + PET stack)
[D] RFID near-field / UHF near-field antenna array (flex PCB, potted)
[E] Distributed load-cell / force-sense array (4–16 cells)
[F] Optical time-of-flight / structured IR under-glass (optional on SST-B)
[G] Structural honeycomb chassis (6061-T6 or medical SS 316L frame)
[H] Electronics bay (potted modules, service hatch underside, outside sterile plane)
[I] Mount interface (Mayo clamp / table pins / VESA-like medical rail)
```

### 2.2.3 Shadow plate design

- CNC or molded **negative-shadow pockets** matching facility instrument sets (configurable inserts).  
- Pocket walls: 3–8 mm radius fillets (cleanability, glove snag reduction).  
- Laser-etched non-ink markings (no paint that flakes).  
- Drainage micro-channels to perimeter gutter → disposable absorbent wick (non-reuse).  
- Magnetic or mechanical **locator pins** so plate registers to antenna map within ±0.5 mm.

## 2.3 Electronics Bay (non-sterile, sealed)

| Module | Purpose | Notes |
|--------|---------|-------|
| MCU / sensor hub | Local acquisition, timestamping, health | Dual-bank firmware capable HW; no app logic described here |
| RFID reader front-end | Multiplexed antenna ports | Medical ISM band compliance |
| Strain amp + ADC | Load cells | 24-bit, EMI shielded |
| IMU | Tilt, drop, vibration | Detect mayo stand collision |
| Env sensors | Temp, RH, optional VOC | Storage/use envelope logging |
| Wireless | Wi-Fi 6 / BLE 5.2 / optional private 5G module slot | Antenna diversity external |
| Wired | 1× medical circular connector (power+data) | Prefer primary power path |
| Battery | Hot-swap LiFePO₄ pack | See Power section |
| Watchdog / supervisor | Independent HW watchdog | Brown-out, thermal |

All boards: **conformal coated** (parylene C preferred on flex; acrylic/silicone on rigid per ISO process) and **potted** at connector roots.

## 2.4 Human Factors — Physical

- Glove-operable raised ridges for plate alignment.  
- No sharp edges radius < 2 mm on exposed frame.  
- Mass of Mayo version target ≤ 3.5 kg including battery (nurse lift limit consideration).  
- Visual passive status: **tri-color sealed LED light pipe** on non-sterile edge (Green = ready, Amber = attention, Red = fault / sterile barrier integrity warning). No reliance on screen on the tray itself.

---

# 3. SMART WASTE CHUTE (SWC)

## 3.1 Function

Create a **single controlled aperture** through which sponges, laps, and designated disposables pass, generating multi-modal evidence of disposal events for workflow monitoring and audit timeline—not a sole legal count.

## 3.2 Mechanical Architecture

```
                 ┌──────────────────────────┐
                 │  STERILE FIELD SIDE      │
                 │  Funnel ring + drape     │
                 │  interface (single-use)  │
                 └────────────┬─────────────┘
                              │ throat
                 ┌────────────▼─────────────┐
                 │  SENSING THROAT          │
                 │  - UHF/HF tunnel RFID    │
                 │  - Dual IR break-beams   │
                 │  - High-speed mono cam   │
                 │    (sealed window)       │
                 │  - In-line load cell     │
                 │  - Microphone (sealed)   │
                 └────────────┬─────────────┘
                              │
                 ┌────────────▼─────────────┐
                 │  ONE-WAY FLAP / BAFFLE   │
                 │  (backflow & splash)     │
                 └────────────┬─────────────┘
                              │
                 ┌────────────▼─────────────┐
                 │  LINER CRADLE            │
                 │  Standard OR red-bag /   │
                 │  sponge counter bag      │
                 │  RFID-tagged liner ID    │
                 └────────────┬─────────────┘
                              │
                 ┌────────────▼─────────────┐
                 │  MOBILE BASE / BUCKET    │
                 │  Locking casters, kick-  │
                 │  proof skirt, weight     │
                 │  scale full-bag detect   │
                 └──────────────────────────┘
```

### 3.2.1 Throat geometry

- Internal diameter: 120–150 mm (accepts rolled lap sponges; rejects large instrument accidental drop via optional geometric restrictor ring).  
- Smooth HDPE or electropolished 316L insert — **autoclavable insert option** vs **single-use insert**.  
- Splash geometry: 15–20° reentrant lip.  
- Flap: silicone medical grade, spring-return, tool-free remove for cleaning.

### 3.2.2 Anti-tamper / anti-bypass

- Capacitive skirt around outer funnel detects items slid past exterior.  
- Lid position reed/hall sensor — chute open/closed state.  
- Bag-present interlock (optical + RFID liner tag).  
- If bag absent → amber physical LED + local haptic buzz on handle (not blocking disposal physically—fail open).

## 3.3 Mobile base

- Footprint ≤ 450 × 450 mm to fit OR circulation.  
- Four locking casters, two conductive (ESD path option).  
- Tip-angle > 15° stability with full bag.  
- Kick plate 316L.  
- Optional rail clamp to OR table side rail (AAMI rail profile).

---

# 4. SENSOR SELECTION

## 4.1 Selection rationale matrix

| Sensing goal | Primary sensor | Secondary (diversity) | Rejected alternatives | Rationale |
|--------------|----------------|----------------------|----------------------|-----------|
| Tagged item presence on tray | HF RFID (13.56 MHz) near-field matrix | UHF near-field loops | Pure barcode | Works through blood film better than optical; gloves OK |
| Sponge disposal event | UHF tunnel + IR break-beam | Mass delta + acoustic signature | Vision-only | Lighting/blood variability; need multi-modal |
| Untagged anomaly | Load-cell array + ToF occupancy | Thermal microbolometer (optional future) | Scale-only | Sponges similar mass; need shape/presence |
| Handover / motion context | IMU on tray + room BLE anchors | Ceiling depth cam (facility option) | Wearable-only | Nurse already burdened |
| Fluid ingress | Conductivity moisture tapes at seals | Humidity spike | None | Early leak detection |
| Liner identity | HF RFID tag in bag collar | QR on bag (backup human) | None | Chain of custody |
| Throat passage direction | Dual IR beams spaced 40 mm vertical | Flap angle encoder | Single beam | Direction & double-count physical ambiguity reduction |
| Environmental compliance | Temp/RH logger | None | — | Storage & case envelope |
| Tamper / drop | IMU shock threshold | Frame strain | — | Abuse & transport damage |

## 4.2 RFID subsystem details

| Parameter | SST | SWC |
|-----------|-----|-----|
| Frequency | HF 13.56 MHz primary; optional UHF 902–928 / 865–868 regional | UHF tunnel primary + HF for liner |
| Antenna | 8–64 loop matrix under plate | Circularly polarized tunnel pair |
| Tag types supported | Autoclavable instrument tags (PPSU/epoxy, validated 1000× 134°C); sponge embedded tags; disposable adhesive tags for soft goods | Same sponge tags; liner tags |
| Read range intent | 0–40 mm (near-field dominate to reduce OR multipath chaos) | Throat confined field 0–200 mm |
| Collision | Anti-collision inventory bursts on event, not continuous blast | Event-triggered inventory 200–500 ms window |
| EMI | Shield cans, duty-cycled TX, IEC 60601-1-2 test plan mandatory | Same |

**Critical constraint:** Continuous high-power UHF is avoided near pacing/implant patients; hardware supports **power-class profiles** selectable per room risk (hardware attenuators / firmware power tables — behavior only noted, not software design).

## 4.3 Mass / force

- SST: 4-corner load cells, 0–20 kg per cell, combined resolution target 0.5 g (filtered).  
- SWC bag scale: 0–30 kg, 1 g resolution.  
- Throat impulse load cell: detects passage transient independent of RFID.

## 4.4 Optical

- SWC: global-shutter monochrome camera behind sapphire or chemically strengthened glass, hydrophobic coating, IR illuminators (850 nm) for lighting independence.  
- No dependence on color recognition of blood-soaked gauze.  
- SST-B optional ToF grid for gross occupancy (not item ID).

## 4.5 Acoustic

- MEMS mic in sealed chamber with hydrophobic membrane.  
- Used for signature of flap events / drop events as corroboration channel only.

## 4.6 Sensor fusion (hardware timing)

All sensor channels hardware time-stamped to **shared pulse-per-second from edge hub** (wired sync preferred; PTP over Ethernet when wired). Divergence > 50 ms flagged as degraded mode in health registers.

---

# 5. STERILIZATION COMPATIBILITY

## 5.1 Zoning

| Zone | Examples | Sterility method |
|------|----------|------------------|
| Zone S1 — Critical sterile touch | Shadow plate, funnel insert (if metal/PPSU) | Steam autoclave 134°C, pre-vac; validated cycles |
| Zone S2 — Sterile barrier disposable | Drapes, films, liner collars, absorbent wicks | Gamma or EtO sterilized supply chain; single use |
| Zone S3 — Clinical contact non-sterile | Outer chute housing, mayo clamp, handles | Wipe disinfection (quat, bleach 1:10, alcohol 70%, peracetic per IFU) |
| Zone S4 — Protected electronics | Potted bays | No sterilization — barrier integrity only |

## 5.2 Autoclave-rated BOM candidates

- Shadow plates: **PPSU (Radel® R)** or **anodized aluminum 6061 with sealed hard-coat** + stainless fasteners A2/A4.  
- Instrument tags: ceramic/PPSU encapsulated inlay, IFU max 1000 cycles.  
- Seals on autoclave modules: silicone platinum-cured, no adhesive labels on S1 parts.

## 5.3 What must NEVER be autoclaved

- Battery packs  
- Camera modules  
- RFID reader electronics  
- Load cell electronics (cells themselves may be specified sealed; still prefer non-autoclave of full bay)  
- Edge hub

## 5.4 Sterile processing workflow (hardware IFU outline)

1. Point-of-use wipe of gross soil on S1 plates.  
2. Disassemble plate from sensor core via tool-free latches (audible click).  
3. Plate → SPD cart → washer-disinfector compatible geometry (no water traps).  
4. Autoclave wrapped/container per hospital.  
5. Sensor core → wipe only per S3; moisture-tape check LEDs before next case.  
6. Reassemble with sterile drape kit in OR or SPD as hospital policy dictates.

---

# 6. WATERPROOFING & FLUID MANAGEMENT

## 6.1 Design threats

- Pressurized irrigation spray  
- Blood/saline pooling  
- Conductive fluid bridging connectors  
- Foam cleaners and enzyme detergents  
- Condensation after cold transport into cold OR

## 6.2 Barriers

1. **Primary housing seals:** dual redundant silicone O-rings, compression stops, tongue-and-groove.  
2. **Membrane overlays:** continuous welded PET/silicone over sensor face.  
3. **Connector strategy:**  
   - Prefer **inductive power + IR/NFC data** across sealed wall for SST mayo variant.  
   - Else **IP68 medical circular** with cap tether, gold contacts, drain labyrinth.  
4. **Potting:** electronics volumes filled to exclude air pockets (thermal paths designed).  
5. **Gels:** optical cavities use optical gel or dry nitrogen with desiccant pack + humidity sensor.  
6. **Gutter & weep:** controlled external paths only—no weep into electronics.

## 6.3 Ingress test plan (design verification)

- IEC 60529 IPX7 / IPX8 immersion as specified per module.  
- Additional **fluid spray** with 0.9% saline + synthetic blood simulant at 10 L/min, 10 minutes, all orientations.  
- Dielectric withstand post-ingress per IEC 60601-1.

---

# 7. MEDICAL-GRADE MATERIALS

## 7.1 External / touch materials

| Material | Use | Why |
|----------|-----|-----|
| 316L stainless | Frames, kick plates, clamps | Corrosion, cleanability, OR standard |
| PPSU | Shadow plates, autoclave covers | Hydrolysis resistance, steam |
| Medical silicone (USP Class VI) | Seals, flaps, feet | Biocompatible, flexible |
| Anodized Al 6061-T6 | Internal chassis | Strength/weight; not uncoated external if corrosion risk |
| Polycarbonate / PC-ABS medical | Non-autoclave housings | Impact; must pass chemical resistance matrix |
| Sapphire or chemically strengthened glass | Optical windows | Scratch + cleaners |
| Parylene C | Board coating | Barrier, biocompatible grade available |
| PTFE / FEP films | Sliding sterile interfaces | Low friction, chemical |

## 7.2 Biocompatibility & chemistry

- Patient-indirect contact parts: ISO 10993-1 evaluation (cytotoxicity, sensitization, irritation as applicable).  
- External housings: chemical resistance matrix vs.  
  - Isopropanol 70%  
  - Sodium hypochlorite  
  - Quaternary ammonium  
  - Hydrogen peroxide 3–7.5%  
  - Betadine (povidone-iodine)  
  - Chlorhexidine  
  - Enzyme detergents  

## 7.3 Prohibited / avoided

- Latex in any nurse-touch path  
- Painted legends that abrade  
- Open-cell foams that retain bioburden  
- Undocumented plasticizers in fluid path

---

# 8. IP RATING TARGETS

| Subsystem | Target | Justification |
|-----------|--------|---------------|
| SST sterile face + sealed core | **IP68** | Standing fluids, wash-down adjacent |
| SST electronics bay (mated) | **IP67** | Occasional splash; not sink immersion |
| SWC sensing throat (assembled) | **IP66 / IP67** | Spray + possible soak of insert path |
| SWC mobile base electronics | **IP65** | Floor mopping, kicks |
| Edge hub (wall/boom) | **IP54** minimum in OR cabinet; **IP65** if exposed |
| Connectors mated with cap | **IP68** | |
| Battery pack | **IP67** | Hot-swap wet gloves scenario |

Labels laser-marked; rating validated per production sample plan.

---

# 9. MOUNTING POSITIONS

## 9.1 OR layout reference

```
                    ANESTHESIA
                        │
          ┌─────────────┴─────────────┐
          │         HEAD              │
          │                           │
   IV     │         TABLE             │   BOOM / LIGHTS
          │                           │
          │         FOOT              │
          └──────────┬────────────────┘
                     │
         ┌───────────┼────────────┐
         │           │            │
      [SST-M]     [SWC]        [SST-B]
      Mayo        Kick-bucket  Back table
      (scrub)     (circulator  (scrub/circ
                   side)        shared)
                     
              [EDGE HUB] on wall / boom shelf
              outside sterile field, eye level
              for circulator glance
```

## 9.2 Mounting specifications

| Device | Position | Height | Constraints |
|--------|----------|--------|-------------|
| SST-M | Mayo stand over patient / side | Stand standard 100–130 cm | Must not foul lights; cable management via coiled cord or inductive base |
| SST-B | Back table sterile surface | Table height | Sectional plates; weight limit of table |
| SWC | Circulator side, foot or side of table | Aperture 80–100 cm AFF | Out of scrub sterile zone; within 1 step of field for toss |
| Edge hub | Wall rail or equipment boom | 140–160 cm AFF | Outside splash; readable LEDs; not in sterile field |
| BLE anchors (optional) | Room corners / lights | Ceiling | Facility install |

## 9.3 Seismic / transport

- Cart versions: caster locks + optional floor anchor pin in seismic regions.  
- Boom mounts: per boom OEM load rating; SST never exceeds 25% of accessory budget without structural review.

---

# 10. POWER REQUIREMENTS

## 10.1 Budgets (design targets)

| Subsystem | Avg power | Peak | Source |
|-----------|-----------|------|--------|
| SST-M | 4–8 W | 15 W (RFID inventory burst) | Battery 4–8 h case + swap; or isolated 24 VDC |
| SST-B | 8–15 W | 30 W | Isolated 24 VDC primary; battery UPS 30 min |
| SWC | 6–12 W | 25 W (RFID+cam burst) | Battery full shift 10–12 h; dock overnight |
| Edge hub | 25–40 W | 60 W | Hospital grade AC via isolation, or PoE++ (802.3bt) |

## 10.2 Electrical safety architecture

```
 Hospital AC mains
        │
        ▼
 Medical isolation transformer / means of patient protection (MOPP) as required
        │
        ▼
 24 VDC medical PSU (2×MOPP from mains)
        │
        ├──► Edge hub
        ├──► SST dock / cable
        └──► SWC dock
```

- **Patient vicinity:** limit energy; leakage currents per IEC 60601-1.  
- **No PE dependency** for basic operation if using Class II where feasible; otherwise protective earth clearly marked.  
- Batteries: **LiFePO₄** preferred (thermal stability) with SMBus fuel gauge, soft-pack in rigid FR housing, UN38.3 transport certified cells.  
- Hot-swap: make-before-break dual input OR super-cap ride-through ≥ 50 ms.  
- Fusing: resettable + one-time chemical fuse on pack.  
- OR outlets: green “hospital grade”; strain relief; no daisy-chain power strips.

## 10.3 Electromagnetic compatibility

- Design for IEC 60601-1-2 4th ed.  
- RFID duty cycle and frequency coordination with other OR RFID (sponge systems already in market).  
- Defibrillation proof not required on tray but surge immunity on mains path yes.

---

# 11. MAINTENANCE

## 11.1 Levels

| Level | Who | Interval | Actions |
|-------|-----|----------|---------|
| L0 Daily | OR nurse / SPD | Each case | Wipe, drape change, visual seal check, LED health green |
| L1 Weekly | Biomed tech | Weekly / 40 hrs | Battery cycle check, gasket inspect, throat clean deep, calibration mass verify with 100 g / 1 kg standards |
| L2 Quarterly | Biomed + vendor | 90 days | Full sensor self-test report, RFID gold-tag suite, camera window polish/replace, seal replacement if compression set |
| L3 Annual | Vendor field service | 12 months | Potting integrity NDT sample, connector replacement PRN, battery pack replace (or at 80% SOH), firmware maintenance under change control |
| L4 Depot | Factory | As needed | Board swap, re-pot, re-validate IP sample |

## 11.2 Serviceability features

- Tool-free plate removal.  
- Captive fasteners elsewhere (no lost screws in OR).  
- QR/laser serial on every FRU (field replaceable unit).  
- Moisture tape witness with external optical window.  
- Built-in **hardware self-test loopback** antennas and mass actuator (small eccentric) for diagnostics without software discussion here.  
- FRU list: battery, shadow plate, drape kit, throat insert, flap, liner cradle, camera window cartridge, antenna flex panel, full electronics sled.

## 11.3 MTTR / MTBF targets (design goals)

- MTTR L1 fault with spare FRU on site: ≤ 15 minutes.  
- MTBF electronics sled: ≥ 50,000 hours.  
- Autoclave plate mechanical life: ≥ 2,000 cycles.

---

# 12. FAILURE MODES (HARDWARE FMEA EXTRACT)

| ID | Failure | Cause | Local effect | Clinical risk | Detection | Hardware mitigation | Residual handling |
|----|---------|-------|--------------|---------------|-----------|---------------------|-------------------|
| F01 | RFID antenna open | Flex crack, fluid | Loss of tag reads on zone | Missed evidence | VSWR / S11 monitor, gold-tag heartbeat | Zone redundancy; conformal + strain relief | Degrade to mass/optical; nurse manual count continues |
| F02 | Load cell drift | Overload, fluid, temp | False mass events | Nuisance / missed | Power-on tare + reference mass | Overload stops; hermetic cells | Disable mass channel |
| F03 | Camera fog | Seal leak, condensation | Loss of visual corroboration | Reduced confidence | Image entropy health | Heater ring, desiccant, hydrophobic | RFID+IR still active |
| F04 | Battery swell | Age, heat | Fit interference, safety | Fire rare | Fuel gauge + pressure disc | LiFePO₄, vent path, charge limits | Swap pack; AC path |
| F05 | Seal breach | Cut, compression set | Fluid → electronics | Device death; delayed case if no spare | Moisture tape | Dual seals; potting | Fail silent; spare sled |
| F06 | Flap stuck open | Debris, torn silicone | Splash back, double-pass ambiguity | Contamination; weak disposal evidence | Flap angle sensor | Tool-free flap FRU | Replace flap; continue disposal |
| F07 | Connector bent pins | Force mate wet | No power | Device down | Sense lines | Inductive preferred; keyed connectors | Battery operation |
| F08 | Mayo clamp slip | Wear, wrong stand | Tray drop | Instrument dump; injury | IMU freefall | Secondary strap; oversize clamp pads | Mechanical redesign PRN |
| F09 | UHF interference | Other gear | Poor reads | Weak evidence | Read RSSI stats | Power profiles; HF fallback tags | Multi-modal |
| F10 | Wrong liner | Supply error | Chain of custody break | Audit gap | Liner RFID mandatory check | Mechanical keying optional | Amber LED; procedure continues |
| F11 | Shadow plate mismatch | Wrong set plate | Pocket map misaligned | Misleading zone data | Plate ID RFID + poka-yoke pins | Unique pin patterns per plate family | Force plate ID read before ready |
| F12 | Edge hub loss | Power/network | No aggregation | Local devices islanded | Heartbeat LEDs on devices | Local buffering in nonvolatile FRAM/flash | Devices store ≥ 24 h event log |

**Governing rule:** Every critical sensing path has either redundancy or a defined **degraded clinical mode** that defaults to traditional manual process without physical lockout of care.

---

# 13. MANUFACTURING FEASIBILITY

## 13.1 Process map

| Part | Process | Tolerance notes | Volume strategy |
|------|---------|-----------------|-----------------|
| Shadow plates | CNC Al or injection mold PPSU | Pocket ±0.2 mm; flatness 0.3 mm | Modular inserts for hospital-specific sets |
| Housings | Injection mold PC-ABS + EMI paint or SS stamp/weld | Seal groove ±0.05 mm critical | Multi-cavity at scale |
| Antenna flex | Polyimide flex, ENIG | Impedance control | Panelized |
| Load cells | Purchased medical-capable + custom mount | Cal in fixture | Dual source |
| Throat tunnel | Machined HDPE or SS | Surface Ra for cleanability | |
| Potting | Meter-mix silicone/epoxy | Void < 1% UT sample | Batch traceability |
| Final assembly | Class 8 or better for open boards; then seal | Torque + seal compression validated | MES genealogy |

## 13.2 Special processes under control

- Laser weld / ultrasonic weld of membranes  
- Parylene deposition  
- Autoclave life validation lots  
- IP validation lots  
- Bioburden on sterile disposable kits (contract sterilizer)

## 13.3 Supply chain risk

- RFID chips: dual-source inlays.  
- Medical batteries: qualified pack integrator.  
- Optical windows: long-lead sapphire — keep PC hard-coat alternate.  
- Hospital-specific shadow plates: digital library → CNC on demand (2–4 week lead).

## 13.4 Cost / yield levers

- Minimize hand-solder; use selective solder + AOI.  
- Design antenna panels as single FRU to avoid micro-rework in field.  
- Common electronics sled across SST-M/B and 70% shared with SWC.

---

# 14. ESTIMATED BOM (COGS TARGETS, USD, REV A PLANNING)

*Planning estimates for design control — not a quotation. Volumes assume mature 1,000 systems/year. Clinical disposables separate recurring.*

### 14.1 SST-M (Mayo) — electronics + mechanics

| Category | Items | Est. COGS |
|----------|-------|-----------|
| Structural frame + clamp | 316L/Al | $85 |
| Shadow plate (PPSU/Al) | 1 | $60–120 |
| Antenna flex array | 1 | $45 |
| RFID reader module | 1 | $70 |
| Load cells + amps | 4 | $80 |
| IMU + env | 1 | $15 |
| Main SBC/MCU board potted | 1 | $110 |
| Battery LiFePO₄ pack | 1 | $55 |
| Seals, membranes, hardware | lot | $35 |
| Inductive coupler / connector | 1 | $40 |
| LED light pipe, labels | lot | $10 |
| **SST-M subtotal** | | **~$605–685** |

### 14.2 SST-B (Back table sectional, per 1200 mm)

| Category | Est. COGS |
|----------|-----------|
| Larger structure + multi-antenna | $400 |
| Electronics sled (shared design) | $150 |
| Optional ToF grid | $90 |
| Plates (multiple) | $200 |
| **SST-B subtotal** | **~$840** |

### 14.3 SWC

| Category | Est. COGS |
|----------|-----------|
| Mobile base + casters + skirt | $120 |
| Throat + flap + inserts | $90 |
| UHF tunnel antennas + reader | $130 |
| IR beams + mic + load cells | $75 |
| Camera cartridge + window + IR LEDs | $95 |
| Battery + charger contacts | $60 |
| Sealed control board | $100 |
| Bag cradle + sensors | $40 |
| **SWC subtotal** | **~$710** |

### 14.4 Edge hub + install kit

| Category | Est. COGS |
|----------|-----------|
| Medical IPC sealed | $350 |
| Isolation PSU / PoE injector | $80 |
| Mounting rail kit, cables, docks | $120 |
| BLE anchors (4) optional | $100 |
| **Hub kit subtotal** | **~$650** |

### 14.5 System capital BOM (typical room: SST-M + SWC + Hub)

**≈ $2,000 – $2,400 COGS** before test, packaging, margin, regulatory allocation.

### 14.6 Recurring disposable (per case, rough)

| Item | Est. COGS |
|------|-----------|
| Sterile drape/film kit | $8–15 |
| RFID sponge set (if bundled) | facility supply |
| Liner RFID collar | $1–2 |
| Absorbent wick | $0.50 |

### 14.7 NRE / tooling (order of magnitude)

- Injection tools (housings): $150k–400k  
- Fixture + calibration jigs: $80k  
- EMC / 60601 test campaign: $150k–300k  
- Autoclave & IP validation: $50k–100k  

---

# 15. HOSPITAL INSTALLATION WORKFLOW

## 15.1 Pre-install (T–30 to T–7 days)

1. **Site survey**  
   - OR dimensions, boom load sheets, floor box power, Wi-Fi spectrum, existing sponge RFID conflicts  
   - SPD autoclave cart clearance for plates  
   - Storage for docks and spare FRUs  
2. **Clinical stakeholder walkthrough** — scrub, circulator, SPD, biomed, infection prevention.  
3. **Mounting plan signed** — positions per Section 9.  
4. **Electrical permit / isolation PSU approval** by facility engineering.  
5. **IT VLAN / firewall request** for edge hub (hardware presence only noted).

## 15.2 Install day (biomed + vendor field engineer)

```
Step 1  Deliver crates; quarantine packaging from sterile stores
Step 2  Fit wall/boom hub mount; torque to spec; bond PE if required
Step 3  Install isolation PSU; leakage test
Step 4  Place SWC base; verify caster lock & stability
Step 5  Fit SST mayo clamp to facility mayo stands (fit-check all stands)
Step 6  Cable dress with OR-grade Velcro; service loops; no trip hazard
Step 7  Power-on hardware BIST; gold-tag RFID suite; mass standard check
Step 8  EMC smoke check with facility electrosurgery unit idle/active (per protocol)
Step 9  Infection prevention review of cleanability
Step 10 Sign Installation Qualification (IQ) forms
```

## 15.3 Clinical integration (T+0 to T+14)

1. **SPD training** on plate reprocessing IFU.  
2. **Dry-run cases** (no patient) — setup, disposal tosses, shift change swap of battery.  
3. **First-in-human cases** with super-user circulator; vendor on floor.  
4. **Operational Qualification (OQ)** — alert LEDs, degraded modes demonstrated.  
5. **Performance Qualification (PQ)** — hospital-defined success metrics (workflow time, nuisance alert rate).

## 15.4 Acceptance criteria (hardware)

- All IP seals witnessed; moisture tapes dry.  
- BIST pass 100% critical sensors.  
- Battery runtime ≥ specified on worst-case profile.  
- No interference complaint from anesthesia monitoring during ESUs activation test protocol.  
- Spare FRU kit on shelf inventoried.  
- IFU and service manuals in biomed library.

## 15.5 Post-install sustainment

- 30-day hypercare.  
- Quarterly L2 with PM work order in hospital CMMS.  
- Seal kit PM annual.  
- Decommission plan: battery hazardous waste stream, data-bearing flash destroyed per hospital policy (hardware destroy method: cryptographic erase + physical if required).

---

# 16. REGULATORY & SAFETY NOTES (HARDWARE)

- Device classification strategy is a **regulatory affairs** decision; hardware is designed as a **medical electrical system accessory** supporting counting workflow — not an autonomous diagnosis device.  
- Labeling: UDI on device and sterile kits; IP rating; power; “Do not autoclave electronics”; MR Conditional/Unsafe determination required before any claim (default: **MR Unsafe** unless proven).  
- Alarms: hardware LED/haptic only as attention getters; clinical reliance hierarchy remains nurse procedures.  
- Cyberphysical: sealed ports, no unnecessary external USB host exposed in OR.

---

# 17. DIAGRAM — SYSTEM POWER & SEAL ZONES

```
                     STERILE PLANE
 ────────────────▲──────────────────────────────
                 │ drape
         [Shadow plate S1 autoclave]
                 │
         [Membrane IP68]
                 │
         [Antennas + cells]
                 │
 ════════════════╧════ seal bulkhead ══════════
         [Potted electronics S4]
         [Battery IP67]
                 │
            cable / inductive
                 │
         [Edge hub IP54/65]
                 │
         [Isolated 24 V / PoE++]
                 │
         Hospital mains (green dot)
```

---

# 18. OPEN HARDWARE RISKS / WATCH ITEMS

1. Multipath UHF in metal-rich OR → mitigate with HF preference on tray and tunnel confinement on chute.  
2. Blood coating optical windows → hydrophobic + IR + non-reliance on vision alone.  
3. Autoclave warpage of large PPSU plates → ribbing + fixturing + incoming flatness QC.  
4. Nurse adoption if tray mass high → aggressive weight budget on SST-M.  
5. Competing disposable RFID sponge ecosystems → antenna front-end compatibility matrix required in verification.

---

# 19. DOCUMENT ENDORSEMENT BLOCK

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Chief Hardware Systems Engineer | | | |
| Reliability / IEC 60601 lead | | | |
| Infection Prevention advisor | | | |
| SPD advisor | | | |
| Quality (ISO 13485) | | | |

---

*End of ORSP-HW-ARCH-001 Rev A — Physical Architecture Only*
