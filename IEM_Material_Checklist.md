# IEM Material Checklist — Echelis Audio

Lists the material options for every part of the IEM, with pros, cons, and a comparison. Go through it as a team and tick the options you like. The design target is **1 DD + 1 BA + 1 Piezo**, with a prototype under **$300**, scaling up to industrial production later.

## How to use this file

1. For each part, read the **stack-up table** to compare options at a glance.
2. Read the pros and cons under it, then tick `[x]` next to every option you want to consider.
3. Fill in the **Decision sheet** at the bottom with one **V1 (prototype)** pick and one **industrial** pick per part.

**Rating key (1–5, higher is always better).** These ratings are relative engineering judgments, not measured specs.

- **Cost**: 5 = cheapest *at prototype quantities*
- **Function**: acoustic or functional performance for that part
- **Durability**: wear, breakage, and long-term stability
- **V1 ease**: how easy it is for us to make or use by hand right now
- **Scale**: how well it carries into industrial production

---

## 1. Shell (main body)

| Material | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Standard UV resin (SLA/DLP) | 5 | 4 | 3 | 5 | 2 |
| Tough / ABS-like resin | 4 | 4 | 4 | 4 | 2 |
| Biocompatible / medical resin | 3 | 4 | 3 | 4 | 4 |
| FDM PLA / PETG | 5 | 1 | 2 | 4 | 1 |
| SLS / MJF nylon (PA12) | 4 | 2 | 4 | 3 | 3 |
| Cast acrylic | 3 | 4 | 3 | 2 | 3 |
| Aluminum (CNC) | 2 | 4 | 5 | 2 | 5 |
| Stainless steel 316L | 1 | 4 | 5 | 1 | 4 |
| Titanium | 1 | 4 | 5 | 1 | 3 |
| Zinc alloy (die-cast) | 1 | 4 | 4 | 1 | 5 |
| Injection-molded PC / ABS | 1 | 3 | 4 | 1 | 5 |
| Zirconia ceramic | 1 | 5 | 3 | 1 | 2 |

- [x] **Standard UV resin**
  - Pros: cheapest way to get fine detail and an airtight shell; fast to iterate; hobby printers work.
  - Cons: **not rated for skin contact**, and uncured resin is a skin sensitizer; brittle; can yellow under UV light.
  - Stack-up: best for fit tests and tuning mockups. Don't use it for shells people wear for long periods.
- [ ] **Tough / ABS-like resin**
  - Pros: less brittle than standard resin, survives drops, still prints fine detail.
  - Cons: slightly softer surface, harder to polish, still not skin-rated.
  - Stack-up: a better prototype resin than standard if shells keep cracking.
- [x] **Biocompatible / medical resin** (e.g. Formlabs BioMed or Dental lines, Dreve, Detax, Keystone)
  - Pros: made for in-ear and skin contact, which is what custom IEM and hearing-aid makers use; same print workflow.
  - Cons: roughly 5–10× the cost of standard resin per litre; some lock you to a printer brand; strict wash and cure steps.
  - Stack-up: the **default for anything worn regularly** and for small-batch production.
- [ ] **FDM PLA / PETG**
  - Pros: almost free, any FDM printer works, good for checking rough size and fit.
  - Cons: gaps between layers leak air, which **ruins the seal and bass**; low detail; rough surface.
  - Stack-up: use only for ergonomic mockups, never for acoustic testing.
- [ ] **SLS / MJF nylon (PA12)**, ordered from a print service
  - Pros: tough, accurate, no support marks, cheap from services like JLC3DP.
  - Cons: **porous**, so it needs sealing to be airtight; grainy surface; lead time.
  - Stack-up: a workable option if you have no resin printer, but the sealing step is mandatory.
- [ ] **Cast acrylic**
  - Pros: the traditional custom-IEM material; clear and polishes well.
  - Cons: labor-intensive molding; hard to reproduce exactly.
  - Stack-up: mostly replaced by 3D printing. Skip it.
- [ ] **Aluminum (CNC, 6061/7075)**
  - Pros: premium feel, rigid with low shell resonance, anodizing gives color, very durable.
  - Cons: costly per piece at low volume; internal chambers are hard to machine; cold to the touch; conductive, so it needs insulation near the wiring.
  - Stack-up: the top choice for a **premium universal** product later. Prototype cost is high.
- [ ] **Stainless steel 316L**
  - Pros: very rigid and inert, corrosion resistant, luxurious weight.
  - Cons: heavy (comfort and fit suffer); expensive to machine.
  - Stack-up: flagship niche. Usually a poor fit for comfort.
- [ ] **Titanium** (CNC or SLM printed)
  - Pros: light, strong, biocompatible, high-end marketing value.
  - Cons: very expensive and hard to machine.
  - Stack-up: long-term flagship option only.
- [ ] **Zinc alloy (die-cast)**
  - Pros: very cheap per unit at volume; metal feel.
  - Cons: tooling costs thousands; heavy; needs plating.
  - Stack-up: budget metal option for mass production.
- [ ] **Injection-molded PC / ABS**
  - Pros: lowest cost per unit at scale; consistent.
  - Cons: high mold cost; changing the design means a new mold; feels cheaper.
  - Stack-up: the volume production route once the design is frozen.
- [ ] **Zirconia ceramic**
  - Pros: hard, scratch-proof, acoustically dead (no resonance), premium.
  - Cons: brittle (can chip if dropped); expensive; long lead times.
  - Stack-up: luxury niche only.

**Bottom line**: for V1, use tough resin for mockups and biocompatible resin for anything worn. For industrial, choose between biocompatible resin (small batch), aluminum (premium), and injection molding (volume).

---

## 2. Faceplate

