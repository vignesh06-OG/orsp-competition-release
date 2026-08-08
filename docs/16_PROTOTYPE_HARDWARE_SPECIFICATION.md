# ORSP-PHW-001 — PROTOTYPE HARDWARE SPECIFICATION
### Bench-Safe Engineering Prototype (Non-Clinical)

| Field | Value |
|-------|-------|
| **Document ID** | ORSP-PHW-001 |
| **File** | 16_PROTOTYPE_HARDWARE_SPECIFICATION.md |
| **Revision** | A |
| **Status** | Released for prototype procurement/build planning |
| **Upstream** | HW-ARCH-001; SRS HWR/SNS/PWR; ICD PHY/LNK/DEV; SF-001 |
| **Critical label** | **NOT FOR PATIENT USE. NOT A MEDICAL DEVICE FINISHED GOOD. NOT 60601 CERTIFIED.** |
| **Doctrine** | Fail-open mechanical paths; no count-of-record functions in prototype firmware goals |

---

# 1. PURPOSE & SCOPE

Translate architecture into a **buildable bench prototype** that:

1. Exercises multi-modal sensing (RFID, load, IR, optional cam/mic, IMU, moisture).  
2. Streams ICD-compatible events to a hub-class computer.  
3. Supports fusion/NOCOUNT/adversarial lab tests.  
4. Can be built **without connection to a patient or clinical OR**.

Out of scope for Proto-1: final IP68 production seals, autoclave-qualified plates, hospital HIS integration on-device, sterile drapes validation, accredited EMC.

---

# 2. PROTOTYPE SYSTEM ARCHITECTURE (BENCH)

```
 [Proto SST board]     [Proto SWC throat stack]      [Bench PSU 24V isolated]
        │                      │                           │
        └──────────┬───────────┘                           │
                   │ USB-UART / Ethernet / CAN-class       │
                   ▼                                       │
            [Proto Edge Hub = NUC/Industrial PC + NIC] ◄───┘
                   │
         [Display for engineering HMI / logs only]
                   │
         [Optional Ethernet to eng network — no PHI]
```

**Safety cage:** Interlocks labeled; RFID antennas away from uncontrolled personnel with implants; emergency stop on PSU.

---

# 3. COMPUTE CLASSES

## 3.1 Appliance MCU (SST & SWC) — Proto class

| Attribute | Specification (engineering class) |
|-----------|-----------------------------------|
| MCU class | Dual-core or single high-end Cortex-M4/M7 or ESP32-S3-class **for early bring-up only**; prefer STM32H7/NXP RT class for closer-to-product timing |
| Clock | ≥ 200 MHz effective for cam-less; ≥ 400 MHz if cam feature extract on-appliance |
| RAM | ≥ 512 KB on-chip + external ≥ 8 MB PSRAM if cam |
| Flash | ≥ 2 MB app + dual bank preferred |
| Crypto | Hardware AES + SHA; **secure element** ATECC608/SE050 class for device identity (prototype OK) |
| RTOS | FreeRTOS-class |
| Debug | SWD; **disable in any external demo build** |

**Note:** First electrical bring-up may use dev kits; form-factor PCB is Proto-2.

## 3.2 Edge Hub — Proto class

| Attribute | Spec |
|-----------|------|
| CPU | x86_64 4+ cores (NUC/Intel i5-class or AMD equiv) or ARM64 industrial |
| RAM | ≥ 16 GB |
| Storage | ≥ 256 GB NVMe |
| OS | Linux LTS hardened eng image |
| NIC | ≥1 GbE; optional second |
| TPM | TPM 2.0 module (firmware enable) |
| Optional GPU | Not required Proto-1; add if on-hub speech |

---

# 4. SENSOR CLASSES & ELECTRICAL

## 4.1 Load cells + ADC

