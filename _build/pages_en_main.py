# -*- coding: utf-8 -*-
"""English pages (site/en/) — home, about, products and product detail pages."""
from build import *
set_lang("en")

def cta_line(txt):
    return f'<div class="btns"><a class="btn" href="contact.html#form">{txt}</a><a class="btn ghost" href="vehicles.html">Check vehicle fit</a></div>'
P = "products.html"

# ───────────── Home ─────────────
inds = [
    ("industries.html#trade", "Electrical, HVAC & fit-out trades", "Electricians, HVAC and plumbing installers, carpenters and painters — every tool and consumable in its place."),
    ("industries.html#service", "Service & maintenance", "Lift, machinery, EV-charger and medical-equipment technicians keep spare parts and instruments organised."),
    ("industries.html#public", "Public & emergency services", "Fire, ambulance, police and utilities — equipment secured firmly and within quick reach."),
    ("industries.html#lastmile", "Parcel & last-mile delivery", "Folding shelves carry bulky goods when empty and sort parcels when full."),
]
IND_IMG = {"industries.html#trade": IMG["systainer_use"], "industries.html#service": IMG["drawers"], "industries.html#public": IMG["fire"], "industries.html#lastmile": IMG["fold_parcel"]}
body = hero("GERMAN VAN RACKING SINCE 1930", "German engineering<br>for your mobile workshop",
            "The bott vario3 van racking system — lightweight modules, crash-tested fully loaded, configured for your trade and your vehicle. Planning, import, installation and after-sales, all from the authorised distributor in Taiwan.", IMG["hero"])
body += '''<div class="wrap" style="margin-bottom:24px"><div class="stats">
<div class="stat"><b>1930</b><span>Founded in Gaildorf, Germany — a family-owned company</span></div>
<div class="stat"><b>30+</b><span>Countries with subsidiaries and partners</span></div>
<div class="stat"><b>70 kg</b><span>Max. load per vario3 full-extension drawer</span></div>
<div class="stat"><b>50 km/h</b><span>Crash test on a fully loaded vehicle</span></div>
</div></div>'''
body += section(head("WHY BOTT", "Why professional fleets choose bott", "Not just shelving, but a proven mobile workspace system. Published specifications let you compare before you buy.", True) +
    '<div class="grid g4">' +
    feature("01", "Made in Europe", "Founded in 1930 and produced in bott's own plants in Germany, the UK and Hungary, certified to ISO 9001 / ISO 14001.") +
    feature("02", "Crash-tested fully loaded", "Tested at 50 km/h on a fully loaded vehicle: drawers stay closed and the load stays in place.") +
    feature("03", "Lightweight & modular", "Aluminium and steel modules combine freely to suit your work, and can be extended later.") +
    feature("04", "Transparent quotes", "Published load ratings and dimensions, plus a layout drawing and itemised quote for every project.") + "</div>")
body += section(head("PRODUCT SYSTEM", "The bott product system", "From a complete van fit-out to a single storage case — choose what fits your work.") +
    '<div class="grid g3">' +
    card("bott-vario3.html", IMG["vario3"], "bott vario3 van racking", "Drawers, shelves, underfloor modules and linings in one modular system — iF Design Award winner.", ["Flagship"]) +
    card("folding-shelves.html", IMG["fold_parcel"], "Folding shelves", "Gas-spring assisted, one-hand folding — one van for bulky goods and parcels.", ["Last mile"]) +
    card("starter-packages.html", IMG["starterM"], "Starter packages S/M/L", "Pre-configured packages by vehicle length — easy to choose, quick to quote.", ["Quick start"]) +
    card("cases-storage.html", IMG["systainer_use"], "Systainer³ · bottBox · perfo", "Stackable cases, small-parts boxes and perforated panels — from van to job site.", ["Storage"]) +
    card("roof-racks.html", IMG["ultiloader"], "Roof racks & ULTILoader", "Anodised aluminium roof racks; ladders lowered to waist height.", ["Roof"]) +
    card("accessories.html", IMG["airline"], "Load securing · power · interior", "Airline rails, C-Lash, lighting, inverters, CarOffice and more.", ["Accessories"]) +
    "</div>", "alt")