| Material | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Same resin as shell | 5 | 4 | 3 | 5 | 4 |
| Tinted / pigmented resin | 5 | 4 | 3 | 5 | 4 |
| Resin with inclusions (glitter, mica, abalone, foil) | 4 | 4 | 3 | 3 | 3 |
| Stabilized wood | 3 | 3 | 2 | 2 | 2 |
| Carbon fiber sheet | 3 | 4 | 4 | 3 | 4 |
| Aluminum (CNC) | 2 | 4 | 5 | 2 | 5 |
| Stainless / titanium | 1 | 4 | 5 | 1 | 3 |
| Printed decal / film under clear coat | 5 | 4 | 3 | 4 | 4 |

- [x] **Same resin as shell**: Pros: one print, one bond, no seams to worry about. Cons: plain look. Stack-up: the V1 default.
- [x] **Tinted / pigmented resin**: Pros: brand colors for nearly no extra cost. Cons: tints can change cure behavior. Stack-up: easy V1 upgrade.
- [ ] **Resin with inclusions**: Pros: striking boutique look and a signature style. Cons: handmade, so every pair differs; air bubbles. Stack-up: a branding choice for later.
- [ ] **Stabilized wood**: Pros: warm, unique. Cons: reacts to moisture and sweat unless stabilized; cracks. Stack-up: niche.
- [ ] **Carbon fiber sheet**: Pros: light, rigid, techy look, consistent. Cons: sanding dust is hazardous; edges need sealing. Stack-up: good mid-tier option.
- [ ] **Aluminum**: Pros: durable, anodized color, laser-engraved logo. Cons: CNC cost; bonding metal to resin needs care. Stack-up: premium industrial option.
- [ ] **Stainless / titanium**: Pros: luxury. Cons: weight and cost. Stack-up: flagship only.
- [ ] **Printed decal under clear coat**: Pros: any artwork, cheap. Cons: decal edges can show; wear if the clear coat is thin. Stack-up: a cheap way to brand prototypes.

---

## 3. Nozzle

| Option | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Printed as part of the shell | 5 | 3 | 2 | 5 | 3 |
| Aluminum insert | 3 | 4 | 4 | 3 | 5 |
| Stainless steel insert | 2 | 4 | 5 | 2 | 5 |
| Brass insert | 3 | 4 | 4 | 3 | 4 |
| Threaded swappable nozzle | 2 | 5 | 3 | 2 | 3 |

- [x] **Printed as part of the shell**: Pros: free, no assembly, easy to change the angle or length. Cons: the tip lip wears and snaps; eartips slip off. Stack-up: V1 default.
- [ ] **Aluminum insert**: Pros: light, crisp lip so eartips stay on, durable. Cons: must be bonded into the shell; sourcing or machining required. Stack-up: the common industrial choice.
- [ ] **Stainless insert**: Pros: toughest, doesn't corrode. Cons: heavier and more expensive. Stack-up: premium option.
- [ ] **Brass insert**: Pros: easy to machine, adds mass. Cons: tarnishes, so it needs plating; copper alloy touching skin. Stack-up: fine if plated.
- [ ] **Threaded swappable nozzle**: Pros: lets users swap tuning (different filters or bores); a marketing feature. Cons: air leaks at the thread; more parts; can loosen. Stack-up: a future feature, not V1.

---

## 4. Nozzle filter / mesh

| Material | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Stainless woven mesh | 4 | 4 | 5 | 4 | 5 |
| Polyester / nylon acoustic mesh (Saati, Sefar type) | 4 | 5 | 3 | 4 | 5 |
| Paper / non-woven felt | 5 | 3 | 1 | 5 | 2 |
| Foam plug | 5 | 2 | 1 | 5 | 2 |
| Perforated metal grille only | 4 | 3 | 5 | 3 | 5 |
| Replaceable wax guard (hearing-aid style) | 3 | 3 | 4 | 3 | 4 |

- [x] **Stainless woven mesh**: Pros: washable, durable, mostly acoustically transparent. Cons: little tuning effect; edges are sharp to cut. Stack-up: good default for protection.
- [x] **Polyester / nylon acoustic mesh**: Pros: comes in **specified acoustic resistances**, so the filter is a tuning tool. Cons: absorbs moisture and earwax over time. Stack-up: best when you want the filter to shape the sound.
- [ ] **Paper / felt**: Pros: cheap, damps treble peaks. Cons: soaks up moisture, inconsistent. Stack-up: prototype tuning experiments only.
- [ ] **Foam plug**: Pros: heavy treble damping, easy to try. Cons: clogs with wax, degrades. Stack-up: experimental only.
- [ ] **Perforated grille only**: Pros: very durable. Cons: little protection against fine debris. Stack-up: usually combined with a mesh behind it.
- [ ] **Replaceable wax guard**: Pros: users can replace it, which keeps the nozzle clean. Cons: extra part, sizing constraints. Stack-up: good for a stage or musician product line.

---

## 5. Sound tubes

| Material | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Silicone tube | 5 | 4 | 4 | 5 | 3 |
| PVC (hearing-aid tubing) | 5 | 4 | 2 | 4 | 3 |
| PTFE | 4 | 4 | 5 | 2 | 3 |
| PU / Tygon | 4 | 4 | 4 | 4 | 3 |
| Channels printed into the shell | 5 | 4 | 4 | 3 | 5 |
| Metal tube (stainless / aluminum) | 3 | 4 | 5 | 2 | 4 |

- [x] **Silicone**: Pros: flexible, easy to cut and fit, seals onto BA spouts. Cons: can kink or collapse on tight bends; adhesives don't stick well. Stack-up: the V1 default.
- [ ] **PVC**: Pros: standard hearing-aid sizes, cheap, slightly stiffer so it holds its shape. Cons: **hardens and yellows over time**. Stack-up: fine for prototypes, not for long life.
- [ ] **PTFE**: Pros: smooth bore, chemically inert, very stable. Cons: stiff and very hard to glue. Stack-up: rarely worth it.
- [ ] **PU / Tygon**: Pros: kink-resistant, durable, clear. Cons: a little stiffer than silicone. Stack-up: a solid alternative to silicone.
- [x] **Channels printed into the shell**: Pros: identical every build (great for channel matching), no assembly. Cons: changing tube length means reprinting; small bores can clog with resin. Stack-up: **the best option for repeatability**. Move to this once the tuning is stable.
- [ ] **Metal tube**: Pros: precise and rigid; often used in nozzle bores. Cons: has to be cut and bonded. Stack-up: used for nozzle bores, not for long runs.

