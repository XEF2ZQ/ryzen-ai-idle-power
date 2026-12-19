<div align="center">

<img src="docs/charts/0-hero.svg" alt="1.57 W that will not go away: ASUS Zephyrus G16 GA605WI 316 vs ProArt PX13 HN7306WU 318 static firmware power analysis" width="100%">

<br>

![G16](https://img.shields.io/badge/Zephyrus%20G16-GA605WI.316%20·%20HX%20370-C0504D?logo=asus&logoColor=white)
![PX13](https://img.shields.io/badge/ProArt%20PX13-HN7306WU.318%20·%20AI%209%20365-4F81BD?logo=asus&logoColor=white)
![Method](https://img.shields.io/badge/method-static%20firmware%20analysis-6E40C9)
![Platform](https://img.shields.io/badge/Windows%2011-x64-0078D4?logo=windows)
![Settings changed](https://img.shields.io/badge/settings%20changed-none-1E7B34)
![Verdict](https://img.shields.io/badge/watts%20proven%20recoverable-0-555555)

**Two firmware images, one persistent 1.57 W gap in idle CPU package power,<br>and an honest list of what the bytes can and cannot explain.**

</div>

---

## ⚡ In 30 seconds

| Question | Answer |
|---|---|
| **What** | A read-only comparison of the **GA605WI.316** (Zephyrus G16) and **HN7306WU.318** (ProArt PX13) BIOS images: setup stores, SMU tables, ACPI, embedded power firmware |
| **The symptom** | HWiNFO idle **CPU package** floor **4.67 W on the G16** vs **3.10 W on the PX13** = **+1.57 W (+50.6 %)**. The owner reports about the same absolute gap in **light browsing** and **YouTube 1080p** |
| **What it points to** | A **persistent floor** that survives low-intensity work, not a decoder or boost effect. A constant **sensor offset** would look identical and is not excluded |
| **Biggest surprise** | **All 7 fabric power fields are identical.** Both firmwares request the same DF C-state fixup and the same initial feature bits. The earlier "DF power-gating byte" lead is **weakened** |
| **Best actionable difference** | **PCIe x8 D3Cold + two dGPU `_DSM` functions**: PX13 = 1, G16 = 0 in the AMD store. Both boards still carry NVIDIA shutdown logic in ACPI, so the byte alone proves nothing |
| **Not proven** | Any watt figure per cause · that 3.10 W is reachable on the G16 · the PX13's installed BIOS (it was sold, no logs survive) |
| **Next step** | Paired **A–B–B–A** runs on the G16 only: logger/receiver, Eco vs Hybrid, static vs low-motion display, Wi-Fi off. Package watts **and** battery discharge, together |

---

## 🥊 The two machines

| | 🟥 **Zephyrus G16** | 🟦 **ProArt PX13** |
|---|---|---|
| **Model / BIOS** | GA605WI · **316** | HN7306WU · **318** *(reference image only)* |
| **CPU** | Ryzen AI 9 **HX 370** · 12 cores | Ryzen AI 9 **365** · 10 cores |
| **iGPU** | Radeon 890M | Radeon 880M |
| **Memory** | 32 GB LPDDR5X | 24 GB LPDDR5X |
| **dGPU** | RTX 4070 Laptop | RTX 4050 Laptop |
| **Idle package** | **4.67 W** | **3.10 W** |
| **Evidence** | live capture + staged capsule + measurement traces | capsule only; machine sold, installed BIOS unknown |

> **Chart colours everywhere:** 🟥 red = G16, 🟦 blue = PX13, 🟩 green = identical, ⬜ grey = clear / unresolved.

---

## 📉 The gap, and what a constant floor predicts

<p align="center"><img src="docs/charts/1-gap-model.svg" width="100%" alt="Idle package power 4.67 W vs 3.10 W and the predicted constant-offset pattern for browsing and video"></p>

```text
P_package(workload) = P_floor + P_activity(workload)

gap_idle      = P_floor(G16) − P_floor(PX13)          = 4.67 − 3.10 = 1.57 W    ← measured
gap_workload  = gap_idle + Δ(activity)                                           ← unmeasured
Δ(activity)   = (G16_work − G16_idle) − (PX13_work − PX13_idle)

constant floor  ⇒  Δ(activity) = 0     (prediction, not a result)
```

| Workload | A persistent gap would suggest | What would change that reading |
|---|---|---|
| **Screen-on idle** | a device, clock floor or recurring wakeup keeps part of the SoC active between events | a gap confined to *minimum* samples may vanish in matched averages |
| **Light browsing** | short bursts leave idle intervals that inherit the higher baseline | a *larger* gap in continuous scrolling points to rendering, memory traffic or scheduling |
| **YouTube 1080p** | display and I/O paths are active in all three workloads; a decoder-only cause cannot explain idle | a larger gap **only** in playback: check codec, fps, hardware decode, composition, network |

---

## 🧬 What the firmware requests

<p align="center"><img src="docs/charts/2-fabric-matrix.svg" width="100%" alt="Matrix of the seven DF C-state SMU table bytes and twelve initial feature bits, identical on both laptops"></p>

The processor branch matching both machines asks for **fabric C-states, FCLK shutdown, memory self-refresh and UCLK shutdown**, and leaves the separate **fabric power-gate field at 0**. Same bytes, same bitmaps. A difference in that byte therefore cannot explain 4.67 W vs 3.10 W. Either machine can still **spend less time** in a low-power state because of something *outside* this table.

### The path, in readable form

> Annotated from the report's traced code locations (module-relative RVAs). It is a reading aid, **not** decompiler output.

```text
SETUP                      AmdSetup+0x25  Global C-state   = 3   (Auto)   same on both
                           AmdSetup+0x50  DF Cstates       = 255 (Auto)   same on both
                           AmdSetup+0x134 LPDDR power down = 255 (Auto)   same on both
        │
PEI     ▼   CbsBasePeiSTX      Auto → setter skipped, token keeps its database default
            G16  0x1375-1393 → token 0x164 = 1      PX13 0x1352-136A → token 0x166 = 1
            G16  0x1620-163B → token 0x73  = 255    PX13 0x1596-15AB → token 0x75  = 255
        │
NBIO    ▼   AmdNbioPei         if (cpu & 0xFEFFFF01) == 0xB20F00          ← Strix Point
              request 0x228 bytes ── G16 0x6E6E   PX13 0x506D
              copy template v21 (552 B) ── G16 TE+0x19608   PX13 TE+0x133C8
              fixup stores         ── G16 0xADCB 0xADD5 0xADDE
                                      PX13 0x82EF 0x82FB 0x8309
              feature words ← 0xEBFFF7FD, 0x1EF5F1F2, 0x00000000   ← same on both
        │
DXE     ▼   AmdFabricStxKrkDxe  if (token_df >= 2) token_df = token_global
            G16 uses 0x164→0x73     PX13 uses 0x166→0x75           ← late sync only
        │
        ▼   SMU receives the table…  what it then DOES is not observed
            (final interpretation, achieved depth under active scanout: unresolved)
```

### What does differ in setup

<p align="center"><img src="docs/charts/3-config-bytemap.svg" width="100%" alt="Byte map of the three AMD setup stores, with differing offsets highlighted"></p>

| Store | Bytes | Differ | Notes |
|---|---:|---:|---|
| `PmfSetupVar` | 341 | **0** | identical, including bytes outside the 139 decoded scalar rows. OEM modes and effective limits can still differ |
| `AmdSetup` | 1,648 | **17** | system configuration, GPU host translation cache, memory clear, I²C/I3C, router options |
| `AMD_PBS_SETUP` | 384 | **15** | graphics group, sensor enablement, WLAN recovery, touchpad routing, board bus controls |

**Linked graphics group.** `AMD_PBS_SETUP +0x32` (PCIe x8 D3Cold) drives `+0x51` and `+0x52` (dGPU `_DSM` Function A and B). One handler writes `0x0101` at `+0x51`, another path can force all three on. PX13 = `1,1,1`, G16 = `0,0,0`. NVMe D3Cold and WLAN D3Cold are **disabled on both**. The link from these bytes to the ACPI table actually installed at boot is **unproven**.

<details>
<summary><b>Two smaller differences</b> that turned out not to matter much: Auto vs 30 W, and two slew indices</summary>
<br>

**Auto and 30 W converge.** PX13 `AmdSetup +0x1A2` = 15 (*Auto*): the setter is skipped and token `0x216` keeps its database value 3. G16 stores 3 (*30 W*) and writes it into `0x214`. In `AmdNbioPei`, record 3 of the 0x34-byte profile table is **identical in all 52 bytes** at file positions `0x13170` (PX13) and `0x193B0` (G16). The profile contains no demonstrated 4.67 W idle minimum.

**SMU template, 2 of 552 bytes differ:**

| Byte | G16 diagnostic name | PX13 | G16 |
|---|---|---:|---:|
| `0x175` | `SlewRateUpIndexVdd` | 2 | 0 |
| `0x179` | `SlewRateUpIndexSoc` | 2 | 0 |

The override flags next to them (`0x174`, `0x178`) are 1 on both, and init code can replace the index from tokens (`0x1ED` starts at 1 on PX13). These describe **transitions**, not a static idle voltage. Priority: low.
</details>

---

## 🎯 Ranked suspects

<p align="center"><img src="docs/charts/4-suspect-ranking.svg" width="100%" alt="Seven suspected causes on an ordinal priority scale"></p>

> **Ordinal priority, not watts.** No entry has a measured contribution, and the effects may overlap, so they must not be added up.

| # | Suspect | Why it ranks here | What would falsify it |
|---|---|---|---|
| **1** | **PCIe and dGPU power state** | PX13 enables three linked bytes the G16 clears. A live link can keep root complex, PHY, reference clocks and I/O domains awake. D3Cold needs device, parent driver and platform cooperation. Both boards carry shutdown logic, so the byte is a lead, not a verdict | package watts do not move with Eco ↔ Hybrid |
| **2** | **Display scanout, memory, fabric** | even at 60 Hz the display must meet pixel deadlines, which can constrain FCLK/UCLK/SOCCLK minima, DRAM self-refresh and controller sleep. Both images permit the savings. Actual dwell is unknown | no change between a static and a low-motion scene |
| **3** | **Peripheral wakeups** | Logitech `046D:C534` reported D0 and had a selective-suspend warning; WLAN power-off helper needs `WLD3 == 1` but AML initialises it to `0x55`; polling and interrupts can fragment deep sleep | removing receiver / radio changes neither wake rate nor watts |
| **4** | **SMU / CCX firmware** | both embedded subprograms and microcode differ. Version strings give no direction or magnitude | needs a matched second PX13 |
| **5** | **Silicon** | HX 370 enables two more cores and four more GPU CUs. Proportional core-count estimates are unreliable | not testable on one machine |
| **6** | **Windows power policy** | between captures the DC minimum rose 15 → 25 %, class-1 EPP 100 → 90, boost 2 → 0. No writer identified | duplicate plan at 5 % minimum, same EPP and cap |
| **7** | **Slew-rate indices** | 2 of 552 template bytes, transition-only | n/a |

---

## 🧱 Firmware and ACPI, side by side

<p align="center"><img src="docs/charts/5-firmware-mosaic.svg" width="100%" alt="Embedded firmware versions and the 80 ACPI templates compared by byte identity"></p>

<details>
<summary><b>ACPI power-transition findings</b> (static scan, no method was invoked)</summary>
<br>

| Area | What the code does | Limit |
|---|---|---|
| **GPU, PX13** `SSDT_37_CPMD3CLD` | `PB2` power resource in `_PR0/_PR2/_PR3`, `_S0W` 4. `_OFF` returns early when `GPCE == 2`; with `M239 == 1` it can call `PEGP.GC6I` or `SGPC(0)` depending on `TDGC`/`TGPC`, else `EC0.WEBC` and clears `M239` | template path; runtime renaming and electrical state unknown |
| **GPU, G16** `SSDT_56_Opt2Tabl` | `GPP9.PG00` with `_PR3`, `_S0W` returning 4, EC locks and a conditional GPU sequence. An `OemNv2T` alternative also exists | so a disabled AMD option does **not** mean the G16 lacks a shutdown path |
| **WLAN** | both `_S0W` = 3. `PWSR._OFF` can clear `PSTA` even when `WLD3` is missing or ≠ 1, skipping `P_OF`. `WLD3` initialised to `0x55` | `PSTA` alone cannot prove rail-off; boot-time replacement possible |
| **NVMe** | both describe `StorageD3Enable` | selected port, APST and link residency unknown |
| **ASUS / PMF** | WMI `WMNB`, AMD `APMF` entry present on both | mode and DC policy unknown |
| **`_LPI` / S0ix** | G16: S0i3 min residency 1,000,000 µs, wake 50,000 µs; PX13 carries different `_LPI` descriptions | cannot describe an awake desktop |
| **CPU** (G16) | 24 scopes, `_CST` 1/18/350 µs, `_LPI` min-residency/worst-wake 2/1, 36/18, 300/300 µs | do not map state 3 to package C6 |

```text
WLAN power-off helper (shared condition, both capsules)
    CPMGPIO0:  WLD3 = 0x55                     ← boot-time default in AML
    PWSR._OFF: if (WLD3 == 1) { P_OF() }       ← never true unless replaced at boot
               else           { PSTA = 0 }     ← status clears, rail may not
```
</details>

<details>
<summary><b>Embedded firmware verification and tooling</b></summary>
<br>

- Payloads verified in duplicate: PX13 SMU at `0x351F00` / `0x381900`, CCX at `0x3B0B00` / `0x3C1F00`. SMU expands to 393,216 B, CCX to 196,608 B.
- Ghidra 12.2, Xtensa little-endian. Direct-call traversal: **165 / 163** SMU candidates (PX13), **42 / 42** CCX. Broader pattern survey: **2,048 / 2,011** SMU, **596 / 593** CCX. Counts overlap.
- 22 load-displacement coincidences shortlisted, **none** proved a shared BIOS-table base. The firmware consumer of the seven bytes remains unresolved.
- G16: SMU/CCX **B.5D.B.0 / B.65.C.0**; B.5D.B.0 believed active from earlier notes, **unconfirmed**.
</details>

---

## 🧪 How to decide

<p align="center"><img src="docs/charts/6-hypothesis-matrix.svg" width="100%" alt="Matrix of G16 experiments against the explanations each can separate"></p>

```yaml
# one experiment = one row; run each on battery and on AC as separate studies
test_1_observer_and_receiver:
  baseline:   logger-only A/A to measure noise
  compare:    minimal vs full HWiNFO polling, then Logitech receiver connected vs disconnected
  record:     per-core activity, package watts
  supports:   "wakeup" lead if package watts follow polling or interrupts

test_2_graphics_route:
  compare:    Eco vs Hybrid, internal panel, 60 Hz, no external display, no GPU polling
  record:     display + audio functions, upstream bridge state, package watts, battery discharge
  warning:    if only battery watts move, the package reading is NOT explained

test_3_display_memory_coupling:
  hold:       graphics route and 60 Hz
  compare:    static desktop vs low-motion local scene, same brightness
  record:     memory / fabric clocks, core + graphics activity, panel self-refresh status
  supports:   display↔fabric lead if a clock step appears with little core activity
  note:       a missing sensor means "unknown", not "no effect"

test_4_wlan:
  compare:    associated idle vs Wi-Fi off, Bluetooth and USB fixed
  verify:     actual adapter and port state, otherwise this only tests radio traffic
```

<p align="center"><img src="docs/charts/7-protocol.svg" width="100%" alt="A-B-B-A measurement protocol with 10 minute settle and 5 minute windows"></p>

For video also log YouTube *Stats for nerds* (codec, resolution, fps, dropped frames), verify the decode engine separately, and compare local playback of the same encoded stream to isolate streaming overhead. Compare mean changes against repeated **unchanged** runs. **A change that lowers all three package means similarly supports a shared cause. A change limited to idle suggests workload activity already prevents that low-power state. A battery-only change is a platform saving, and leaves the package question open.** A second matched PX13 would be needed for a controlled cross-model claim.

---

## 🔬 Evidence and limits

<p align="center"><img src="docs/charts/8-evidence-ledger.svg" width="100%" alt="Waffle charts of audit ledger coverage for both firmware images"></p>

| Layer | PX13 (HN7306WU.318) | G16 (GA605WI.316) |
|---|---|---|
| **UEFI inventory** | 15 volumes · 675 file records · 2,409 sections · 36 NVAR | 11 volumes · 785 file records · 2,549 sections · 40 NVAR |
| **Executable sweep** | 553 PE32/TE sections (345 x64, 208 IA32) · 3,630,526 instructions | 564 sections (351 x64, 213 IA32) · 3,585,915 instructions |
| **Setup (HII/IFR)** | 17 packages · 236 forms · 70 stores · 1,647 question-like records | 18 packages · 323 forms · 72 stores · 3,302 question-like records |
| **Settings rows** | 896 scalar rows · 777 PEI tokens | 893 scalar rows (capsule values; live read failed, error 1314) |
| **ACPI** | 1 DSDT + 79 SSDT, all checksummed · 4,800 objects, 1,939 methods, 28 power resources | 30 AML tables + FADT · 3,602 objects, 1,419 methods, 22 power resources |
| **Public source** | 23 Linux / EDK II files checked | 23 Linux / EDK II files checked |

**Known gaps**
- Installed BIOS, NVRAM, loaded firmware, Windows policy, panel timing and the package log of the sold PX13 are **unknown**. 318 is a reference image.
- The **1.57 W** is arithmetic on two historical readings with no common time window, workload or sensor configuration. Battery discharge measures a different quantity.
- Runtime-generated HII, dynamic ACPI, EC internals, PSP, proprietary SMU transitions and board rails were not recovered.
- **No controlled package trial was completed**: the HWiNFO shared feed was missing, WPR profiling was denied (`0xc5585011`) and the desktop was in use. The one whole-laptop measurement (10.559 W time-weighted on DC) is unsuitable for package attribution.
- A set feature bit is a **request**. A table byte is a **request**. Neither is dwell time.

<details>
<summary><b>Ownership of a watt</b> (who decides what, and where measurement is missing)</summary>
<br>

```mermaid
flowchart TD
  A["Setup defaults or live NVRAM"] --> B["AMD CBS in PEI"]
  B --> C["Configuration tokens"]
  C --> D["CCX initialization"]
  C --> E["NBIO profile + feature words"]
  C --> F["Fabric policy in DXE"]
  G["Processor ID + template"] --> H["NBIO fixups"]
  E --> I["Candidate SMU requests"]
  H --> I
  A --> J["AMD PBS + OEM policy"]
  J --> K["Selected ACPI tables"]
  K --> L["Windows + device drivers"]
  L -.-> M["Device and fabric activity"]
  I -.-> M
  M -.-> N["Package telemetry"]
```

Solid arrows are static code paths. **Dotted arrows are hypotheses that need measurement.** The link between setup policy and the exact installed ACPI variant is also unresolved.
</details>

---

## 🗂️ Repository

| Path | What |
|---|---|
| [`docs/original-report.md`](docs/original-report.md) | the **full, unmodified** consolidated report: both firmware investigations with every offset, table and caveat |
| [`docs/charts/`](docs/charts) | the SVG graphics above |
| [`tools/make_charts.py`](tools/make_charts.py) | regenerates all charts, standard library only: `python tools/make_charts.py` |

**Supporting evidence archives** (`GA605WI_316_Evidence.zip`, `HN7306WU_318_Evidence.zip`) are described in the original report but are **not** part of this repository.

*Firmware images are ASUS's and are not redistributed here. No firmware, EC, driver, hardware or power-plan writes were performed in this investigation.*