body += section(head("INDUSTRIES", "Planned for your trade, not one size fits all", "Every trade has different tools, consumables and workflows. bott offers proven layouts for each.") +
    '<div class="hcards">' + "".join(f'<a class="hcard" href="{h}"><img src="{IND_IMG[h]}" alt="{tt}" loading="lazy"><div class="body"><h3>{tt}</h3><p>{d}</p><span class="more">→</span></div></a>' for h, tt, d in inds) + "</div>")
body += f'''<section class="block dark"><div class="wrap"><div class="split">
<div><span class="eyebrow">VEHICLES</span><h2>European, Japanese and Korean vans welcome</h2>
<p class="lead">bott offers vehicle-specific solutions for Ford, Mercedes-Benz, Volkswagen, Renault, Peugeot, Citroën, Fiat, Opel, Toyota, Hyundai, Kia, IVECO, MAN and more. Book a survey for common Taiwanese models such as Transit, Sprinter, Crafter and Hiace.</p>
<div class="btns"><a class="btn" href="vehicles.html">See supported vehicles</a></div></div>
<img src="{IMG["sprinter"]}" alt="bott fit-out in a Mercedes-Benz large van" loading="lazy"></div></div></section>'''
body += section(head("HOW WE WORK", "Six steps from inquiry to handover", "", True) + steps(), "alt")
body += section(head("INSIGHTS", "Insights") + '<div class="grid g3">' +
    card("article-van-racking-guide.html", IMG["drawers"], "Choosing van racking: aluminium modules vs. plywood and angle steel", "Weight, safety, space and resale value compared.", ["Buying guide"]) +
    card("article-crash-safety.html", IMG["sprinter2"], "Why crash testing matters for van racking", "How hard does unsecured cargo hit in an emergency stop? Three questions to ask before you convert.", ["Safety"]) +
    card("article-last-mile.html", IMG["fold_sprinter"], "Folding shelves for delivery vans: a practical guide", "How one van can handle bulky goods and small parcels.", ["Logistics"]) + "</div>")
page("index.html", "bott Taiwan | bott vario3 Van Racking & Vehicle Conversion — Authorised Distributor",
     "Authorised bott distributor in Taiwan. bott vario3 van racking: lightweight modules, crash-tested at 50 km/h fully loaded, planned for your trade and vehicle. Free consultation.", body)

# ───────────── About ─────────────
miles = [("1930", "Wilhelm Bott founds an engineering workshop in Gaildorf, Germany."), ("1969", "Launch of the workshop equipment range."),
         ("1976–1983", "Operations established in France, the UK (partnership) and Italy."), ("1992", "Production site opens in Hungary."),
         ("2000", "Launch of the bott vario vehicle conversion range."), ("2010", "Second generation bott vario2."),
         ("2019", "Third generation bott vario3 launched."), ("2020", "bott vario3 wins the iF Design Award."),
         ("2023", "Customer centre opens in Gaildorf-Münster."), ("2025", "Acquisition of Van Guard Accessories (UK), adding roof and ladder systems.")]
tl = '<div class="grid g2">' + "".join(f'<div class="feature"><div class="ic">{y}</div><p>{x}</p></div>' for y, x in miles) + "</div>"
body = hero("ABOUT BOTT", "A German family business<br>building efficient workspaces for almost a century",
            "Since 1930 bott has designed working environments for professionals — from factory workbenches to van racking. The goal is always the same: make the most of space and time.", IMG["center"], sub=True, crumbs=[(None, "About bott")])