---

## 6. Acoustic dampers

| Option | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Branded dampers (Knowles BF-style) | 3 | 5 | 5 | 4 | 5 |
| Generic clone dampers | 5 | 3 | 4 | 4 | 3 |
| Foam plugs | 5 | 2 | 1 | 5 | 1 |
| Cotton / wool / fabric | 5 | 2 | 1 | 5 | 1 |
| Paper / felt discs | 5 | 3 | 2 | 4 | 2 |
| Sintered metal or plastic | 2 | 4 | 5 | 3 | 4 |

- [ ] **Branded dampers**: Pros: specified acoustic ohms, color coded, consistent between units. Cons: more expensive per piece. Stack-up: **industrial standard**, and worth buying a kit even for V1.
- [x] **Generic clones**: Pros: very cheap kits. Cons: actual values can differ from the label. Stack-up: fine for V1 if you measure them first.
- [ ] **Foam plugs**: Pros: free, quick to try. Cons: inconsistent, degrade. Stack-up: early experiments only.
- [ ] **Cotton / wool / fabric**: Pros: classic DIY treble damping. Cons: can't be repeated exactly. Stack-up: experiments only.
- [ ] **Paper / felt discs**: Pros: cheap, cut to size. Cons: sensitive to moisture. Stack-up: experiments, possibly a cheap production option once specified.
- [ ] **Sintered**: Pros: very consistent, robust. Cons: limited range of values, cost. Stack-up: a niche industrial option.

---

## 7. Driver mounting and internal chambers

| Option | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Mounts printed into the shell | 5 | 4 | 4 | 4 | 4 |
| Separate printed acoustic module | 4 | 5 | 4 | 3 | 5 |
| Temporary putty (Blu Tack style) | 5 | 3 | 1 | 5 | 1 |
| UV resin potting | 5 | 4 | 5 | 4 | 3 |
| Foam / silicone gaskets | 4 | 4 | 3 | 3 | 4 |
| Metal front cavity / DD cup | 2 | 5 | 5 | 2 | 4 |

**Rear chamber fill** (behind the DD): open air, acoustic foam, or polyfill/wool.

- [x] **Printed-in mounts**: Pros: positions are repeatable, no extra parts. Cons: hard to adjust after printing. Stack-up: V1 default once positions are known.
- [x] **Separate acoustic module**: Pros: one internal "engine" you can swap between shell designs; tuning becomes repeatable. Cons: extra design work. Stack-up: **the best route toward industrial**.
- [ ] **Temporary putty**: Pros: lets you move drivers while measuring. Cons: not permanent, can leak. Stack-up: tuning jigs only.
- [ ] **UV resin potting**: Pros: permanent, airtight, rigid. Cons: no repairs; a resin spill onto a driver ruins it. Stack-up: final assembly.
- [ ] **Gaskets**: Pros: decouple drivers from the shell (fewer resonances), and the build stays serviceable. Cons: hard to source small sizes. Stack-up: a nice refinement.
- [ ] **Metal DD cup**: Pros: precise front volume, rigid. Cons: cost and machining. Stack-up: premium industrial.
- [ ] **Rear fill**: open air is simplest. Foam or wool damps rear-chamber resonance and changes the bass. Test all three.

---

## 8. Vent (dynamic-driver pressure relief)

| Option | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Open pinhole | 5 | 3 | 3 | 5 | 4 |
| Mesh-covered hole | 5 | 4 | 4 | 4 | 5 |
| Damper in vent | 4 | 5 | 4 | 3 | 4 |
| ePTFE membrane vent (Gore-style) | 3 | 4 | 5 | 3 | 5 |
| Sintered vent | 3 | 4 | 5 | 3 | 4 |
| No vent (sealed) | 5 | 1 | 5 | 5 | 2 |

- [ ] **Open pinhole**: Pros: simple, kills driver flex. Cons: lets dust in, leaks some bass and isolation. Stack-up: quick V1.
- [x] **Mesh-covered hole**: Pros: protected, mesh choice tunes the bass. Cons: needs a tiny piece of mesh. Stack-up: **V1 recommendation**.
- [ ] **Damper in vent**: Pros: precise, repeatable bass tuning. Cons: takes space. Stack-up: good once tuning is locked.
- [ ] **ePTFE membrane**: Pros: water-resistant while breathing; very durable. Cons: limited airflow choices; sourcing small quantities. Stack-up: a strong industrial option (sweat resistance).
- [ ] **Sintered vent**: Pros: consistent, robust. Cons: cost, limited sizes. Stack-up: industrial alternative.
- [ ] **No vent**: Pros: maximum isolation. Cons: **driver flex and pressure discomfort** with a DD. Stack-up: avoid for our DD.

---

## 9. Dynamic driver diaphragm (chosen when buying the DD)

The stack-up idea: the ideal diaphragm is **stiff, light, and well damped**. Stiff and light pushes "breakup" (where the diaphragm stops moving as one piece) higher in frequency. Damping smooths the peaks.

| Material | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| PET | 5 | 3 | 4 | 5 | 5 |
| PEN | 5 | 3 | 4 | 5 | 5 |
| PEEK | 4 | 3 | 5 | 4 | 4 |
| Composite (stiff dome + soft PU surround) | 4 | 4 | 4 | 4 | 5 |
| LCP | 4 | 4 | 4 | 4 | 4 |
| Titanium-coated | 4 | 3 | 4 | 4 | 4 |
| Beryllium-coated | 3 | 4 | 4 | 4 | 4 |
| Pure beryllium | 1 | 5 | 3 | 2 | 2 |
| DLC (diamond-like carbon) | 3 | 4 | 4 | 4 | 4 |
| Graphene / CNT-coated | 4 | 3 | 4 | 4 | 4 |
| Bio-cellulose / paper | 4 | 4 | 2 | 4 | 3 |
| Magnesium alloy | 2 | 4 | 3 | 3 | 3 |
| Aluminum | 3 | 3 | 3 | 3 | 3 |