| Item | Spec |
|------|------|
| SST cells | 4× single-point or bar load cells, each 0–5 to 0–20 kg capacity class |
| SWC bag | 1× platform 0–30 kg |
| SWC impulse | 1× low-range fast cell or force sensor on throat mount |
| Amp | HX711-class OK for slow bag; **prefer 24-bit ADC front-end** (ADS1220/ADS131M class) for SST |
| Sample rate SST | ≥ 40 Hz filtered; internal higher |
| Resolution target | Design aim 0.5 g filtered lab (may not meet with HX711 — document actual) |
| Excitation | 3.3–5 V regulated ratiometric |
| Overload | Mechanical stops |

## 4.2 IR break-beam

| Item | Spec |
|------|------|
| Beams | 2 vertical, spacing ~40 mm |
| Type | Modulated IR LED + phototransistor/photodiode + TIA |
| Response | Edge timestamp ≤ 100 µs resolution goal on MCU timer capture |
| Ambient rejection | Modulation 1–10 kHz + filtering |
| Path diameter | Align to 120–150 mm throat ID prototype tube |

## 4.3 RFID

| Item | Spec |
|------|------|
| SST | HF 13.56 MHz reader module multi-antenna mux (or single antenna Proto-1 + mechanical zones later) |
| SWC | UHF reader module + short tunnel antennas (region-specific SKU: US902–928 or EU865–868) **lab license / indoor rules apply** |
| Tags | Commercial HF disc + UHF laundry/medical-style tags for bench; **not claiming autoclave life** |
| Power | Adjustable; default low; event-triggered inventory API |
| Isolation | Keep antennas documented SAR/human distance policy for bench |

## 4.4 Camera (optional Proto-1.1)

| Item | Spec |
|------|------|
| Sensor | Global shutter mono preferred (e.g., OV9281-class); rolling shutter acceptable for early optical debug only |
| Interface | MIPI-CSI to SBC companion **or** UVC to Hub (easier Proto-1: UVC at hub looking at throat — note architecture deviation, track as technical debt) |
| Illum | 850 nm IR LEDs, current-regulated |
| Window | Acrylic/polycarbonate bench window (not sapphire) |

## 4.5 Microphone

| Item | Spec |
|------|------|
| Type | I2S MEMS (INMP441-class) ×1 Proto-1; array ×2–4 later |
| Mount | Inside sealed-ish pocket with port |

## 4.6 IMU

| Item | Spec |
|------|------|
| Part class | ICM-42688 / BMI270 / similar 6-axis |
| Rate | ≥ 200 Hz internal; event detect freefall |
| Mount | Rigid to tray frame |

## 4.7 Environmental + moisture

| Item | Spec |
|------|------|
| Temp/RH | SHT4x-class on board |
| Moisture | Exposed dual pads / tape sense with comparator → GPIO NMI-capable |

## 4.8 Local storage (appliance)

| Item | Spec |
|------|------|
| NV | FRAM ≥ 256 Kbit for seq/counters + microSD or NOR flash ≥ 16 MB event ring for island buffer experiments |

---

# 5. COMMUNICATION BUSES

| Bus | Use |
|-----|-----|
| SPI | ADC, IMU, SE, RF modules as needed |
| I2C | Env, power monitor, SE alt |
| UART | Debug console 115200 |
| USB | Dev-kit CDC to hub for Proto-1 **engineering link** (not production medical circular) |
| Ethernet | SWC/SST bridge board optional; Hub primary |
| CAN-FD optional | Multi-drop bench backplane |

**Proto-1 ICD mapping:** Implement DEV-EVT JSON over USB-CDC or TCP framing with CRC32C trailer subset; signatures HMAC-PSK acceptable on bench before SE provisioning.

---

# 6. POWER ARCHITECTURE (BENCH)

```
Wall AC → Bench isolation transformer / medical-grade class PSU if available
        → 24 VDC distribution banana/Anderson
        → Buck 5V/3.3V local
        → Optional LiFePO₄ 12.8V pack + BMS for runtime tests
```