body += section(f'''<div class="split"><div>{head("WHO WE ARE", "bott. mastering space and time.")}
<p>Bott GmbH &amp; Co. KG is a family-owned group headquartered in Gaildorf, Germany. In 2024 the group employed around <b>1,600 people</b> with revenue of about <b>EUR 248 million</b>, serving customers in <b>more than 30 countries</b> through its own subsidiaries and partner network.</p>
<p>The group has four business units: Vehicle Conversion, Workspace &amp; Storage, Electrical Laboratory Workstations, and Assembly &amp; Testing. The bott vario vehicle range was introduced in 2000 and is now in its third generation, bott vario3.</p>
{checks(["Own production sites in Germany, the UK and Hungary — Quality Made in Europe", "Quality and environmental management to DIN EN ISO 9001 and ISO 14001", "bott vario3: iF Design Award; bottBox: iF and Red Dot design awards", "Group sustainability strategy from 2025: green sites, sustainable product design, responsible supply chain"])}</div>
<img src="{IMG["history"]}" alt="bott founded in 1930" loading="lazy"></div>''')
body += section(head("MILESTONES", "Milestones") + tl, "alt")
body += section(f'''<div class="split rev"><div>{head("BOTT TAIWAN", "Authorised in Taiwan: original system, local service")}
<p><b>{SITE["dist_en"]}</b> is the authorised bott distributor in Taiwan, responsible for import, planning, installation and local after-sales. A good conversion is more than bolting shelves into a van — it starts with understanding how you work.</p>
{checks(["Planned around your trade and workflow, not off-the-shelf", "Published specifications, layout drawings and itemised quotes", "Original bott modules, fitted by trained technicians", "A local warranty and service contact who answers"])}
<div class="btns"><a class="btn" href="service.html">Our service process</a><a class="btn ghost" href="contact.html#form">Contact us</a></div></div>
<img src="{IMG["partner"]}" alt="bott small van conversion" loading="lazy"></div>''')
page("about.html", "About bott | German Van Racking Brand Since 1930",
     "Founded in Gaildorf, Germany in 1930, bott employs around 1,600 people and serves 30+ countries. Learn about the brand and its authorised distributor in Taiwan.", body)

# ───────────── Products overview ─────────────
body = hero("PRODUCTS", "bott product overview", "One system, many combinations — from complete van racking and delivery shelves to a single storage case.", IMG["vario3"], sub=True, crumbs=[(None, "Products")])
body += section(head("PRODUCT LINEUP", "Core products") + '<div class="grid g3">' +
    card("bott-vario3.html", IMG["vario3"], "bott vario3 van racking", "Flagship modular system: full-extension drawers (up to 70 kg), shelves, underfloor modules (200 kg slides), linings and lighting.", ["Flagship", "All trades"]) +
    card("folding-shelves.html", IMG["fold_transit"], "Folding shelves", "Gas springs and damped profiles for one-hand folding; three depths, up to three levels, LED strips and load securing.", ["Logistics"]) +
    card("starter-packages.html", IMG["starterL"], "Starter packages", "Pre-configured S / M / L packages by vehicle length for a fast start with bott.", ["Quick start", "Fleets"]) + "</div>")
body += section(head("STORAGE & ACCESSORIES", "Storage and accessories") + '<div class="grid g3">' +
    card("cases-storage.html", IMG["sysL"], "Systainer³ · bottBox · perfo", "Stackable cases (20 kg each), small-parts boxes and perforated panels on a 38.1 mm grid.", ["Storage"]) +
    card("roof-racks.html", IMG["roof"], "Roof racks & ULTILoader", "Anodised aluminium roof racks with an aerodynamic profile; ladder system lowers to waist height.", ["Roof"]) +
    card("accessories.html", IMG["light"], "Load securing · power · interior", "Airline rails, C-Lash, nets, LED lighting, inverters, CarOffice and bottTainer.", ["Accessories"]) + "</div>", "alt")