- [x] **PET**: Pros: cheapest, well damped, smooth. Cons: low stiffness, so it breaks up earlier and treble is softer. Stack-up: budget baseline.
- [x] **PEN**: Pros: stiffer and more heat-stable than PET at a similar price. Cons: still a basic polymer. Stack-up: a slight upgrade over PET.
- [ ] **PEEK**: Pros: tough, stable, good damping. Cons: modest stiffness. Stack-up: a durable polymer choice.
- [x] **Composite dome + PU surround**: Pros: stiff center with a compliant edge, so good bass excursion and cleaner mids. Cons: quality varies by maker. Stack-up: **a strong V1 choice for a bass DD**.
- [ ] **LCP**: Pros: stiff for a polymer, well damped, clean mids. Cons: slightly more expensive. Stack-up: **a strong V1 choice**.
- [ ] **Titanium-coated**: Pros: brighter, more "detail". Cons: coating resonances can sound metallic. Stack-up: less important for us because the BA and piezo cover the top end.
- [ ] **Beryllium-coated**: Pros: marketing appeal, some extra stiffness. Cons: the coating is often thin, so real benefit varies. Stack-up: a mid-tier marketing option.
- [ ] **Pure beryllium**: Pros: among the best stiffness-to-weight of any practical material. Cons: very expensive; **beryllium dust is toxic** during manufacturing (finished units are safe to handle). Stack-up: flagship only.
- [ ] **DLC**: Pros: very stiff, thin coating. Cons: can sound bright and edgy. Stack-up: mid-to-high tier.
- [ ] **Graphene / CNT coating**: Pros: marketing appeal, some stiffness gain. Cons: performance claims vary widely. Stack-up: treat it as marketing until measured.
- [ ] **Bio-cellulose / paper**: Pros: natural damping, "organic" timbre. Cons: sensitive to moisture. Stack-up: niche.
- [ ] **Magnesium alloy**: Pros: stiff and light with good internal damping for a metal. Cons: costly, hard to form. Stack-up: premium niche.
- [ ] **Aluminum**: Pros: stiff. Cons: sharp breakup peaks. Stack-up: rare in IEMs. Skip it.

**Bottom line**: since the DD in our design only covers bass and lower mids, **LCP or a composite dome** gives most of the benefit. Exotic diaphragms matter less with a BA and piezo on top.

---

## 10. Dynamic driver magnet and voice coil (chosen when buying the DD)

| Magnet | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| NdFeB N35–N45 | 5 | 3 | 4 | 5 | 5 |
| NdFeB N48–N52 | 4 | 5 | 4 | 5 | 5 |
| NdFeB H-grade (e.g. N48H) | 4 | 4 | 5 | 4 | 5 |
| Samarium-cobalt (SmCo) | 2 | 4 | 5 | 3 | 3 |
| Dual-magnet circuit | 3 | 5 | 4 | 4 | 4 |
| Ferrite / AlNiCo | — | 1 | — | — | — |

- [ ] **N35–N45**: Pros: cheap. Cons: less magnetic force, so lower sensitivity and less control. Stack-up: budget.
- [x] **N48–N52**: Pros: strongest standard grade, the IEM default. Cons: loses strength above about 80 °C (not an issue when worn, but watch soldering heat). Stack-up: **the default**.
- [ ] **H-grade**: Pros: tolerates more heat. Cons: slightly weaker than N52. Stack-up: safer for production with heat steps.
- [ ] **SmCo**: Pros: excellent temperature stability, corrosion resistant. Cons: cost, brittle. Stack-up: rarely needed.
- [ ] **Dual-magnet circuit**: Pros: stronger, more controlled motion. Cons: bigger and pricier driver. Stack-up: a good upgrade if it fits the shell.

- **Ferrite / AlNiCo**: too weak for the size. Not viable.

| Voice coil wire | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Copper | 5 | 3 | 5 | 5 | 5 |
| CCAW (copper-clad aluminum) | 4 | 4 | 4 | 4 | 5 |
| Aluminum | 4 | 4 | 3 | 3 | 4 |

- [x] **Copper**: Pros: robust, easy to solder. Cons: heavier, so less treble extension. Stack-up: fine for a bass DD.
- [ ] **CCAW**: Pros: lighter moving mass, so better transient response and sensitivity. Cons: leads are harder to solder (aluminum core). Stack-up: common in higher-end DDs.
- [ ] **Aluminum**: Pros: lightest. Cons: fragile, hard to terminate. Stack-up: rare.

---

## 11. Balanced armature (chosen by supplier)

| Source | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Knowles | 2 | 5 | 5 | 3 | 5 |
| Sonion | 2 | 5 | 5 | 3 | 5 |
| Bellsing | 4 | 4 | 4 | 4 | 5 |
| Unbranded clones | 5 | 2 | 3 | 4 | 2 |

- [ ] **Knowles**: Pros: industry reference, detailed datasheets, consistent. Cons: price, minimum order quantities, small-quantity buying through distributors only. Stack-up: the industrial target.
- [ ] **Sonion**: Pros: equal quality, strong tweeter and mid range lineup. Cons: same sourcing hurdles. Stack-up: the industrial alternative to Knowles.
- [x] **Bellsing**: Pros: much cheaper, decent quality, easy to get samples. Cons: thinner documentation. Stack-up: **the V1 sweet spot**.
- [ ] **Unbranded clones**: Pros: cheapest. Cons: unknown specs, large variation from unit to unit. Stack-up: only for practice soldering.