| Rule | |
|------|--|
| E-stop | Cuts 24 V distribution |
| No patient applied parts | |
| Leakage | Measure if using near-body mock; not claiming 60601 pass |
| Hot-swap | Simulate with dual diode-OR supplies |

---

# 7. ENCLOSURE & MECHANICAL PROTO

| Subsystem | Proto mechanical |
|-----------|------------------|
| SST | Plywood/acrylic deck + 3D printed pocket plate stand-in; aluminum spar optional |
| SWC | PVC/HDPE 140 mm tube throat on rolling cart; 3D printed funnel |
| Seals | Not IP rated; drip tray under electronics |
| Labels | Red **BENCH ONLY — NOT FOR CLINICAL USE** on all sides |

Service: open frame preferred for debug.

---

# 8. CONNECTORS (PROTO)

| Conn | Type |
|------|------|
| Power | XT60/Anderson 24 V |
| Data eng | USB-C / RJ45 |
| Antenna RF | SMA |
| Load cell | Phoenix terminal |
| Debug | Tag-connect/SWD header |

Production circular connectors = **later**.

---

# 9. ISOLATION & THERMAL

- DC-DC isolated modules between hub ground and RF section if noise requires.  
- Heat: RFID PA and hub CPU need airflow; thermal camera check under RF burst.  
- No unattended charging without BMS.

---

# 10. CALIBRATION & SERVICE INTERFACES

| Interface | Function |
|-----------|----------|
| Serial CLI | Tare, BIST, power profile, dump seq |
| Mass hooks | Hang calibration weights |
| Gold-tag pocket | Fixed HF tag for BIST |
| Engineering web | Hub localhost dashboard (eng only) |

---

# 11. PROTOTYPE BOM (ENG ESTIMATES, USD)

**Disclaimer:** Rough street prices 2026 eng market; not quotations; **not medical-grade certified**.

| Item | Function | Qty | Eng specification | Proto-grade option | Est. cost | Risk/availability | Substitution |
|------|----------|-----|-------------------|--------------------|----------|-------------------|--------------|
| Hub mini-PC | Edge compute | 1 | 4c/16GB/256GB + TPM | Intel NUC class | 400–900 | Easy | Any Linux x86_64 |
| STM32H7 dev kit or custom | SST MCU | 1 | M7 ≥400 MHz | NUCLEO-H743 | 30–80 | Easy | RT1060 board |
| Second MCU kit | SWC MCU | 1 | same | same | 30–80 | Easy | Share one MCU early (**debt**) |
| Secure element | Device ID | 2 | ATECC608B | Adafruit breakout | 10–20 | Easy | Soft keys lab-only |
| Load cells 5–20 kg | SST corners | 4 | half-bridge | Sparkfun/generic | 40–120 | Easy | Bar cells |
| HX711 or ADS1220 board | ADC | 2–5 | 24-bit pref | ADS1220 breakout | 50–150 | Med | HX711 cheaper worse noise |
| Platform load cell 30 kg | Bag | 1 | | | 15–40 | Easy | |
| IR LED+PT pairs | Beams | 4 | modulated | DIY + 555/MCU PWM | 10–30 | Easy | Commercial beam sensors |
| HF RFID reader | SST | 1 | 13.56 multi | PN5180/RC522 limited | 50–200 | Med | RC522 only short range demo |
| UHF reader module | SWC | 1 | region SKU | ThingMagic/Impinj module class / cheap Chinese module lab | 100–600 | **High variance** | HF-only throat early |
| UHF/HF tags assortment | Stimuli | 50 | | Alien/Smartrac etc. | 50–150 | Easy | |
| IMU breakout | Motion | 2 | 6-axis | ICM-42688 breakout | 20–40 | Easy | MPU6050 legacy |
| MEMS mic | Acoustic | 1–2 | I2S | INMP441 | 5–15 | Easy | |
| Temp/RH | Env | 2 | | SHT40 | 10 | Easy | |
| UVC global shutter cam | Optical | 1 | mono GS pref | Industrial USB cam | 100–400 | Med | Phone cam forbidden for tests |
| IR illum | 850 nm | 1 set | | LED rings | 20–60 | Easy | |
| LiFePO₄ 12V 6–12Ah + BMS | Runtime | 1–2 | | Battleborn-class small / lab pack | 80–250 | Med | Bench PSU only |
| 24V 5A PSU isolated | Mains | 1 | | Mean Well medical series if budget | 50–200 | Med | Standard 24V + isol transformer |
| E-stop + distribution | Safety | 1 | | | 40–100 | Easy | |
| Cart + tube mechanical | SWC body | 1 | 140mm tube | Hardware store | 80–200 | Easy | |
| Acrylic SST deck | Tray | 1 | | Shop bot | 50–150 | Easy | |
| Cables/SMA/terminals | Interconnect | lot | | | 50–100 | Easy | |
| microSD/FRAM | NV buffer | 2 | | | 20–40 | Easy | |
| Eng display keyboard | HMI eng | 1 | | | 100–200 | Easy | |
| **Proto-1 estimated total** | | | | | **≈ $1.5k–$5.5k** | Depends UHF/cam choices | Phased buy |