body += section(head("COMPARE", "Product comparison", "Not sure which fits? Start with this table — or let a consultant plan it with you.") + spec([
    ["bott vario3", "Complete mobile workshop", "Electrical, HVAC, maintenance, service", "Drawers, shelves, underfloor, linings", "Configured per vehicle and trade"],
    ["Folding shelves", "Mixed bulky / small loads", "Parcel, logistics, replenishment", "Gas-spring folding, three depths", "Per vehicle"],
    ["Starter packages", "Fast roll-out", "Small teams, fleet standardisation", "Pre-configured S / M / L", "Standard package"],
    ["Systainer³ & storage", "Take tools to the job", "All trades", "Stackable, T-LOC compatible", "Individual items"],
    ["Roof racks & ladders", "Long goods and ladders", "Electrical, telecom, fit-out", "Aluminium, ULTILoader", "Per vehicle"],
], ["Product", "Purpose", "Best for", "Key features", "Configuration"]))
page("products.html", "Products | bott vario3, Folding Shelves, Storage, Roof Racks",
     "bott product overview: bott vario3 van racking, folding shelves, Starter packages, Systainer³ cases, roof racks and ULTILoader ladder systems, load securing and power accessories.", body)

# ───────────── bott vario3 ─────────────
body = hero("VAN RACKING SYSTEM", "bott vario3<br>modular van racking", "The third generation of bott vario, launched in 2019 and winner of the iF Design Award 2020. Drawers, shelves, underfloor modules, linings, lighting and load securing — reorganise your van around your work.", IMG["vario3"], sub=True, crumbs=[(P, "Products"), (None, "bott vario3")])
body += '<nav class="anchor-nav"><div class="wrap"><a href="#modules">Modules</a><a href="#safety">Safety</a><a href="#spec">Specifications</a><a href="#fleet">Fleets</a><a href="#faq">FAQ</a></div></nav>'
body += section(f'''<div class="split"><div>{head("OVERVIEW", "A mobile workshop built for professionals")}
<p>bott vario3 is bott's premium modular van racking series for trades, service and construction. Each module is positioned around tool size, frequency of use and weight — everyday tools within reach, heavy items low down, and a clear path through the cargo area.</p>
{checks(["Aluminium and steel construction: rigid yet lightweight", "Modular: add or change modules later without starting over", "Bolted structure keeps drawers closed in a fully loaded crash test", "Integrates lighting, power and digital fleet management"])}{cta_line("Plan my vario3 van")}</div>
<img src="{IMG["hero"]}" alt="bott vario3 van racking" loading="lazy"></div>''')
mods = [
    ("drawers", "Full-extension drawers & dividers", "Drawers extend fully and carry up to 70 kg each, with dividers and small-parts boxes. Swivel drawers can be reached from outside the van."),
    ("underfloor", "Underfloor modules & load floors", "Use the space beneath the floor for long or heavy items; telescopic slides rated up to 200 kg."),
    ("lining", "Cargo-area lining", "Vehicle-specific side and floor linings protect the body, are easy to clean and help retain value."),
    ("light", "Lighting & power", "Interior and exterior LED lighting, auxiliary power, integrated inverters, warning lights and communication equipment."),
    ("caroffice", "bott vario CarOffice", "A mobile office organiser that hangs on the passenger seat — documents, tablet and laptop all in place."),
    ("bottbox", "bottBox & TiltBox", "Small-parts boxes with viewing windows: screws, fittings and terminals sorted and visible at a glance."),
]
body += section(head("MODULES", "Modules", "Combine freely — your consultant will recommend a layout for your vehicle and trade.") + '<div class="grid g3" id="modules">' +
    "".join(card(None, IMG[k], x, d) for k, x, d in mods) + "</div>", "alt")
