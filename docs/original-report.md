# ASUS G16 and PX13 | Why a 1.57 W gap could persist
19 December 2026 · GA605WI 316 and HN7306WU 318 · Windows 11

## What the readings establish

The owner recalled HWiNFO package floors of 4.67 W on the G16 and 3.10 W on the PX13. The G16 figure is 51% higher. The owner also reports roughly the same absolute gap during light browsing and YouTube 1080p playback. Only idle has two numeric endpoints. No synchronized traces survive for the sold PX13. Its installed BIOS is unknown. The two firmware reports follow in full, with the comparative report first. Its fabric result supersedes the earlier G16-only ranking.

| Workload | What a persistent gap would suggest | What would change that interpretation |
|---|---|---|
| Screen-on idle | A device, clock floor or recurring wakeup keeps part of the SoC active between events. | A difference confined to minimum samples may disappear in matched averages. |
| Light browsing | Short bursts leave idle intervals. A higher baseline can carry into those intervals. | A larger gap during continuous scrolling points toward rendering, memory traffic or CPU scheduling. |
| YouTube 1080p | The display and I/O paths remain active across all three workloads. A decoder-only cause cannot explain idle. | A larger gap only during playback warrants checking codec, frame rate, hardware decoding, composition and network activity. |

For matched averages, subtract each laptop’s own idle watts from its workload watts. The difference between those increments equals the workload gap minus the idle gap. If both gaps are 1.57 W, the incremental difference is zero. This is a prediction, not a measured result. Comparing an idle minimum with a playback average cannot establish it. A constant sensor offset could mimic the same pattern.

## How the extra package power could arise