### Substitution rules

1. Prefer **signal path fidelity** (timestamping, dual IR) over cosmetic enclosure.  
2. Never substitute by adding a **count total** feature.  
3. If UHF delayed, start SWC with IR+impulse+mass+HF tag-on-wand.  
4. Dev-kit USB is OK Proto-1; track ICD production link as open item.

---

# 12. BUILD PHASES

| Phase | Deliverable | Exit criteria |
|-------|-------------|---------------|
| P0 | Hub + logger + simulator only | ICD events from sim consumed |
| P1 | Dual IR + impulse + mass bag on tube | Passage detect bench |
| P2 | HF RFID SST single antenna + 4 load cells | Zone/tag + mass disturbance |
| P3 | UHF tunnel attempt | Tagged passage multi-modal |
| P4 | IMU freefall + moisture inject | P0 path demo |
| P5 | SE signing + hub verify | CYB-SPOOF tests |
| P6 | Optional cam/mic | Degraded recipes |

---

# 13. CALIBRATION PLAN (PROTO)

- Mass: 3-point cal stored in FRAM.  
- IR: blocked/clear thresholds.  
- RFID: RSSI baseline gold-tag.  
- Record uncertainty; do not claim clinical accuracy.

---

# 14. SAFETY FOR BENCH

- No human under hanging loads.  
- RF exposure: follow module duty cycle; signage for implant wearers.  
- Bio-simulant: hospital-grade waste policy if real fluid.  
- Electrical: e-stop, covered mains.  

---

# 15. WHAT THIS PROTO PROVES / DOES NOT PROVE

| Proves (if tests pass) | Does not prove |
|------------------------|----------------|
| Multi-modal event feasibility | OR multipath reality at scale |
| Fusion conflict logic | 60601 / IP68 |
| NOCOUNT enforcement on eng build | Sterilization life |
| Latency order-of-magnitude | Nurse adoption |
| Island buffer concepts | Hospital IT security acceptance |

---

# 16. OPEN ENGINEERING DECISIONS (BEFORE PCB SPIN)

1. Single MCU vs dual appliance computers.  
2. UVC-on-hub cam vs on-appliance MIPI.  
3. UHF vendor shortlist.  
4. Whether Proto-1 implements full ECDSA or HMAC-PSK.  
5. Antenna matrix complexity (1 vs 8 loops).  

---

# 17. ENDORSEMENT

| Role | Signature | Date |
|------|-----------|------|
| Hardware Lead | | |
| Systems | | |
| Safety (bench) | | |

*End ORSP-PHW-001 Rev A — Bench prototype only*