body += f'''<section class="block dark" id="safety"><div class="wrap"><div class="split">
<div><span class="eyebrow">SAFETY</span><h2>Crash-tested fully loaded</h2>
<p class="lead">In an emergency stop or collision, cargo surges forward with many times its own weight. bott vario3 has been tested by independent experts at <b>50 km/h on a fully loaded vehicle</b> (bott states the test follows the ECE R44 procedure), simulating a serious accident — drawers stay closed and the load stays in place.</p>
<p class="muted">Manufactured under DIN EN ISO 9001 quality and ISO 14001 environmental management. Test conditions per bott technical documentation.</p>
<div class="btns"><a class="btn" href="article-crash-safety.html">Read: why crash testing matters</a></div></div>
<img src="{IMG["award"]}" alt="bott vario3 design award" loading="lazy"></div></div></section>'''
body += section(head("SPECIFICATIONS", "Specifications at a glance", "Published figures for an informed decision.") + '<div id="spec"></div>' + spec([
    ("Positioning", "Premium modular van racking series"), ("Materials", "Aluminium profiles combined with steel"),
    ("Drawers", "Full extension, up to 70 kg each; dividers, small-parts boxes, swivel drawers available"),
    ("Underfloor modules", "Telescopic slides rated up to 200 kg"), ("Safety", "Crash test at 50 km/h, fully loaded (per bott's published procedure)"),
    ("Management systems", "DIN EN ISO 9001 / ISO 14001"), ("Design award", "iF Design Award 2020"),
    ("Vehicles", "Small, medium and large vans; bottTainer for pick-ups — confirmed by vehicle survey"),
    ("Load securing", "Airline rails, patented C-Lash system, nets, straps"), ("Planning", "bott configuration tools, layout drawing and itemised quote"),
]) + '<p class="note">Specifications compiled from bott\'s published information (bott.de, December 2026). Actual configuration and load ratings depend on vehicle and module combination; the formal quotation applies.</p>')
body += section(f'''<div class="split rev" id="fleet"><div>{head("FLEET", "Fleet solutions from 5 to 500 vehicles")}
<p>Companies running many vans need consistency. bott fleet solutions provide:</p>
{checks(["Standardised layouts: the same trade, the same layout — staff find tools in any van", "Cross-model compatibility across brands and lengths", "Central project management from planning to staged delivery", "Integration with digital vehicle data, smart storage and charging management"])}
<div class="btns"><a class="btn" href="contact.html#form">Ask about fleet solutions</a></div></div>
<img src="{IMG["sprinter2"]}" alt="bott fleet conversion Mercedes-Benz Sprinter" loading="lazy"></div>''', "alt")
fh, fs = faq([
    ("Will bott vario3 fit my vehicle?", "bott offers solutions for most European, Japanese and Korean vans. See the Vehicles page, or send an inquiry and we will arrange a vehicle survey."),
    ("Will racking make the van heavy and thirsty?", "vario3 combines aluminium and steel and can be trimmed to the modules you actually need. We assess total weight and load distribution during planning."),
    ("Can I change the layout later?", "Yes. vario3 is modular — modules can be added, moved or replaced without rebuilding everything."),
    ("Can the racking move to a new van?", "It depends on the old and new models and modules; our technicians can assess whether a transfer is feasible."),
])
body += section(head("FAQ", "Frequently asked questions") + f'<div id="faq">{fh}</div>')
body += related("bott-vario3.html")
page("bott-vario3.html", "bott vario3 Van Racking | 70 kg Drawers, Crash-Tested", "bott vario3 modular van racking: full-extension drawers up to 70 kg, 200 kg underfloor slides, crash-tested at 50 km/h fully loaded, iF Design Award. Planning and installation in Taiwan.", body, fs)

# ───────────── Folding shelves ─────────────
body = hero("FOLDING SHELVES", "Folding shelves<br>bulky goods or parcels — one van", "Designed for parcel, logistics and delivery vans. Gas springs and damped profiles let you fold shelves one-handed, so one vehicle handles both bulky items and small parcels.", IMG["fold_parcel"], sub=True, crumbs=[(P, "Products"), (None, "Folding shelves")])
body += section(f'''<div class="split"><div>{head("LAST MILE", "Space efficiency for the last mile")}
<p>Delivery loads change every day: a van full of small parcels in the morning, a large appliance in the afternoon. Fixed shelves waste space; no shelves means chaos. bott vario3 folding shelves switch between both in seconds.</p>
{checks(["Gas springs and damped profiles: easy folding, no sudden drops", "Three depths, stackable up to three levels", "Optional LED strip for early mornings and car parks", "Compatible with C-Lash / Front-Lash load securing", "Anti-slip mats keep parcels in place"])}{cta_line("Ask about folding shelves")}</div>
<img src="{IMG["fold_sprinter"]}" alt="Folding shelves with lighting in a Mercedes-Benz Sprinter" loading="lazy"></div>''')
body += section(head("USE CASES", "Use cases") + '<div class="grid g4">' +
    feature("01", "Courier & parcel (CEP)", "Parcels sorted by route and level, ready at each stop.") +
    feature("02", "Florists & fresh goods", "Fragile goods kept on separate levels, no crushing.") +
    feature("03", "Parts & vending replenishment", "Parts and refills clearly organised.") +
    feature("04", "Home delivery", "Fold the shelves away for large items.") + "</div>", "alt")