- **Option to also decide**: BA with a **built-in damper** in the spout (simpler) vs. a plain spout (more tuning freedom).

---

## 12. Piezo tweeter element

| Option | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| PZT ceramic bimorph with film diaphragm (IEM tweeter unit) | 5 | 4 | 3 | 4 | 5 |
| Multilayer PZT | 4 | 4 | 3 | 4 | 4 |
| PVDF film | 4 | 3 | 4 | 3 | 3 |
| Lead-free ceramic (KNN / BNT) | 2 | 2 | 3 | 2 | 3 |
| Generic buzzer disc (brass backed) | 5 | 1 | 4 | 3 | 1 |

- [x] **PZT bimorph IEM tweeter unit**: Pros: cheap, made for IEMs, decent high-frequency output. Cons: harsh peaks; ceramic is brittle; contains lead. Stack-up: **the V1 default**.
- [ ] **Multilayer PZT**: Pros: more output at lower voltage. Cons: more expensive, more capacitance (puts more load on the amp). Stack-up: an upgrade if a single layer is too quiet.
- [ ] **PVDF film**: Pros: flexible, durable, smooth response. Cons: low output. Stack-up: experimental.
- [ ] **Lead-free ceramics**: Pros: environmental compliance. Cons: weaker performance, immature supply. Stack-up: watch for the future. PZT is currently covered by a RoHS exemption for lead in piezo ceramics; **re-check before production**.
- [ ] **Generic buzzer disc**: Pros: pennies. Cons: built to beep, not to reproduce music; peaky and resonant. Stack-up: avoid.

- **Mounting choice**: a **soft gasket** (fewer resonances, protects the ceramic) vs. **rigid glue** (simpler, but shell stress can crack it).

---

## 13. Crossover components

### 13.1 Resistors

| Type | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| SMD thick-film (0402/0603) | 5 | 4 | 5 | 3 | 5 |
| SMD thin-film | 4 | 5 | 5 | 3 | 5 |
| Through-hole metal film | 5 | 5 | 5 | 5 | 1 |
| Carbon film | 5 | 3 | 4 | 5 | 1 |
| Trim potentiometer | 4 | 3 | 2 | 5 | 1 |

- [ ] **SMD thick-film**: Pros: tiny, cheap, fine for the low power in an IEM. Cons: hard to hand-solder at 0402. Stack-up: production default; use 0603 or 0805 for hand builds.
- [x] **SMD thin-film**: Pros: tight tolerance, which helps match left and right channels. Cons: slightly more expensive. Stack-up: the quality pick for production.
- [ ] **Through-hole metal film**: Pros: easy to swap while tuning. Cons: too big for the shell. Stack-up: use on the **bench tuning board**, then move to SMD.
- [ ] **Carbon film**: Pros: cheap. Cons: looser tolerance, more drift. Stack-up: skip.
- [ ] **Trim pot**: Pros: dial in the piezo or BA level live. Cons: bulky, drifts. Stack-up: bench tuning only.

### 13.2 Capacitors

| Type | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| MLCC C0G / NP0 | 4 | 5 | 5 | 3 | 5 |
| MLCC X5R / X7R | 5 | 3 | 4 | 3 | 5 |
| Film (PP / PPS / PET, SMD or leaded) | 3 | 5 | 5 | 3 | 3 |
| Tantalum | — | 1 | — | — | — |
| Electrolytic (incl. bipolar) | — | 2 | 2 | — | — |

- [x] **C0G / NP0**: Pros: very stable and linear; value doesn't drift. Cons: only small values in small packages. Stack-up: **ideal for the piezo high-pass**, which needs small values.
- [ ] **X5R / X7R**: Pros: large values (microfarads) in tiny packages, common in BA crossovers. Cons: value shifts with voltage and temperature and adds slight distortion. At IEM signal levels this is small but measurable. Stack-up: often necessary for the BA high-pass; use a larger package or higher voltage rating to reduce the effect.
- [ ] **Film**: Pros: most linear. Cons: physically large. Stack-up: bench tuning, or production if space allows.

- **Tantalum / electrolytic**: polarized or lossy. Avoid in crossovers.

### 13.3 Board / assembly

| Option | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Point-to-point (no board) | 5 | 4 | 2 | 5 | 1 |
| Rigid FR4 PCB | 5 | 5 | 5 | 4 | 5 |
| Flex polyimide PCB | 3 | 5 | 4 | 3 | 5 |
| Rigid-flex | 1 | 5 | 5 | 1 | 4 |

- [ ] **Point-to-point**: Pros: fastest way to start. Cons: fragile, can short, inconsistent between builds. Stack-up: first prototype only.
- [x] **Rigid FR4**: Pros: a few dollars per batch (e.g. JLCPCB), repeatable. Cons: flat board in a curved shell. Stack-up: **V1 recommendation** once values are known.
- [ ] **Flex polyimide**: Pros: wraps to fit the shell. Cons: costs more, harder to solder. Stack-up: the industrial target.
- [ ] **Rigid-flex**: Pros: best of both. Cons: expensive. Stack-up: later.

---

## 14. Internal wiring and solder

| Option | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Solderable enameled copper (polyurethane enamel) | 5 | 4 | 3 | 4 | 5 |
| Enameled silver-plated copper | 4 | 4 | 3 | 4 | 4 |
| PTFE-insulated stranded copper / SPC | 3 | 4 | 5 | 3 | 4 |
| Litz wire | 3 | 4 | 4 | 3 | 4 |
| Pure silver | 1 | 4 | 3 | 3 | 2 |
| Thin silicone-jacket stranded wire | 4 | 4 | 4 | 4 | 3 |