1. **Graphics and PCIe.** The PX13 enables x8 D3Cold and two related GPU functions. The G16 has a separate NVIDIA control path. Both include shutdown logic. If the G16 link or its controller stays active, the APU may keep I/O clocks running between transfers. The NVIDIA chip’s own rail primarily affects whole-system draw. A battery-only improvement would leave the package question open. [Microsoft on D3cold prerequisites](https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/using-d3cold-support-interface)
2. **Display scanout and memory.** Fetching pixels on schedule limits how long memory can pause. Panel timing, buffering and self-refresh can therefore change controller and fabric activity even at 60 Hz. Video changes frames frequently, weakening a purely static-panel self-refresh explanation if the gap persists. A common minimum clock restriction could persist. OLED area and brightness affect battery draw directly. Neither panel size nor 32 versus 24 GB establishes an APU wattage penalty. [AMD display controls in the kernel documentation](https://docs.kernel.org/gpu/amdgpu/driver-core.html) illustrate separate mechanisms. Windows runtime states remain unknown.
3. **Recurring wakeups.** Polling, USB and WLAN activity can break long quiet intervals into short ones, reducing time in deep sleep even with low average CPU utilization. A receiver observed in D0 is a test lead. Establish whether removing it changes wake frequency and package watts together.
4. **Silicon and firmware.** The HX 370 and AI 9 365 have different enabled resources. Disabled or sleeping units make proportional core-count estimates unreliable. Different power-management firmware, voltage requirements, temperature and sensor accounting could shift the floor. No per-domain measurements isolate these effects. The two upward slew settings describe transitions and supply no evidence of a fixed idle voltage difference.

## How to decide

Start with the paired G16 protocol in section 8 below. Run the same idle, browser replay and video sequence under each condition. Keep 60 Hz, matched luminance, fixed DC policy and a warmed browser. Use a fixed page set and scroll cadence. For video record YouTube Stats for nerds codec, resolution, fps and dropped frames. Verify the decoding engine separately. Compare against local playback of the same encoded stream where available to isolate streaming overhead. Record package and battery watts separately. Compare mean changes against repeated unchanged runs.

A change that lowers all three package means similarly supports a shared cause. A change limited to idle suggests that workload activity already prevents that low-power state. A battery-only change supports a platform saving. A second matched PX13 would be needed to establish a cross-model difference under controlled conditions. No fraction of 1.57 W is proven recoverable.

---

# ProArt PX13 vs Zephyrus G16 | What the firmware requests at idle

**HN7306WU.318 · Ryzen AI 9 365 · 24 GB · RTX 4050 Laptop**  
**GA605WI.316 · Ryzen AI 9 HX 370 · 32 GB · RTX 4070 Laptop**  
19 December 2026 · Read-only firmware analysis

**The PX13 has the same seven fabric settings as the G16 on the matching Strix Point initialization path.** Both set the separate fabric power-gating field to zero. This weakens the leading hypothesis in the G16 report. A simple difference in that byte cannot explain the reported 4.67 W versus 3.10 W. Either machine could still spend less time in a low-power state because of other constraints.

The largest actionable difference I found is how the two boards describe discrete graphics power transitions. Both contain a power-off path. The most useful next observation is whether changing the G16's graphics route changes **CPU package watts** alongside a verified device-state change. No savings estimate follows from the static data.

## 1. Identity and evidence limits

[ASUS Canada](https://www.asus.com/ca-en/laptops/for-creators/proart/proart-px13-hn7306/where-to-buy/) lists HN7306WU-DB72T-CB, part 90NB14M1-M001Z0. The [Canadian launch announcement](https://www.globenewswire.com/news-release/2024/07/30/2921294/0/en/All-New-ASUS-ProArt-PX13-and-ProArt-P16-Are-Now-Available-in-Canada.html) identifies the 365, 24 GB and RTX 4050 combination. This corrects the earlier 32 GB description. ASUS distributes the BIOS for the HN7306WU model family. The retail suffix comes from the Canadian configuration.

I used the existing download HN7306WUAS318.zip. Its SHA-256 matches the **EZ Flash** entry dated 4 August 2026 on [ASUS Support](https://www.asus.com/us/supportonly/hn7306wu/helpdesk_bios/). The Windows installer has a different hash. The archive was unpacked for offline analysis only.

|Input|Bytes|SHA-256|
|---|---:|---|
|HN7306WUAS318.zip|14,421,313|6405472871fa8cd9b5960b355e98937f4172bf10c14594128c96b220d784a791|
|HN7306WUAS.318|33,556,480|40a0fe09e020400e0206e16d262acf63c839283f20a59cf60f60f7f3e84665d6|
|GA605WI.316 comparison capsule|33,556,480|f7bf5db9e0cc2d664a3f846953e60a4dbbdfde955ebb0d09f5724ab63a986f42|

The sold PX13's installed BIOS, NVRAM, ACPI namespace, loaded firmware revisions, Windows policy, charge source, panel timing, drivers and package sensor log are unknown. Version 318 is a reference image. The nominal 1.57 W gap is arithmetic on two historical readings. The readings lack a common time window, workload and sensor configuration. Battery discharge measures a different quantity. No inference here requires that 3.10 W be attainable on the G16.

## 2. Ranked conclusions

|Priority|Comparison|What it changes|
|---|---|---|
|1. GPU and PCIe route|PX13 enables three linked graphics bytes. G16 disables them in its AMD store and includes separate NVIDIA ACPI templates.|Test runtime device and upstream link state. Counting these as three independent causes would exaggerate the evidence.|
|2. Display, memory and fabric activity|Same fabric initialization, LPDDR Auto setting and initial deep-sleep eligibility. Different platforms and memory capacity.|Compare actual state dwell, memory traffic and display constraints with the G16's existing 60 Hz baseline.|
|3. Internal power firmware|Both SMU and CCX subprograms differ, as do microcode patches.|Firmware-internal behavior remains a possible source of differences. Version numbers alone give no direction or magnitude.|
|4. Supply transitions|Only two of 552 template bytes differ. They map to upward slew indices and can be superseded.|Low priority for steady idle. No evidence of a lower static voltage floor.|
|5. Shared defaults|PMF store matches in every byte. The two system configuration routes converge on the same candidate profile.|Deprioritize the setup labels as explanations. OEM callbacks and operating modes can still diverge.|

~~~mermaid
flowchart TD
  A["Image defaults or live NVRAM"] --> B["AMD CBS in PEI"]
  B --> C["Configuration tokens"]
  C --> D["CCX initialization"]
  C --> E["NBIO profile and feature words"]
  C --> F["Fabric policy in DXE"]
  G["Processor ID and template"] --> H["NBIO fixups"]
  E --> I["Candidate SMU requests"]
  H --> I
  A --> J["AMD PBS and OEM policy"]
  J --> K["Selected ACPI tables"]
  K --> L["Windows and device drivers"]
  L -.-> M["Device and fabric activity"]
  I -.-> M
  M -.-> N["Package telemetry"]
~~~

The diagram separates code paths from runtime outcomes. Dotted links require measurements. The link between the setup policy and the exact installed ACPI variant also remains unresolved.

## 3. CPU, fabric and memory

Code positions below are module-relative virtual addresses in hexadecimal. Table positions are byte displacements. The setup bytes come from the update image. The operating system may see different values.

|PX13 control|Image value|Boot path|
|---|---|---|
|AmdSetup +0x25, Global C-state Control|3 Auto|CbsBasePeiSTX 0x1352–136A bypasses the setter at 3. Token 0x166 starts at 1. AmdCcxZen5Pei reads it at 0x1F4A and branches on 1 at 0x1F77.|
|AmdSetup +0x50, DF Cstates|255 Auto|CbsBasePeiSTX 0x1596–15AB skips its override. Token 0x75 starts at 255. AmdNbioPei 0x45DE–4638 preserves the DF bit for 255, sets it for 1 and clears it otherwise.|
|Later fabric synchronization|Automatic path|AmdFabricStxKrkDxe 0xB55–B7B copies 0x166 into 0x75 if the latter is at least 2. G16 uses 0x164 and 0x73. The later copy does not establish a prior PEI result.|
|AmdSetup +0x134, LPDDR Power Down Enable|255 Auto|CbsSetupDxeSTX 0x8E6D–8E86 tests the automatic case and skips the callback. The effective controller mode remains unknown.|

The three PX13 PcdPeim raw sections have identical hashes. The local token directory starts at 0x290 versus 0x288 on the G16. A blank initial scalar in the CSV means the decoder did not recover an initialized value. Token numbers are specific to each build.

### Fabric fixup

AmdNbioPei requests 0x228 bytes at 0x506D. Its template helper at 0x8D98 references 0x09BCD360, TE file position 0x133C8. The call at 0x5102 leads to 0x8290. The predicate uses 0xB20F00 and mask 0xFEFFFF01. This branch is consistent with the identified CPU family. Only the G16 had a live CPUID check. The PX13 stores at 0x82EF, 0x82FB and 0x8309 match the G16 stores at 0xADCB, 0xADD5 and 0xADDE. A conditional call at 0x511E follows the PX13 fixup.

|Field in version 21|Position|Both templates|PX13 fixup|G16 fixup|
|---|---:|---:|---:|---:|
|DfCstateConfigOverride|0x104|0|1|1|
|DfCstateMmStutterOptEn|0x105|0|1|1|
|DfCstateDceElptModeEn|0x106|0|0|0|
|DfCstatePwrGateEn|0x107|0|0|0|
|DfCstateFclkPwrDnEn|0x108|0|1|1|
|DfCstateSelfRefrEn|0x109|0|1|1|
|DfCstateUclkPwrDnEn|0x10A|0|1|1|

The field names in smu_interface.csv come from the G16 version-21 diagnostic loads. I mapped them to the PX13 by version, size, layout, byte comparison and matching operations. The G16 label addresses are retained explicitly. Individual names lack independent confirmation in the stripped PX13 path. The full 552-byte comparison includes gaps outside the 205 mapped elements.

The two common templates also carry DfLightCstateConfigOverride 1, hysteresis 8/2, success delay and scale 4/2, saturation and threshold 7/6, failure decrement 2 and burst filter and scale 3/0. DisableZ8, DisableZ9 and DisableZ10 are 0, 1 and 1. These are raw template values. There is no verified time unit or measured residency for them.

### Feature requests

The matching branch at 0x8046 writes 0xEBFFF7FD to 0x128, 0x1EF5F1F2 to 0x12A and zero to 0x129. The two initial bitmaps match the G16. Of 63 indexed positions, 58 have matching PX13 label references. The individual tests for bits 29, 41, 48, 53 and 54 occur at 0x8A31, 0x8B48, 0x8C05, 0x8C6E and 0x8C89.

|Initial features|Bits|Value on both|
|---|---|---|
|FCLK and SOCCLK DPM|12, 13|Set|
|Display clock DPM and low-power display clocks|17, 24|Set|
|GFX DPM and deep-sleep GFXCLK|20, 21|Set|
|Deep-sleep SOCCLK and FCLK|22, 29|Set|
|Light DF C-state|41|Clear|
|DF C-states|48|Set|
|CC6 and deep-sleep UMC clock|53, 54|Set|

An exception shows why these are initial values. Both builds check the same PPI GUID 745dfc73-c401-4ced-8d3b-1a82f3dadcf8. On the matching conditional path the PX13 masks off FCLK DPM with 0xFFFFEFFF at 0x46E5. G16 0x6407–642C zeros all three words. The G16 trace associated this check with capsule updating. There is no evidence this path applied during desktop use. Public SMU names can differ from the local diagnostics, including bit 62. The local labels take priority.

## 4. Which setup differences survive closer inspection?

I compared the complete contents of the three identically sized AMD stores. Their 2,373 bytes contain 32 differences, all associated with named questions. A separate question-level comparison required matching GUID, store size, module, store name, offset, width, normalized form and prompt, and a unique pair. Of 760 unique pairs, 728 agree and 32 differ. The generic Setup layouts have different sizes, 146 and 156 bytes, so their questions remain unpaired.

|Store|Length|Changed bytes|Interpretation|
|---|---:|---:|---|
|PmfSetupVar|341|0|Even the bytes outside the 139 decoded scalar rows match. OEM modes and effective PMF limits may still differ.|
|AmdSetup|1,648|17|Includes system configuration, GPU host translation cache, memory clear, I²C/I3C and router options.|
|AMD_PBS_SETUP|384|15|Includes the graphics group, sensor enablement, WLAN recovery, touchpad routing and board-specific bus controls.|

### The graphics flags form a linked group

PX13 has 1 at AMD_PBS_SETUP +0x32, +0x51 and +0x52, while G16 has 0 at all three. The first is D3Cold Support for the PCIe x8 slot. The others are Discrete GPU _DSM Function A and B. These are distinct from NVME D3Cold and WLAN D3Cold, which are disabled in both stores.

In PX13 AmdPbsSetupDxe the dispatch at 0x1B2E–1B39 reaches the handler for question 2015 (0x7DF). At 0x1B89–1BB2 it reads +0x32. A value of one writes the 16-bit value 0x0101 at +0x51, setting both bytes. Zero clears the pair. Another path through 0x1BA3 can force all three on. G16 has the corresponding logic at 0x1B07–1BEB. Independent initializer stores also reproduce the difference in AmdCpmOemInitPeim at PX13 0xD99–DC6 and G16 0xD88–DE8. This confirms a setup dependency. The end-to-end link from those three bytes to the ACPI table actually installed at boot remains unproven.

### Auto and 30W can converge

PX13 AmdSetup +0x1A2 is 15, labeled Auto. CbsBasePeiSTX 0x197E–1998 skips the setter, leaving token 0x216 at its database value of 3 on this path. G16 stores 3, labeled 30W, and writes it into 0x214 at 0x1AB5–1AD5. In AmdNbioPei both Strix branches use a 0x34-byte stride. **Record 3 is identical in all 52 bytes** at file positions 0x13170 and 0x193B0 respectively. The comparison and digest are in profile.csv. Other writers can intervene. This profile contains no demonstrated 4.67 W idle minimum.

### The two SMU template differences

|Table byte|G16 diagnostic name|PX13|G16|
|---|---|---:|---:|
|0x175|SlewRateUpIndexVdd|2|0|
|0x179|SlewRateUpIndexSoc|2|0|

The neighboring override flags at 0x174 and 0x178 are 1 on both templates. In PX13 AmdNbioPei, 0x947C–94B6 replaces the VDD group when token 0x1EF differs from 15. At 0x94BC–9503 a nonzero 0x1ED replaces the SoC group with 0x1ED, 0x1EC and 0x1EB. Token 0x1ED starts at 1 on PX13, so the SoC template index can be replaced during initialization. The G16 counterparts are at 0xCFA0–D027 with token numbers two lower. Several replacement values lack initialized scalar bytes in the decoded database. The effective index, its physical units and any power effect remain unknown.

## 5. ACPI power transitions

I ran the same static table scan on both capsules, in addition to the prior G16 live capture. **54 of 80** PX13 DSDT and SSDT templates have byte-identical copies somewhere in the G16 capsule. The other 26 include the main DSDT, graphics, WLAN and some NVMe policy. A different checksum or binary layout alone does not establish a functional change.

|PX13 template and disassembly lines|What the code does|Limit|
|---|---|---|
|SSDT_37_CPMD3CLD 1225–1317|PB2 declares the M237 resource in _PR0, _PR2 and _PR3 with _S0W 4. Its _OFF returns early when GPCE is 2. When M239 is 1, the path can use PEGP.GC6I or SGPC(Zero) depending on TDGC and TGPC. The non-early path calls EC0.WEBC and clears M239.|PB2 is a template path. Runtime renaming, branch values and electrical state are unknown.|
|Same table 1347, 1440, 1450, 1499, 2169, 2315|PEGP, its _PS0, _PS3 and _DSM, companion HDAU and NPCF are present.|A display endpoint alone is insufficient to establish whole-device power.|
|SSDT_55_WLAN 171, 198, 249, 276, 339|Both _S0W declarations are 3. PWSR._OFF can clear PSTA even if WLD3 is missing or different from one, in which case P_OF is skipped. SSDT_24_CPMGPIO0 line 180 initializes WLD3 to 0x55.|The G16 static WLAN helper shares this condition. PSTA alone cannot prove rail-off. A boot-time replacement of 0x55 is possible.|
|SSDT_03_NVME and SSDT_64_NVME|Both contain storage power descriptions, including StorageD3Enable.|No conclusion on selected port, NVMe APST or link residency.|
|DSDT_61_Notebook 12887, 13116 and SSDT_50_CPMPMF 294|ASUS WMI data, WMNB and the AMD APMF entry exist.|No methods were invoked. Mode and DC policy are unknown.|
|SSDT_77_MSLPIDIS and SSDT_78_CPMMSLPI|Different _LPI descriptions coexist.|These cannot establish the state of an awake Windows desktop.|

For comparison, G16 SSDT_56_Opt2Tabl contains GPP9.PG00 at line 739, _OFF at 806, _PR3 at 876 and _S0W returning 4 at 880. It uses EC locks, state checks and a conditional GPU sequence. The prior live G16 namespace also exposed GPP9.PG00. This explains why a disabled AMD option cannot establish that the G16 lacks a shutdown mechanism. G16 also carries an OemNv2T alternative. The PX13 CPMD3CLD is 16,896 bytes versus 7,174 in G16. Comparing only that named pair would miss the alternative G16 implementation.

## 6. Embedded firmware

|Embedded component|HN7306WU.318|GA605WI.316|Finding|
|---|---|---|---|
|Off-chip SMU subprograms 0 / 1|B.5D.4.0 / B.65.4.0|B.5D.B.0 / B.65.C.0|Different decompressed hashes|
|CCX core initialization and PM 0 / 1|B.5D.4.0 / B.65.4.0|B.5D.B.0 / B.65.C.0|Different decompressed hashes|
|Microcode patch instances 0 / 1|B.20.40.1B / B.60.0.E|B.20.40.32 / B.60.0.32|Different patch ranges|
|USB Type-C DP, USB SS, USB4|3.77.72.93, 3.73.94.20, 3.91.47.47|Same|All three corresponding capsule ranges match by SHA-256|

These are parser-reported version strings. ASUS BIOS numbers do not determine the ordering of embedded component revisions across products. I verified the two copies of each PX13 power payload. The first SMU entries are at 0x351F00 and 0x381900, CCX at 0x3B0B00 and 0x3C1F00. Each expands to 393,216 bytes for SMU or 196,608 bytes for CCX.

I used Ghidra 12.2 in little-endian Xtensa mode, as in the G16 audit. Direct-call traversal from candidate entries 0xE70 and 0xE68 recovered 165 and 163 candidate addresses for SMU. CCX seeds 0xD20 and 0xD18 gave 42 each. A broader entry-pattern survey produced 2,048 and 2,011 SMU candidates and 596 and 593 CCX candidates. These counts overlap. A third pass shortlisted 22 displacement coincidences. None established that the code reads the same BIOS table base. The internal firmware consumer, final applied policy and active subprogram remain unresolved. EC-facing UEFI modules and ACPI calls are present. No independent live EC dump or external controller firmware was obtained.

## 7. Coverage and verification

|Layer|PX13 result|
|---|---|
|UEFIExtract A76|15 volumes, 675 file records, 2,409 sections, 36 NVAR records and four microcode records including duplicates|
|Capstone PE32 and TE sweep|553 executable sections, 345 x64 and 208 IA32. All entry RVAs land on decoded boundaries. Across 448 distinct binaries, 3,630,526 instructions and 13,147,615 of 13,148,032 code bytes decoded. Linear sweeps can include data.|
|HII and IFR|17 recognized English packages, 236 form records, 70 store declarations and 1,647 question-like records including actions and references. Unsupported strings, conditions and hidden questions remain possible.|
|Configuration|896 matched scalar rows, 777 PEI tokens and 107 proximity-based candidate links. Only individually traced links carry semantic conclusions.|
|ACPI|One DSDT and 79 SSDTs passed checksums. Two further IVRS and TPM2 candidates failed checksum and are excluded from AML totals. 4,800 indexed objects include 1,939 methods and 28 power resources. The G16 static comparison covers 84 AML templates.|
|Source comparison|23 public Linux and EDK II source references checked via GitHub MCP. Paths and blob IDs are in github.json. No firmware uploaded to GitHub.|
|Audit ledger|205 original questions in 21 domains. 42 have partial static evidence, three have SKU references, one has a historical observation and 159 remain unresolved. The 205 mapped SMU table elements are a separate inventory.|

Combined AML disassembly encountered conflicting declarations across alternatives. Per-table iASL disassembly with selected dependencies produced the indexes. INTGPPA reported a conflicting _GPE declaration. No runtime namespace is inferred from that table. The capsule scan cannot recover all dynamically generated objects. A missing _CPC or _CST declaration in the static index is inconclusive.

The evidence ZIP includes the comparison tables, Ghidra scripts, audit ledger and two independently runnable Python verification scripts. The scripts recheck extracted evidence against the capsule bytes. They do not execute firmware. This is a static power-policy analysis with direct code traces and broad inventory coverage. It leaves individual functions, runtime conditions and controller behavior unresolved.

## 8. Three G16 tests that would discriminate between explanations

1. **Check the observer and receiver separately.** Establish logger-only variability, then compare minimal versus full HWiNFO polling. With the lighter logging configuration held fixed, repeat with the previously identified Logitech receiver connected and disconnected. Record core activity and package power. A difference that follows polling or interrupts would justify investigating wakeups first.
2. **Check graphics routing.** Compare supported Eco and Hybrid modes on the internal display at the same 60 Hz timing, without external displays or GPU polling. Record the display and companion audio functions, upstream bridge state, CPU package power and independent battery discharge. If only battery watts move, a direct explanation for the package reading is weak.
3. **Check display and memory coupling.** Keep the graphics route and 60 Hz fixed. Compare a static desktop and a low-motion local scene of similar brightness. Capture available memory and fabric clocks, core activity, graphics activity and panel self-refresh status. A reproducible clock step with little core activity would strengthen this lead. A missing sensor is unknown.

Use battery and AC as separate experiments. Keep the same Windows and ASUS modes, brightness, charge range and thermal conditions. Allow stabilization and use five-minute A–B–B–A windows with a second boot for replication. Keep the screen awake. Report time-weighted watts, median, P10/P90, minimum, missing fraction and logger-only variation. Compare paired changes against control variability. Keep actual wake events in the analysis and exclude transitions using the same rule for all runs. These are prospective tests. No settings were changed.



---

# Zephyrus G16 | What firmware 316 requests at idle

**19 December 2026 · GA605WI · Ryzen AI 9 HX 370 · Windows 11**

The strongest firmware finding is a distinction between **fabric idle, clock shutdown and fabric power gating**. In the processor branch matching this G16, AMD's early boot code requests fabric C-states and initializes the individual fabric power-gating field to zero. It also sets the FCLK shutdown, memory self-refresh and UCLK shutdown fields to one. The final state of the hardware remains unmeasured.

The owner reports a repeatable G16 HWiNFO package floor around 4.7 W, previously 4.67 W. The historical ProArt PX13 reading was 3.10 W. The nominal difference is 1.57 W. The PX13 was sold and its log is unavailable. The gap cannot be partitioned into watts per setting or guaranteed recoverable. The exact SKU of the PX13 firmware is unknown.

## Ranked findings

|Priority|Evidence|Consequence for the investigation|
|---|---|---|
|1|The matching processor fixup sets the DF override byte to 1 and DfCstatePwrGateEn to 0. The regular DF C-state bit begins set, the light DF bit clear.|The best firmware lead is the choice of substate inside the fabric policy. A final table read or matched comparison platform would be needed to establish a difference.|
|2|Global C-state and DF Cstates are both Auto in the image. DXE explicitly copies the global policy when the fabric token remains automatic.|A global C-state toggle alone is unlikely to reveal the individual power-gating decision. PEI and DXE consumers run at different phases.|
|3|The same Logitech 046D:C534 receiver appeared in a previous selective-suspend warning and currently reported D0. Selective suspend policy was already enabled.|This is the cheapest peripheral comparison. D0 during use does not prove a continuous wake problem.|
|4|The WLAN power-off helper requires WLD3 equal to one. Captured AML initializes it to 0x55. The endpoint has conflicting wake-depth declarations.|WLAN deserves an isolated trial. Disabling the radio may leave the PCIe function active.|
|5|The base Windows plan changed between captures. The DC minimum rose from 15% to 25%, class-1 EPP changed from 100 to 90 and boost changed from 2 to 0 on both sources.|Preserve a timestamped baseline. No writer has been identified. No change can be assigned a watt value from these observations.|
|6|The internal desktop was already at 2560×1600 and 60 Hz. Display clock and memory constraints have separate controls.|Test composition and panel self-refresh under fixed timing. Actual DCFCLK, PSR and stutter residency remain unknown.|

### Ownership and evidence

~~~mermaid
flowchart TD
  A["ASUS setup defaults"] --> B["AMD CBS in PEI"]
  B --> C["Platform configuration tokens"]
  C --> D["CCX initialization"]
  C --> E["NBIO feature selection"]
  C --> F["Fabric DXE synchronization"]
  G["Processor ID and package"] --> H["SMU table fixup"]
  H --> I["SMU interface table"]
  E --> J["SMU policy requests"]
  I --> J
  K["Windows and AMD drivers"] --> L["ACPI and device requests"]
  L --> M["Runtime constraints"]
  J --> N["Actual clock and power states"]
  M --> N
  N --> O["Package telemetry"]
~~~

The upper paths are based on static traces. Windows requests, actual residency and package telemetry were not captured together. The arrow into runtime states is a hypothesis to test.

## 1. Firmware identity and scope

The ASUS archive's recorded [download origin](https://dlcdnets.asus.com/pub/ASUS/GamingNB/Image/BIOS/122663/GA605WIAS316.zip?model=GA605WI) is from the existing local provenance record. The ZIP hash matches that record. Its 33,556,480-byte member matches the file staged by Windows for GA605WI.316. SHA-256 is `f7bf5db9e0cc2d664a3f846953e60a4dbbdfde955ebb0d09f5724ab63a986f42`. The current SMBIOS version agrees. This is a staged-image comparison. A complete SPI readback and running NVRAM are separate evidence.

|Work performed|Result|Limit|
|---|---|---|
|UEFIExtract A76 inventory|11 volumes, 785 file records, 2,549 sections, 40 NVAR records|Includes repeated firmware regions. Parser warned of non-UEFI data and a compressed volume-top file.|
|Capstone executable sweep|564 PE32/TE image sections, 351 x64 and 213 IA32. 456 distinct hashes. All entry points fell on decoded instruction boundaries.|3,585,915 decoded instructions in a linear sweep. Code sections may include data. 496 bytes were skipped. This is a coverage measure, not semantic recovery.|
|Setup forms|18 recognized English IFR packages in 17 images, 323 form records, 72 store declarations, 3,302 question-like records including actions and references.|512 have prompt ID zero. Duplicate forms remain visible. Captured guard prefixes do not evaluate all runtime visibility conditions. Only recognized package encodings are included.|
|Serialized settings|893 scalar rows matched by store name, GUID and length in the five primary setup modules.|These are capsule values. Live reads failed with privilege error 1314.|
|ACPI|30 AML tables plus FADT. All 31 matched earlier captures and passed size/checksum checks. 3,602 lexical objects including 1,419 methods and 22 power resources.|Selective cross-table disassembly was necessary. No ACPI methods were invoked.|
|Power firmware|Two SMU and two CCX payloads independently decompressed and verified, each duplicated in another region.|The running subprogram could not be verified.|
|GitHub MCP|23 public source files from torvalds/linux and tianocore/edk2. Blob hashes and paths are in github.json.|The connector returned no installed private repositories. Local binaries were analyzed locally. No upload to GitHub.|

## 2. CPU and fabric control flow

All hexadecimal code locations below are relative virtual addresses inside the named extracted module. Table-relative fields, PE file positions, NVAR offsets and capsule positions use different coordinate systems.

|Question|AmdSetup byte|IFR standard / serialized|Verified link|
|---|---|---|---|
|Global C-state Control, Q16|0x25|Auto / 3|CbsBasePeiSTX 0x1375–1393 skips the Set8 call for 3. The PEI database initializes token 0x164 to 1. AmdCcxZen5Pei 0x2B84–2C48 selects its initialization branch for 1.|
|DF Cstates, Q46|0x50|Auto / 255|CbsBasePeiSTX 0x1620–163B skips the Set8 call for 255. Token 0x73 starts at 255. AmdNbioPei 0x631D–638E preserves the corresponding feature bit for 255, sets it for 1 and otherwise clears it on that branch.|
|LPDDR Power Down Enable, Q242|0x134|Auto / 255|CbsSetupDxeSTX 0x8CA0 and 0x8D19–8D32 compare to 255 and skip the override callback on equality. The neighboring LPDDR PHY option is also Auto.|
|DDR Power Down Enable, Q136|0xB6|Auto / 255|Separate DDR question. It is not evidence that the LPDDR controller is using that value.|

The three raw PcdPeim database sections have identical hashes. The local token table begins at 0x288. The standard [EDK II database header](https://github.com/tianocore/edk2/blob/master/MdeModulePkg/Include/Guid/PcdDataBaseSignatureGuid.h) and [PEI PCD interface](https://github.com/tianocore/edk2/blob/master/MdePkg/Include/Ppi/Pcd.h) match the observed signatures. On IA32 the byte read/write slots are +4 and +0x3C. One-byte default descriptors for tokens 0x164 and 0x73 point to database offsets 0x153B and 0x1518. The 69 rows in pei_cross_references.csv are candidate associations generated by nearby instructions. The two paths above received manual checks.

**What resolves Auto?** The later x64 AmdFabricStxKrkDxe routine tagged FabricPiePwrMgmtInit reads 0x73. Values below two bypass the copy. Otherwise it reads 0x164 and supplies that value to 0x73. The diagnostic references at 0xBBE and 0xBDC identify PcdAmdCStateMode and PcdAmdFabricCstate. The protocol GUID matches [EDK II PCD](https://github.com/tianocore/edk2/blob/master/MdePkg/Include/Protocol/Pcd.h). Its 64-bit Get8 and Set8 slots are +8 and +0x78. This confirms synchronization in DXE. It does not retroactively change the earlier PEI decision.

## 3. The seven fabric fields

The live CPUID leaf 0x80000001 returned EAX 00B20F40 and EBX 10000000. AmdNbioPei's predicate at 0xE19D matches the 0xB20F00 family/model pattern and package nibble 1 under its supplied mask. The lower model nibble is not required by that call. In the matching branch, the feature words initially become 0xEBFFF7FD and 0x1EF5F1F2. The third starts at zero.

At 0x6E6E the code requests a 0x228-byte buffer. The template path at 0xC870 references a 552-byte version-21 image at TE file position 0x19608. At 0x6F2A control passes to SmuFixupPlatformConfig. The CPU-specific stores at 0xADCB, 0xADD5 and 0xADDE produce the seven bytes below. A conditional call at 0x6F46 can intervene before the diagnostic routine at 0xB948. The loads and their format strings identify each byte independently.

|Relative field|Firmware name|Template|Matching fixup|Diagnostic load RVA|
|---|---|---:|---:|---|
|0x104|DfCstateConfigOverride|0|1|0xC0F5|
|0x105|DfCstateMmStutterOptEn|0|1|0xC109|
|0x106|DfCstateDceElptModeEn|0|0|0xC11D|
|0x107|DfCstatePwrGateEn|0|0|0xC131|
|0x108|DfCstateFclkPwrDnEn|0|1|0xC145|
|0x109|DfCstateSelfRefrEn|0|1|0xC15C|
|0x10A|DfCstateUclkPwrDnEn|0|1|0xC170|

The naming and stores support a specific conclusion. The matching branch asks for clock and memory savings while leaving the separate fabric gate field clear. No code change or watt estimate follows from this alone. A later board callback, a firmware-internal interpretation, silicon restrictions or an unmet entry condition may change the result. A PX13 with the same bytes would weaken this explanation of the difference.

The template also contains DfLightCstateConfigOverride = 1, CcmHystDly = 8, Ccmhystscale = 2, success delay/scale = 4/2, saturation/threshold = 7/6, failure decrement = 2 and burst filter/scale = 3/0. These are raw values without verified units. DisableZ8 / DisableZ9 / DisableZ10 are 0 / 1 / 1 in the template. Do not equate these with achieved states or OS C-state labels. A nearby initialization of a 0x180-byte object belongs to AMD_PBS_SETUP and must not be interpreted as this SMU table.

### Feature mask interpretation

|Initial request|Bits|Evidence|
|---|---|---|
|FCLK / SOCCLK DPM|12 / 13 set|Local feature diagnostic and public reference|
|Deep sleep SOCCLK / FCLK|22 / 29 set|Separate from fabric C-state support|
|DF light C-state|41 clear|Upper word mask 0x200 at 0xB72D|
|DF C-states|48 set|Upper word mask 0x10000 at 0xB7EA|
|CC6 / deep sleep UMC clock|53 / 54 set|Eligibility requires additional conditions|

The code checks for a capsule-update PPI at 0x140A7. The conditional all-zero case at 0x63D8–642F is associated with that path. It cannot be treated as normal boot policy. The [public SMU feature header](https://github.com/torvalds/linux/blob/master/drivers/gpu/drm/amd/pm/swsmu/inc/pmfw_if/smu_v14_0_0_pmfw.h) and local diagnostics differ on some names, including bit 62. The local module takes priority. A set feature bit is separate from dwell time.

## 4. ACPI and device paths

- **CPU.** SSD3 contains 24 processor scopes with identical _CST, _LPI, _CPC and _PSS descriptions. _CSD and _PSD each show 12 dependency groups of two. _CST reports 1, 18 and 350 µs. _LPI minimum residency / worst wake pairs are 2/1, 36/18 and 300/300 µs. The descriptions are different ACPI interfaces. Do not map the third state directly to package C6. The revision-3 _CPC descriptor ends with 599 and 2000 MHz. The three legacy _PSS frequencies are 2000, 1800 and 1600 MHz. These do not establish an operating-system boost ceiling. See [ACPI 6.5 section 8.4](https://uefi.org/sites/default/files/resources/ACPI_Spec_6_5_Aug29.pdf#page=566).
- **Standby.** FADT low power S0 is set. SSDN names S0i3 with 1,000,000 µs minimum and 50,000 µs wake delay. Standby and screen-on idle require separate accounting.
- **ASUS.** DSDT ATKD.WMNB at line 9438 branches on DSTS and DEVS. The 0x001200A0 and 0x001200A3 cases update different EC pairs and call ALIB. The 0x00090020 branch updates GPU policy and notifies PEGP. [ASUS WMI definitions](https://github.com/torvalds/linux/blob/master/include/linux/platform_data/x86/asus-wmi.h) support the names. These paths do not identify an idle voltage floor.
- **AMD PMF.** SSD7 AMDI0103 binds to amdpmf 26.10.11.0. PMF0 uses memory-backed capabilities. Function 8 forwards a slider byte to SSD9 APX8, whose visible body writes a diagnostic value. Functions 9/11/12 copy different length-prefixed buffers. The capsule PMF device setting is enabled while several individual functions are disabled. Their presence in AML alone does not establish support. See [AMD PMF](https://github.com/torvalds/linux/blob/master/drivers/platform/x86/amd/pmf/pmf.h).
- **Graphics.** SSD4 GPP9 has PG00 in _PR0, _PR2 and _PR3. The off path checks status, route and EC flags before selecting a GPU-specific sequence or platform power-off. The current present-device snapshot contains Radeon 890M and no NVIDIA display endpoint. NVIDIA virtual audio is D3. No proof of rail removal follows.
- **WLAN.** SSDM line 184 initializes WLD3 to 0x55. SSDP lines 248–266 gate P_OF on WLD3 equal to one. Lines 316–330 return zero on the other branch. The WLAN D3Cold capsule option is disabled. DSDT line 14686 and SSDP line 338 describe different _S0W values for the same endpoint. Windows namespace resolution and actual link state remain unknown.
- **Storage.** SSDQ lines 414–446 associate GPP3.NVME with P0NV and StorageD3Enable = One. The capsule NVME D3Cold option is disabled. SSDS initializes NVD3 to 0x55 and skips a conditional MPEP branch at that value. D3, D3cold and NVMe APST are distinct mechanisms.
- **USB and audio.** SSDK and SSDL contain per-device power resources. Both USB4 routers reported D3. Realtek and AMD ACP reported D0. AMD display audio reported D3. The audio and USB observations are snapshots, not continuous residency. SSDL reported a _GPE conflict.
- **Display.** [AMD display clock code](https://github.com/torvalds/linux/blob/master/drivers/gpu/drm/amd/display/dc/clk_mgr/dcn35/dcn35_clk_mgr.c#L478-L484) maintains different DCFCLK and deep-sleep minima. It is a public Linux analogue. No Windows display request or physical panel self-refresh state was read.

## 5. Embedded firmware and certainty

The PSP inventory identified duplicate SMU and CCX images labeled B.5D.B.0 and B.65.C.0. Decompression from each capsule region produced identical duplicates within a version. The two SMU images are 393,216 bytes each and the two CCX images 196,608 bytes each. Prior local notes name B.5D.B.0 as active. That claim remains unconfirmed here.

Ghidra 12.2, Xtensa little-endian, direct-call traversal from candidate entries identified 165 and 163 SMU addresses and 42 in each CCX image, including their seeds. A second survey used aligned entry-pattern candidates plus calls and found 2,051 / 2,011 SMU and 597 / 594 CCX candidates. These counts overlap the first pass. Function starts, return counts and branch reachability are provisional. A third pass examined load displacements and nearby base adjustments. None of the 22 shortlisted coincidences established a common SMU BIOS table pointer. For example, an apparent B.5D.B.0 offset match at 0x2A484 is consistent with a counter in earlier local pseudocode. It was rejected as consumer proof.

The missing link is the final SMU interpretation of the seven bytes and the achieved depth under active display scanout. A linear sweep does not recover the semantics of every driver. Runtime generated HII, dynamically installed ACPI tables, EC-internal policies, PSP internals, proprietary SMU state transitions and board rails were not fully recovered. The PSP inventory describes AGESA as unknown.

## 6. Measurement and trial disposition

The owner-reported package readings remain the comparison baseline. The [public SMU metrics consumer](https://github.com/torvalds/linux/blob/master/drivers/gpu/drm/amd/pm/swsmu/smu14/smu_v14_0_0_ppt.c#L625-L648) separates APU, graphics, socket and core power. An earlier G16 note lists an FCLK reading around 1956 MHz, VDDCR_SOC 0.935–0.936 V and SoC power 1.14–1.35 W on DC. A sampled clock target does not establish continuous activity. Those samples cannot be subtracted from the separate 4.67 W observation.

|Measurement during this investigation|Result|
|---|---|
|Windows battery samples|340 over 677.985 seconds on DC, 2 s target, largest interval 2.031 s|
|Time-weighted battery rate|10.559 W, median 11.204 W, P10/P90 7.382/12.899 W, minimum 6.885 W|
|Capacity loss cross-check|49,877 to 47,854 mWh, equivalent to 10.742 W|
|Activity|5.30% average CPU busy, multiple input events and firmware analysis running|
|Separate interrupt trace|30 windows across 24 logical CPUs, mean 5,305 and median 4,851 interrupts/s|

These readings describe the entire laptop during work. They are unsuitable for assigning package savings. Interrupt counts lack driver attribution. They cannot establish a Logitech or audio cause.

No controlled A/A or A/B/B/A package trials were completed. The HWiNFO shared feed was missing, WPR denied profiling (0xc5585011), and the desktop was in use. Changing active hardware modes or the power plan during this trace would produce no interpretable package result. The original seven comparisons remain visible below. No settings were changed.

|Trial|Available evidence|Missing discriminator|
|---|---|---|
|1 Monitoring|Windows rate and capacity series|Matched HWiNFO sensor sets, A/A noise|
|2 Display|60 Hz desktop confirmed|Static versus periodic composition or verified awake display-off|
|3 GPU|Present device and PG00 analysis|Matched route and physical rail state|
|4 Peripherals|Receiver D0, prior warning, WLAN condition|Isolated removal and radio comparison|
|5 Background activity|CPU busy and interrupt windows|Per-driver and scheduling trace|
|6 Processor minimum|Historical 15%, current 25% on battery|Duplicate-plan comparison against 5%, same EPP and cap|
|7 OEM profiles|WMI, PMF and EC dispatch traced|Mode transitions and measured overrides|

### Next three discriminating tests

1. **Receiver.** At matched temperature and 60 Hz, compare receiver present versus absent while using no external input. Reject a receiver explanation if the change is within A/A noise, or if the result fails to reverse.
2. **Display.** Compare a static desktop and a small periodic redraw at the same refresh and brightness. Match CPU activity as closely as possible. A change in the residual with memory state or PSR transitions supports a display/fabric path. Battery-only changes are insufficient.
3. **WLAN.** Compare associated idle with Wi-Fi off, holding Bluetooth and USB fixed. Verify actual adapter and port transitions. If the device remains D0 the experiment tests traffic and radio behavior only.

Use 10 minutes of settling, then 5-minute measured windows in A/B/B/A order, repeated on another boot. Keep a logger-only control. Compute savings from the two paired differences and report control spread. Reject sleep transitions. Avoid adding overlapping savings. A PX13 log is unnecessary for these within-G16 tests.

## 7. Evidence guide

The companion archive contains the full audit, 205 checklist entries across 21 domains, 96 paired policy rows, firmware and source manifests, setup and ACPI indexes, static evidence locations and measurement traces. Coverage includes 62 local observations, 8 inferences, 5 public-reference leads and 130 entries without specific evidence. A row can cover only part of a compound item. No row constitutes a verified watt saving. The 205 SMU table elements are a separate count consisting of 175 scalar references and two 5×3 guardband arrays. No firmware, EC, driver, hardware or power-plan writes were performed.