body += section('<div class="grid g2">' + card(None, IMG["fold_transit"], "Ford Transit with folding shelves and load bars", "Folding shelves combined with load bars for flexibility and safety.") +
    card(None, IMG["fold_strap"], "Securing parcels with straps", "Parcels on the shelves can be strapped down so nothing scatters under braking.") + "</div>" +
    '<p class="note">bott publishes a 2026 folding-shelf brochure — ask us for detailed dimensions and load ratings.</p>')
body += related("folding-shelves.html")
page("folding-shelves.html", "bott Folding Shelves for Delivery Vans", "bott vario3 folding shelves: gas-spring one-hand folding, three depths, up to three levels, LED strip and load-securing compatible. For parcel, logistics and delivery vans.", body)

# ───────────── Starter ─────────────
body = hero("STARTER PACKAGES", "Starter packages<br>S / M / L", "Don't want to plan from scratch? bott's pre-configured packages, chosen by vehicle length, get you into a German van racking system fast.", IMG["starterM"], sub=True, crumbs=[(P, "Products"), (None, "Starter packages")])
body += section(head("CHOOSE YOUR SIZE", "Three sizes for different van lengths", "Vehicle fit and contents follow bott's package list and the vehicle survey.", True) + '<div class="grid g3">' +
    card(None, IMG["starterS"], "Starter S", "For small vans. Shelving and storage on both sides for everyday tools and consumables.", ["Small vans"]) +
    card(None, IMG["starterM"], "Starter M", "For medium vans. Adds drawers and storage modules for finer organisation.", ["Medium vans"]) +
    card(None, IMG["starterL"], "Starter L", "For large vans. A complete fit-out including workstation modules such as Workshop MW 1000.", ["Large vans"]) + "</div>")
body += section(f'''<div class="split"><div>{head("WHY STARTER", "Why choose a Starter package?")}
{checks(["Layouts already proven by bott — simple to choose", "Standard contents make pricing and lead times predictable", "Ideal for rolling out consistent layouts across a fleet", "Extend later with additional vario3 modules"])}
{cta_line("Get a Starter package quote")}</div>
<img src="{IMG["starterL"]}" alt="bott Starter L package" loading="lazy"></div>''', "alt")
body += related("starter-packages.html")
page("starter-packages.html", "bott Starter Packages S/M/L | Standard Van Racking", "bott Starter packages S, M and L: pre-configured van racking by vehicle length, easy to choose and quick to quote — ideal for fleets.", body)