- [x] **Solderable enameled copper**: Pros: thinnest, cheapest, and the enamel burns off with the iron. Cons: snaps if bent repeatedly. Stack-up: **the V1 default** (make sure it's the solderable type).
- [ ] **Enameled SPC**: Pros: same idea, solders slightly more easily. Cons: no audible benefit. Stack-up: optional.
- [ ] **PTFE stranded**: Pros: tough, heat-proof insulation. Cons: stiffer, thicker. Stack-up: good for the socket-to-board run.
- [ ] **Litz**: Pros: flexible, survives bending. Cons: each strand must be stripped or tinned. Stack-up: a good flexible option.
- [ ] **Pure silver**: Pros: marketing appeal. Cons: cost, no measurable gain over this short length. Stack-up: skip.
- [ ] **Silicone stranded**: Pros: very flexible. Cons: thicker jacket. Stack-up: fine if space allows.

**Solder**

- [ ] **Leaded 63/37**: Pros: easiest to hand-solder, low melt temperature (protects drivers). Cons: lead; not RoHS compliant. Stack-up: fine for the V1 bench, **not for products sold in the EU**.
- [ ] **Lead-free SAC305**: Pros: RoHS compliant. Cons: higher temperature, harder to work. Stack-up: the production default.
- [ ] **Low-temperature bismuth-tin**: Pros: lowest heat, which protects magnets and piezos. Cons: brittle joints. Stack-up: niche use for heat-sensitive parts.

---

## 15. Connector (shell side)

| Option | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| 0.78 mm 2-pin, flush | 5 | 4 | 3 | 5 | 5 |
| 0.78 mm 2-pin, recessed | 5 | 4 | 4 | 4 | 5 |
| QDC-style extended 2-pin | 4 | 4 | 4 | 4 | 4 |
| MMCX | 4 | 4 | 2 | 3 | 5 |
| Pentaconn Ear | 2 | 4 | 4 | 2 | 3 |
| Fixed cable (not detachable) | 5 | 4 | 2 | 4 | 4 |

- [ ] **2-pin flush**: Pros: simplest, huge cable ecosystem. Cons: exposed pins bend. Stack-up: fine.
- [x] **2-pin recessed**: Pros: pins are protected and held more firmly. Cons: some third-party cables won't fit. Stack-up: **V1 recommendation**.
- [ ] **QDC-style extended**: Pros: very secure. Cons: a sub-standard of 2-pin, so fewer cables fit. Stack-up: optional.
- [ ] **MMCX**: Pros: the plug swivels, and it's common in Western products. Cons: **wears out and crackles over time**; quality varies a lot. Stack-up: second choice.
- [ ] **Pentaconn Ear**: Pros: premium, robust. Cons: expensive, few cables. Stack-up: a flagship idea.
- [ ] **Fixed cable**: Pros: cheapest, no connector failures. Cons: the cable is the most common part to fail, and fixed cables look cheap. Stack-up: avoid.

**Contact material**

- [x] Gold over nickel on brass: standard, resists corrosion.
- [ ] Gold on beryllium copper or phosphor bronze: springier contacts with better retention. A premium choice.
- [x] Nickel only: cheap, but tarnishes. Avoid.

---

## 16. Cable

### 16.1 Conductor

| Material | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| OFC copper | 5 | 4 | 4 | 5 | 5 |
| OCC copper | 3 | 4 | 4 | 4 | 4 |
| Silver-plated copper (SPC) | 4 | 4 | 4 | 5 | 5 |
| OCC silver / pure silver | 1 | 4 | 3 | 3 | 2 |
| Copper + silver hybrid | 3 | 4 | 4 | 4 | 4 |
| Gold / palladium plated | 1 | 4 | 4 | 3 | 2 |

Engineering reality: all of these have resistance low enough that sound differences are generally not measurable at normal lengths. Choose for **durability, feel, looks, and price**.

- [x] **OFC**: Pros: cheap, flexible, reliable. Cons: plain look; oxidizes (turns green) if the jacket is clear and cheap. Stack-up: **the V1 default**.
- [ ] **OCC**: Pros: premium marketing. Cons: costs more, with no measurable benefit. Stack-up: a mid-tier marketing choice.
- [ ] **SPC**: Pros: silver look, resists oxidation, cheap. Cons: the plating can wear at bend points. Stack-up: **a great V1 or mid-tier choice**.
- [ ] **Pure silver**: Pros: luxury appeal. Cons: cost, stiffer. Stack-up: flagship upsell.
- [ ] **Hybrid**: Pros: eye-catching two-tone braid. Cons: cost. Stack-up: a looks choice.
- [ ] **Gold / palladium**: Pros: luxury appeal. Cons: very expensive. Stack-up: skip.

### 16.2 Insulation / jacket

| Material | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| PVC | 5 | 3 | 3 | 5 | 5 |
| TPE | 4 | 4 | 4 | 5 | 5 |
| PU | 4 | 4 | 5 | 4 | 5 |
| PE | 4 | 3 | 3 | 4 | 4 |
| PTFE | 2 | 4 | 5 | 3 | 3 |
| Silicone | 3 | 4 | 3 | 4 | 4 |
| Fabric braid sleeve | 3 | 2 | 4 | 4 | 4 |

- [ ] **PVC**: Pros: cheapest. Cons: stiffens and yellows; tangles. Stack-up: budget.
- [x] **TPE**: Pros: soft, little cable memory (doesn't hold kinks), common on good stock cables. Cons: can feel tacky. Stack-up: **a strong default**.
- [ ] **PU**: Pros: very tough and abrasion-resistant. Cons: slightly stiffer. Stack-up: best for a stage or musician cable.
- [ ] **PE**: Pros: good insulation. Cons: stiff. Stack-up: rarely used as the outer jacket.
- [ ] **PTFE**: Pros: very durable, thin. Cons: stiff, more cable noise. Stack-up: niche.
- [ ] **Silicone**: Pros: very soft. Cons: attracts lint and tears. Stack-up: a comfort niche.
- [ ] **Fabric**: Pros: tangle-free, premium look. Cons: **loud cable noise when it rubs (microphonics)**. Stack-up: avoid near the ear.

### 16.3 Construction

- [ ] **2-core twisted**: light and cheap, but plain.
- [x] **4-core braid**: the common sweet spot for flexibility, looks, and low noise.
- [ ] **8-core braid**: premium look, but heavy and tangles.
- [ ] **Single sheathed jacket** (Sennheiser style): clean, low noise, durable, but looks less "audiophile".

### 16.4 Plug and fittings

| Plug housing | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Molded plastic / TPE | 5 | 4 | 4 | 5 | 5 |
| Aluminum | 4 | 4 | 4 | 4 | 5 |
| Stainless | 3 | 4 | 5 | 3 | 4 |
| Carbon fiber | 3 | 4 | 4 | 3 | 4 |
| Wood | 3 | 4 | 2 | 3 | 2 |

- [x] **Plug type**: 3.5 mm (V1), 4.4 mm balanced (later), or modular swappable plugs (premium, but the joint is a weak point).
- [ ] **Ear hook**: preformed heat-shrink (comfortable, common), memory wire (adjustable, but annoying and breaks), molded TPU (clean, consistent), or none (cable hangs down, so less secure and more cable noise).
- [ ] **Y-split and chin slider**: metal (premium) vs. plastic (light, cheap).

---

## 17. Eartips

| Material | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Soft silicone (Shore ~30–40) | 5 | 4 | 4 | 5 | 5 |
| Firm silicone (Shore ~50+) | 5 | 3 | 5 | 5 | 5 |
| Memory foam (PU) | 4 | 4 | 1 | 5 | 4 |
| Hybrid TPE / "foam-feel" silicone | 3 | 5 | 3 | 4 | 4 |
| Double / triple flange silicone | 4 | 4 | 4 | 4 | 4 |
| Custom molded silicone sleeve | 1 | 5 | 4 | 1 | 2 |

- [x] **Soft silicone**: Pros: comfortable, washable, consistent sound. Cons: seal depends on picking the right size. Stack-up: **the default, include S/M/L**.
- [x] **Firm silicone**: Pros: durable, holds its shape. Cons: less comfortable, seals less well. Stack-up: secondary option.
- [ ] **Memory foam**: Pros: best isolation and seal, comfortable. Cons: wears out in weeks to months; softens treble; holds earwax. Stack-up: include as an extra.
- [ ] **Hybrid TPE**: Pros: stays put and seals like foam, lasts longer. Cons: costs more, can be sticky. Stack-up: a premium accessory option.
- [ ] **Double / triple flange**: Pros: deep fit, strong isolation. Cons: uncomfortable for many people. Stack-up: stage use.
- [ ] **Custom molded sleeve**: Pros: perfect fit. Cons: needs an ear impression for each customer. Stack-up: a future custom line.

- **Also choose**: **wide bore** (more treble) vs. **narrow bore** (less treble). This is geometry rather than material, but it matters a lot with a piezo tweeter.

---

## 18. Adhesives and sealants

| Option | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| UV-cure resin (same as shell) | 5 | 5 | 4 | 5 | 4 |
| Cyanoacrylate (CA / super glue) | 5 | 3 | 3 | 5 | 3 |
| CA gel | 5 | 3 | 3 | 5 | 3 |
| Two-part epoxy | 4 | 4 | 5 | 3 | 4 |
| Neutral-cure RTV silicone | 4 | 4 | 4 | 4 | 3 |
| Acetoxy RTV silicone | — | 1 | — | — | — |
| B-7000 / E6000 flexible glue | 5 | 3 | 4 | 4 | 2 |
| Blu Tack-style putty | 5 | 2 | 1 | 5 | 1 |
| Double-sided foam tape | 5 | 3 | 3 | 5 | 4 |
| Hot glue | — | 1 | 1 | — | — |

- [x] **UV resin**: Pros: invisible seams, airtight, cures in seconds, matches the shell. Cons: only cures where the light reaches. Stack-up: **the main assembly adhesive**.
- [ ] **CA**: Pros: instant. Cons: brittle; **"blooming" leaves a white haze on clear shells**; fumes can fog driver meshes. Stack-up: small tacks only, away from drivers.
- [ ] **CA gel**: Pros: doesn't run. Cons: same downsides as CA. Stack-up: positioning parts.
- [ ] **Epoxy**: Pros: strongest, fills gaps. Cons: slow cure, permanent, messy. Stack-up: sockets and metal parts.
- [ ] **Neutral-cure RTV**: Pros: flexible, removable, seals gaps. Cons: slow cure, adhesives don't stick to it afterward. Stack-up: serviceable seals.

- **Acetoxy RTV** (vinegar smell): releases acid that **corrodes copper and solder joints**. Avoid.

- [ ] **B-7000 / E6000**: Pros: flexible and repairable. Cons: solvent smell, slow, stringy. Stack-up: prototype convenience.
- [ ] **Putty**: Pros: re-positionable. Cons: not permanent. Stack-up: tuning jigs only.
- [ ] **Foam tape**: Pros: clean, vibration-decoupling. Cons: takes up space. Stack-up: mounting the crossover board.

- **Hot glue**: too bulky, the heat damages parts, and it doesn't seal well. Avoid.

---

## 19. Strain relief

| Option | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Polyolefin heat-shrink | 5 | 3 | 3 | 5 | 4 |
| Adhesive-lined (dual-wall) heat-shrink | 5 | 4 | 4 | 5 | 4 |
| Molded TPU / PVC boot | 2 | 5 | 5 | 1 | 5 |
| Silicone sleeve | 4 | 4 | 4 | 4 | 4 |
| UV resin fillet at the socket | 5 | 3 | 3 | 5 | 3 |

- [ ] **Heat-shrink**: cheap and quick, but limited flex support.
- [x] **Dual-wall heat-shrink**: glue inside grips the cable. **The best V1 option.**
- [ ] **Molded boot**: the professional result, but needs a mold. Industrial.
- [ ] **Silicone sleeve**: flexible and replaceable. Mid-tier.
- [ ] **UV resin fillet**: reinforces the socket inside the shell, but it's brittle under repeated stress.

---

## 20. Shell surface finish

| Option | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Sanded / raw print | 5 | 3 | 3 | 5 | 2 |
| UV resin clear coat (dip or brush) | 5 | 4 | 4 | 4 | 4 |
| Polishing compound | 5 | 4 | 3 | 3 | 3 |
| Spray lacquer / 2K clear | 4 | 4 | 4 | 3 | 4 |
| Anodizing (aluminum only) | 3 | 5 | 5 | 1 | 5 |
| Bead blast | 4 | 4 | 4 | 2 | 5 |
| PVD coating (steel / titanium) | 2 | 5 | 5 | 1 | 4 |

- [ ] **Raw / sanded**: fast, but rough, collects grime, uncomfortable. Early fit tests only.
- [x] **UV clear coat**: glossy, seals layer lines, and stays skin-safe if you use biocompatible resin. **The V1 recommendation.**
- [ ] **Polishing**: high shine without a coating, but labor-intensive.
- [ ] **Spray lacquer / 2K clear**: even finish, but many sprays are **not rated for skin contact**, and 2K sprays need proper ventilation and protection. Use with caution.
- [ ] **Anodizing**: durable color for aluminum. Industrial.
- [ ] **Bead blast**: premium matte look on metal. Industrial.
- [ ] **PVD**: very hard colored coating. Flagship.

---

## 21. Carrying case (accessory)

| Option | Cost | Function | Durability | V1 ease | Scale |
|---|---|---|---|---|---|
| Soft pouch | 5 | 2 | 3 | 5 | 5 |
| EVA zip hard case | 5 | 4 | 4 | 5 | 5 |
| PU leather case | 4 | 4 | 3 | 5 | 5 |
| Real leather case | 2 | 4 | 4 | 4 | 4 |
| Aluminum puck / screw-top | 3 | 5 | 5 | 4 | 4 |
| Molded plastic (custom branded) | 1 | 4 | 4 | 1 | 5 |

- [ ] **Pouch**: cheap, but little protection.
- [x] **EVA zip case**: protective and cheap. **The V1 and mid-tier default.**
- [ ] **PU leather**: nice look, but peels over time.
- [ ] **Real leather**: premium, but cost.
- [ ] **Aluminum puck**: very protective and premium, but heavy and can scratch the IEMs without a lining.
- [ ] **Custom molded**: on-brand, but needs tooling. Industrial.

---

## Decision sheet

Fill in the last two columns as you go. The "Suggested" column gives a starting default for each part.

| Part | Suggested V1 | Suggested industrial | Our V1 pick | Our industrial pick |
|---|---|---|---|---|
| Shell | Tough resin (mockups), biocompatible resin (worn) | Biocompatible resin / aluminum / injection-molded | Standard UV resin for fit mockups; biocompatible resin for anything worn | Biocompatible / medical resin |
| Faceplate | Same or tinted resin | Aluminum or carbon fiber | Same resin as the shell | Tinted / pigmented resin |
| Nozzle | Printed with shell | Aluminum insert | Printed as part of the shell | Printed as part of the shell |
| Nozzle filter | Stainless or acoustic mesh | Acoustic mesh (specified resistance) | Stainless woven mesh, plus polyester/nylon mesh while tuning | Polyester / nylon acoustic mesh |
| Sound tubes | Silicone | Printed-in channels | Silicone | Channels printed into the shell |
| Dampers | Damper kit (clone or branded) | Branded dampers | Generic clone dampers | Generic clone dampers |
| Driver mounting | Printed mounts + putty during tuning | Separate acoustic module | Mounts printed into the shell | Separate printed acoustic module |
| Vent | Mesh-covered hole | Damper or ePTFE vent | Mesh-covered hole | Mesh-covered hole |
| DD diaphragm | LCP or composite dome | Same or upgraded | PET or PEN | Composite dome + PU surround |
| DD magnet / coil | N52, copper or CCAW | N52 / dual magnet, CCAW | N48–N52, copper voice coil | N48–N52, copper voice coil |
| BA | Bellsing | Knowles / Sonion / Bellsing | Bellsing | Bellsing |
| Piezo | PZT bimorph IEM tweeter unit | PZT or multilayer | PZT bimorph IEM tweeter | PZT bimorph IEM tweeter |
| Resistors | Through-hole (bench), 0603 SMD (shell) | Thin-film SMD | SMD thin-film | SMD thin-film |
| Capacitors | C0G (piezo), X7R (BA) | Same, tighter tolerance | C0G / NP0 | C0G / NP0 |
| Crossover board | Point-to-point, then FR4 | Flex PCB | Rigid FR4 | Rigid FR4 |
| Internal wire | Solderable enameled copper | Same / Litz | Solderable enameled copper | Solderable enameled copper |
| Solder | Leaded 63/37 (bench only) | Lead-free SAC305 | Not selected | Not selected |
| Connector | Recessed 0.78 mm 2-pin | Recessed 2-pin | Recessed 0.78 mm 2-pin, gold over nickel | Recessed 0.78 mm 2-pin, gold over nickel |
| Cable conductor | OFC or SPC | SPC / OCC | OFC, 4-core braid, 3.5 mm plug | OFC, 4-core braid, 4.4 mm plug |
| Cable jacket | TPE | TPE or PU | TPE | TPE |
| Eartips | Silicone S/M/L | Silicone + foam + hybrid | Soft silicone, S/M/L | Soft silicone, with firm silicone as a second option |
| Adhesives | UV resin + epoxy for socket | UV resin + epoxy | UV resin | UV resin |
| Strain relief | Dual-wall heat-shrink | Molded boot | Dual-wall heat-shrink | Dual-wall heat-shrink |
| Surface finish | UV clear coat | Clear coat / anodize | UV clear coat | UV clear coat |
| Case | EVA zip | EVA or aluminum, branded | EVA zip case | EVA zip case |