# ───────────── Storage ─────────────
body = hero("CASES & ORGANISATION", "Systainer³ · bottBox · perfo<br>from van to job site", "Stackable storage that locks into the racking — tools stay organised and go straight to the job.", IMG["systainer_use"], sub=True, crumbs=[(P, "Products"), (None, "Storage")])
body += '<nav class="anchor-nav"><div class="wrap"><a href="#systainer">Systainer³</a><a href="#bottbox">bottBox</a><a href="#perfo">perfo panels</a></div></nav>'
body += section(head("SYSTAINER³", "Systainer³ stackable cases", "Made in Germany and compatible with T-LOC; 20 kg per case, 40 kg when coupled.") + '<div id="systainer"></div>' +
    '<div class="grid g3">' + card(None, IMG["sysM"], "Systainer³ M", "396 × 296 mm; heights 112 / 137 / 187 / 237 / 337 / 437 mm.") +
    card(None, IMG["sysL"], "Systainer³ L", "508 × 296 mm; heights 137 / 187 / 237 mm.") +
    card(None, IMG["sysXXL"], "Systainer³ XXL", "792 × 296 mm; heights 237 / 337 mm, for long tools.") + "</div>" +
    '<div style="margin-top:28px">' + spec([
        ["Systainer³ M", "396 × 296", "112 / 137 / 187 / 237 / 337 / 437", "20 kg (40 kg coupled)"],
        ["Systainer³ L", "508 × 296", "137 / 187 / 237", "20 kg (40 kg coupled)"],
        ["Systainer³ XXL", "792 × 296", "237 / 337", "20 kg (40 kg coupled)"],
        ["Organizer M89 / L89", "M / L size", "89 (clear lid)", "—"],
        ["ToolBox L137 / L187 / L237", "L size", "137 / 187 / 237", "20 kg (40 kg coupled)"],
    ], ["Model", "L × W (mm)", "Height (mm)", "Load"]) + "</div>")
body += section(f'''<div class="split" id="bottbox"><div>{head("BOTTBOX", "bottBox small-parts boxes")}
<p>Small-parts boxes with viewing windows — screws, fittings and terminals sorted and visible without opening. bottBox has won both the iF Design Award and the Red Dot Award, and bott provides label templates for easy marking.</p>
{checks(["Viewing window: contents at a glance", "LED lighting and TiltBox options", "Works with vario3 drawers and shelves"])}</div>
<img src="{IMG["bottbox"]}" alt="bottBox with LED lighting" loading="lazy"></div>''', "alt")
body += section(f'''<div class="split rev" id="perfo"><div>{head("PERFO", "perfo perforated panels")}
<p>bott perfo steel panels have a history of more than 50 years and use a standard 38.1 mm (1.5 inch) grid, so older hooks still fit. The latest perfo clip is made from 100% recycled material.</p>
{checks(["Standard grid: arrange hooks and holders freely", "Use on side walls and inside doors", "Accessories shared with workshop and warehouse perfo systems"])}
{cta_line("Ask about storage")}</div>
<img src="{IMG["perfo"]}" alt="perfo perforated panel" loading="lazy"></div>''')
body += related("cases-storage.html")
page("cases-storage.html", "Systainer³ Cases, bottBox & perfo Panels | bott Storage", "bott storage: Systainer³ M/L/XXL stackable cases (20 kg each), bottBox small-parts boxes (iF / Red Dot), perfo panels on a 38.1 mm grid.", body)

# ───────────── Roof racks ─────────────
body = hero("ROOF RACKS & LADDER SYSTEMS", "Roof racks & ULTILoader<br>no more climbing for ladders", "Anodised aluminium roof racks combined with the ULTILoader ladder system from bott group company Van Guard — ladders come down to waist height.", IMG["ultiloader"], sub=True, crumbs=[(P, "Products"), (None, "Roof racks")])
body += section(f'''<div class="split"><div>{head("ROOF RACK", "Aluminium roof racks")}
<p>bott roof racks use anodised aluminium profiles — light yet extremely sturdy — with an aerodynamic profile to reduce drag and wind noise. Ideal for pipes, long materials and ladders.</p>
{checks(["Anodised aluminium, weather and corrosion resistant", "Aerodynamic profile for less wind noise", "Combine with load stops, rollers and ladder systems"])}</div>
<img src="{IMG["roof"]}" alt="bott aluminium roof rack" loading="lazy"></div>''')
body += section(f'''<div class="split rev"><div>{head("ULTILOADER", "ULTILoader ergonomic ladder system")}
<p>In 2025 bott acquired Van Guard Accessories (UK), bringing the ULTILoader into the range. The ladder lowers from the roof to waist height at the side of the van, so one person can load and unload safely.</p>
{checks(["One-person operation, less working at height", "For electrical, telecom, HVAC and fit-out trades that use ladders daily", "bott × Van Guard brochure available"])}
{cta_line("Ask about roof racks")}</div>
<img src="{IMG["ultiloader"]}" alt="ULTILoader ladder system" loading="lazy"></div>''', "alt")
body += section('<div class="grid g2">' + card(None, IMG["ladder"], "Interior ladder holder", "Short and folding ladders can be secured inside the cargo area.") + card(None, IMG["partner"], "Small vans too", "Vehicle-specific solutions, confirmed by survey.") + "</div>")
body += related("roof-racks.html")
page("roof-racks.html", "Roof Racks & ULTILoader Ladder System | bott Taiwan", "bott anodised aluminium roof racks and the Van Guard ULTILoader ladder system — ladders lowered to waist height for safe one-person handling.", body)

# ───────────── Accessories ─────────────
body = hero("ACCESSORIES", "Load securing · power & lighting · interior", "The accessories that complete bott vario3: secure the load, light the cargo area, power your tools.", IMG["airline"], sub=True, crumbs=[(P, "Products"), (None, "Accessories")])
body += '<nav class="anchor-nav"><div class="wrap"><a href="#load">Load securing</a><a href="#power">Power & lighting</a><a href="#interior">Interior</a><a href="#pickup">bottTainer</a></div></nav>'
body += section(head("LOAD SECURING", "Load securing", "You carry more than tools — equipment, gas cylinders and long goods too. Secured cargo is safe cargo.") + '<div id="load"></div><div class="grid g4">' +
    card(None, IMG["airline"], "Airline rails", "Standard rails on walls and floor; straps and fittings positioned anywhere.") +
    card(None, IMG["net"], "Cargo nets", "Quick, firm hold for bulky or irregular items.") +
    card(None, IMG["bar"], "Load bars", "Brace across the cargo area to hold boxes and equipment.") +
    card(None, IMG["strap"], "Straps & fittings", "With the patented C-Lash system and Front-Lash, plus gas-cylinder holders.") + "</div>")
body += section(f'''<div class="split" id="power"><div>{head("POWER & LIGHT", "Power and lighting")}
{checks(["Interior and exterior LED work and cargo lighting", "Warning lights and special signalling equipment", "Integrated inverters, on-board distribution and auxiliary power", "Mobile network and communication equipment"])}
<p class="muted small">Electrical work involves the vehicle's electrical system and is assessed and installed by our technicians for each model.</p></div>
<img src="{IMG["light"]}" alt="bott vehicle lighting" loading="lazy"></div>''', "alt")
body += section('<div id="interior"></div>' + head("INTERIOR", "Interior accessories") + '<div class="grid g3">' +
    card(None, IMG["caroffice"], "bott vario CarOffice", "Mobile office organiser hanging on the passenger seat.") +
    card(None, IMG["lining"], "Side, roof and floor linings", "Protect the body, retain vehicle value, easy to clean.") +
    card(None, IMG["drawers"], "Pull-out table, long-goods tray, rule holder", "Folding worktop (vice-ready), long-goods trays, folding-rule compartments and more.") + "</div>")
body += section(f'''<div class="split rev" id="pickup"><div>{head("PICK-UP", "bottTainer for pick-up trucks")}
<p>Pick-ups are increasingly popular in Taiwan, but an open load bed is exposed to rain and theft. bottTainer is a lockable, weatherproof container for the load bed, fitted with drawers, a roller shutter or doors — turning a pick-up into a mobile workshop.</p>
{cta_line("Ask about bottTainer")}</div>
<img src="{IMG["botttainer"]}" alt="bottTainer on a pick-up" loading="lazy"></div>''')
body += related("accessories.html")
page("accessories.html", "Load Securing, Power, Interior & bottTainer | bott Taiwan", "bott accessories: Airline rails, C-Lash, nets, load bars, LED lighting, inverters, CarOffice, linings and the bottTainer pick-up container.", body)
