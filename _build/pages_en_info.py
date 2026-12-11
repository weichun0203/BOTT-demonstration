# -*- coding: utf-8 -*-
"""English pages (site/en/) — industries, vehicles, references, service, FAQ, contact, privacy, insights."""
from build import *
set_lang("en")

def ind_block(id_, eyebrow, title, lead, items, img, rec, cls=""):
    rev = " rev" if cls == "alt" else ""
    return f'''<section class="block {cls}" id="{id_}"><div class="wrap"><div class="split{rev}"><div>
<span class="eyebrow">{eyebrow}</span><h2>{title}</h2><p class="lead">{lead}</p>
<div class="pill-row" style="margin-bottom:18px">{"".join(f'<span class="pill">{x}</span>' for x in items)}</div>
<p><b>Recommended setup: </b>{rec}</p>
<div class="btns"><a class="btn" href="contact.html#form">Get a layout for my trade</a></div></div>
<img src="{img}" alt="{e(title)}" loading="lazy"></div></div></section>'''

# ───────────── Industries ─────────────
body = hero("INDUSTRIES", "Van layouts planned by industry", "Electricians need cables and terminals sorted, HVAC installers need refrigerant cylinders secured, couriers need flexible space. bott offers proven layouts for each.", IMG["sprinter"], sub=True, crumbs=[(None, "Industries")])
body += '<nav class="anchor-nav"><div class="wrap"><a href="#trade">Trades</a><a href="#service">Service & maintenance</a><a href="#public">Public services</a><a href="#lastmile">Last mile</a></div></nav>'
body += ind_block("trade", "TRADE", "Electrical, HVAC & fit-out trades", "Lots of tools, many consumables, constant site visits. With everything in a fixed place, you stop searching on arrival.",
    ["Electricians", "HVAC & refrigeration", "Plumbing", "Carpentry & interiors", "Painting", "Landscaping"], IMG["systainer_use"],
    "vario3 drawers + bottBox + Systainer³ cases + roof rack / ULTILoader + gas-cylinder holder.")
body += ind_block("service", "SERVICE & MAINTENANCE", "Service & maintenance technicians", "Field technicians visit several sites a day: spare parts must be complete, instruments protected and paperwork easy.",
    ["Technical customer service", "Lifts & building services", "Machinery & industrial repair", "Forklifts & construction machinery", "EVs & charging infrastructure", "Medical & lab equipment", "Tool rental"], IMG["drawers"],
    "vario3 drawers and dividers + underfloor module (200 kg slides) + CarOffice + on-board power and inverter.", "alt")
body += ind_block("public", "PUBLIC SERVICE", "Public & emergency services", "Every second counts on a call-out. Equipment must be secured firmly, easy to reach and built for heavy daily use.",
    ["Fire services", "Ambulance & command vehicles", "Police", "Water, power & gas utilities", "Forestry & municipal services"], IMG["fire"],
    "Custom cargo-area fit-out + Airline rails + warning lights and signalling + on-board power; bott has converted vehicles such as MAN TGE fire vehicles.")
body += ind_block("lastmile", "LAST MILE", "Parcel, logistics & delivery", "Parcel volumes change daily and bulky items mix with small ones. Space must adapt and goods must be easy to find.",
    ["Courier & parcel", "Home delivery", "Parts distribution", "Fresh goods & florists", "Vending replenishment"], IMG["fold_parcel"],
    "Folding shelves (three depths, up to three levels) + LED strip + C-Lash / Front-Lash + load bars.", "alt")
page("industries.html", "Industries | Van Conversions for Trades, Service, Public Services & Logistics",
     "bott van conversions by industry: electrical, HVAC and fit-out trades; service and maintenance; fire, ambulance and utilities; parcel and last-mile delivery.", body)

# ───────────── Vehicles ─────────────
rows = [
    ["Small vans", "Citroën, Dacia, Fiat, Ford, Mercedes-Benz, Opel, Peugeot, Renault, Volkswagen", "Ford Tourneo Connect, VW Caddy, Peugeot Partner, Citroën Berlingo, Renault Kangoo, etc."],
    ["Medium vans", "Citroën, Fiat, Ford, Hyundai, Mercedes-Benz, Nissan, Opel, Peugeot, Renault, Toyota, Volkswagen", "Ford Transit Custom / Tourneo Custom, Mercedes-Benz Vito, VW Transporter, Toyota Hiace, Hyundai Staria, Kia PV5, etc."],
    ["Large vans", "Citroën, Fiat, Ford, IVECO, MAN, Mercedes-Benz, Opel, Peugeot, Renault, Volkswagen", "Ford Transit, Mercedes-Benz Sprinter, VW Crafter, MAN TGE, IVECO Daily, Renault Master, etc."],
    ["Pick-ups & platforms", "bottTainer and other solutions per model", "Toyota Hilux, Ford Ranger, Mitsubishi Triton (L200), etc."],
]
body = hero("VEHICLES", "Supported vehicles", "bott offers vehicle-specific solutions for the major commercial vehicle brands. Below are bott's supported brands and models common in Taiwan; compatibility is confirmed by a vehicle survey.", IMG["partner"], sub=True, crumbs=[(None, "Vehicles")])
body += section(head("COMPATIBILITY", "Vehicle compatibility table", "Can't find your van? Send us the make, model and length and a consultant will check for you.") +
    spec(rows, ["Category", "Brands supported by bott", "Common in Taiwan (survey required)"]) +
    '<p class="note">Supported brands are compiled from bott\'s published information. Models common in Taiwan are the distributor\'s assessment list; Taiwanese model years, wheelbases and roof heights can differ from European specifications, so the final layout is confirmed by vehicle survey and bott data.</p>')
body += section(head("BRAND-SPECIFIC", "Why vehicle-specific solutions matter") + '<div class="grid g3">' +
    feature("01", "Follows the body shape", "Designed around wheel arches, side windows and door openings — no wasted space.") +
    feature("02", "Uses OEM mounting points", "Original mounting points are used wherever possible, minimising impact on the body.") +
    feature("03", "Linings planned together", "Side and floor linings cut to the model, protecting vehicle value.") + "</div>", "alt")
body += section(f'<div style="text-align:center">{head("CHECK YOUR VAN", "Tell us about your van", "Please have ready: make, model, year, length / wheelbase and roof height.", True)}<div class="btns" style="justify-content:center"><a class="btn" href="contact.html#form">Send vehicle details</a></div></div>')
page("vehicles.html", "Supported Vehicles | Transit, Sprinter, Crafter, Hiace bott Conversions",
     "bott van racking for Ford, Mercedes-Benz, Volkswagen, Toyota, Hyundai, Kia, Renault, Peugeot, MAN, IVECO and more — small, medium and large vans and pick-ups.", body)

# ───────────── References ─────────────
refs = [
    ("fire", "Fire service · MAN TGE", "Fire vehicle fit-out", "Fire vehicle interior based on the MAN TGE, with rescue equipment secured by zone for fast access."),
    ("fold_sprinter", "Logistics · Mercedes-Benz Sprinter", "Delivery van with folding shelves", "Folding shelves with LED lighting sort parcels by level and fold away for bulky items."),
    ("underfloor", "Service · Renault Kangoo", "Underfloor module in a small van", "The space under the floor stores long and heavy items, keeping the cargo floor level."),
    ("sprinter", "Trades · Mercedes-Benz", "Large-van mobile workshop", "Drawers, shelves, Systainer³ cases and load bars in a complete mobile workshop."),
    ("botttainer", "Landscaping · Pick-up", "bottTainer on a pick-up", "Lockable, weatherproof load-bed container with power-tool storage."),
    ("partner", "Service · Peugeot Partner", "Fully equipped small van", "Organised even in a small van: shelves, parts boxes and load securing."),
]
body = hero("REFERENCES", "References", "Across Europe, bott equips energy and utility companies, service fleets, emergency services and countless tradespeople. Below are international references from bott; Taiwanese projects will be added soon.", IMG["fire"], sub=True, crumbs=[(None, "References")])
body += section(head("INTERNATIONAL", "International references from bott") + '<div class="grid g3">' +
    "".join(card(None, IMG[k], x, d, [tag]) for k, tag, x, d in refs) + "</div>" +
    '<p class="note">Images and descriptions: bott published material. bott\'s customers include companies in energy, chemicals, power tools and fleet services.</p>')
body += section(f'''<div class="split"><div>{head("TAIWAN", "Join our first Taiwan projects")}
<p>bott has arrived in Taiwan and we are looking for our first vehicle owners and fleets. Early customers receive dedicated end-to-end planning, and — with your permission — the finished vehicle will be featured on this site.</p>
{checks(["Dedicated needs analysis and vehicle survey", "bott layout drawing and itemised quote", "Photo documentation on completion (published with consent)"])}
<div class="btns"><a class="btn" href="contact.html#form">Register for a first project</a></div></div>
<img src="{IMG["drawers"]}" alt="bott drawers in a van" loading="lazy"></div>''', "alt")
page("references.html", "References | bott Van Conversion Projects", "bott van conversion references: fire vehicles, delivery vans with folding shelves, underfloor modules, trade workshops and the bottTainer pick-up container. First Taiwan projects now open.", body)

# ───────────── Service ─────────────
body = hero("SERVICE", "Service process & warranty", "From the first call to every check-up after handover, you have one contact. Clear process, transparent pricing.", IMG["center"], sub=True, crumbs=[(None, "Service")])
body += section(head("PROCESS", "Our six-step process", "", True) + steps())
body += section(head("WHAT YOU GET", "Every customer receives") + '<div class="grid g3">' +
    feature("01", "Layout drawing", "Planned with bott's configuration tools, so you see the result before installation.") +
    feature("02", "Itemised quote", "Every module, accessory and labour item listed separately.") +
    feature("03", "Handover & warranty documents", "Operating instructions, load-securing briefing and warranty information.") + "</div>", "alt")
body += section(f'''<div class="split"><div>{head("WARRANTY", "Warranty & after-sales")}
<p><b>Product warranty:</b> per bott's Purchasing, Assembly and Warranty Conditions.</p>
<p><b>Installation warranty in Taiwan:</b> provided by the authorised distributor; period and scope are stated in the formal quotation and warranty certificate.</p>
{checks(["One after-sales contact by phone, email or online form", "Original bott parts ordered through the Taiwan distributor", "Repairs, adjustments and extensions after the warranty period", "Transfer to a new vehicle can be assessed"])}
<p class="muted small">Exclusions typically include accidents, natural disasters, overloading and unauthorised modification; see the warranty certificate for details.</p></div>
<img src="{IMG["sprinter2"]}" alt="bott after-sales service" loading="lazy"></div>''')
fh, fs = faq([
    ("Is planning and measuring free of charge?", "The needs analysis and initial planning are free. The consultant will confirm how and where the vehicle survey takes place."),
    ("How long from order to handover?", "bott modules are imported from Europe, so lead time depends on configuration and factory stock. We give an estimate with the quote; fleets can be delivered in stages."),
    ("What do I need to report a problem?", "Your licence plate, photos or video of the issue and a short description — contact us by phone, email or the online form."),
])
body += section(head("FAQ", "Service FAQ") + fh, "alt")
page("service.html", "Service Process & Warranty | bott Taiwan", "bott Taiwan service: online inquiry, needs analysis, vehicle survey, bott planning with itemised quote, import and installation, handover and local warranty.", body, fs)

# ───────────── FAQ ─────────────
fh, fs = faq([
    ("Where is bott from?", "bott is a German brand, founded in Gaildorf in 1930. It is a family-owned group with production sites in Germany, the UK and Hungary."),
    ("How does bott vario3 differ from plywood or angle-steel racking?", "bott vario3 is a modular aluminium-and-steel system that has been crash-tested fully loaded and can be extended or rearranged. Plywood and welded steel racking is usually one-off and its weight and safety are hard to verify. See our comparison article in Insights."),
    ("Will it fit my vehicle?", "bott supports most European, Japanese and Korean commercial vehicle brands. See the Vehicles page or send an inquiry and a consultant will check."),
    ("Can I buy individual cases or accessories?", "Yes. Systainer³ cases, bottBox and load-securing accessories are available individually."),
    ("Are there standard packages with predictable pricing?", "Yes. The Starter packages S / M / L are pre-configured by bott — ideal for a quick start or fleet standardisation."),
    ("Does racking affect vehicle inspection?", "Interior racking generally does not change the vehicle's external dimensions. Roof racks, lights and electrical equipment may be subject to regulations; we explain these during planning and install accordingly."),
    ("Can I see the products first?", "Please book through the form or by phone and we will arrange a presentation."),
    ("Do you offer fleet projects?", "Yes. Fleet solutions for companies with 5 or more vehicles include standardised layouts and central project management."),
    ("How does the warranty work?", "The product warranty follows bott's conditions; the installation warranty is provided by the Taiwan distributor, with period and scope stated in the quotation and warranty certificate."),
    ("Can you issue invoices and follow corporate procurement processes?", "Yes, we work with corporate and government quotation, procurement and invoicing processes."),
])
body = hero("FAQ", "Frequently asked questions", "The questions we hear most about bott products, vehicles, process and warranty.", IMG["drawers"], sub=True, crumbs=[(None, "FAQ")])
body += section(fh)
page("faq.html", "FAQ | bott Van Racking & Vehicle Conversion", "bott van racking FAQ: brand origin, comparison with plywood and steel racking, supported vehicles, Starter packages, inspection, fleet projects, warranty and invoicing.", body, fs)

# ───────────── Contact ─────────────
body = hero("CONTACT", "Contact us · free consultation", "Send us an inquiry and a consultant will get in touch to arrange a needs analysis and vehicle survey.", IMG["hero"], btns=False, sub=True, crumbs=[(None, "Contact")])
body += section('<div class="grid g3 contact-cards">' +
    feature("TEL", "Phone", f'<a href="{SITE["tel_href"]}">{SITE_EN["tel"]}</a>') +
    feature("MAIL", "Email", f'<a href="mailto:{SITE["email"]}">{SITE["email"]}</a>') +
    feature("MAP", "Address", f'<a href="{SITE["map"]}" target="_blank" rel="noopener">{SITE_EN["addr"]}</a>') + "</div>")
body += section(head("INQUIRY FORM", "bott product inquiry", "The form is in Traditional Chinese. English-speaking customers are welcome to email us instead — please include your vehicle make, model, length and trade.") +
    f'''<div id="form" class="form-frame"><iframe src="{SITE["form"]}" title="bott product inquiry form" loading="lazy"></iframe></div>
<p class="note">If the form does not load, <a href="{SITE["form"]}" target="_blank" rel="noopener">open it in a new window</a>, email <a href="mailto:{SITE["email"]}">{SITE["email"]}</a> or call {SITE_EN["tel"]}.</p>''', "alt")
body += section(head("NEXT", "What happens next", "", True) + '<div class="grid g3">' +
    feature("1", "We get in touch", "A consultant confirms your needs by phone or email.") +
    feature("2", "Needs analysis & survey", "We review your tools and workflow and measure the cargo area.") +
    feature("3", "Layout & quote", "You receive a bott layout plan and an itemised quote.") + "</div>")
page("contact.html", "Contact | bott Taiwan Free Consultation", "Contact the authorised bott distributor in Taiwan for a needs analysis, vehicle survey, bott vario3 layout plan and quote.", body)

# ───────────── Privacy ─────────────
body = hero("PRIVACY", "Privacy policy", "", IMG["center"], btns=False, sub=True, crumbs=[(None, "Privacy policy")])
body += section(f'''<article class="post">
<p>{SITE["dist_en"]} ("we"), the authorised bott distributor in Taiwan, values your privacy and processes your personal data in accordance with Taiwan's Personal Data Protection Act.</p>
<h2>1. Purpose and categories</h2><p>Through the website form, phone and email we collect your name, phone number, email, company name, vehicle and requirement details for product consultation, quotations, installation scheduling, after-sales service and customer relationship management.</p>
<h2>2. Period, territory and recipients</h2><p>Data is used by us within the Republic of China (Taiwan) for as long as the purpose requires; where necessary it is shared with bott or partner installers to deliver the services you request.</p>
<h2>3. Third-party form service</h2><p>The inquiry form is provided by a third-party form platform, and data transmission and storage are also subject to that platform's privacy policy.</p>
<h2>4. Your rights</h2><p>You may request to access, copy, correct, stop the processing of, or delete your personal data by emailing <a href="mailto:{SITE["email"]}">{SITE["email"]}</a>.</p>
<h2>5. Cookies</h2><p>This website may use cookies and analytics tools to improve your experience. You can refuse cookies in your browser settings.</p>
<p class="muted small">Any changes to this policy will be posted on this page. In case of discrepancy, the Traditional Chinese version prevails.</p></article>''')
page("privacy.html", "Privacy Policy", "Privacy policy of the authorised bott distributor in Taiwan.", body)

# ───────────── Insights ─────────────
DATE = "2026-12-11"
AUTHOR = "bott Taiwan editorial team"
ARTS = [
    ("article-van-racking-guide.html", "Choosing van racking: aluminium modules vs. plywood and angle steel", "Buying guide", IMG["drawers"],
     "Before converting a work van: weight, crash safety, use of space, flexibility and resale value compared for modular aluminium racking versus plywood and angle-steel racking."),
    ("article-crash-safety.html", "Why crash testing matters for van racking: 3 questions to ask", "Safety", IMG["sprinter2"],
     "Unsecured cargo hits far harder than you think in an emergency stop. What van racking crash tests show, and three questions to ask your converter."),
    ("article-last-mile.html", "Folding shelves for delivery vans: a practical guide", "Logistics", IMG["fold_sprinter"],
     "Mixed bulky goods and parcels? How folding shelves let one delivery van do both, and what to check on depth, levels and load securing."),
]
body = hero("INSIGHTS", "Insights", "Practical knowledge on van conversion, cargo organisation and road safety to support better buying decisions.", IMG["vario3"], btns=False, sub=True, crumbs=[(None, "Insights")])
body += section('<div class="grid g3">' + "".join(card(h, im, x, d, [tag, DATE], "Read more →") for h, x, tag, im, d in ARTS) + "</div>")
page("news.html", "Insights | Van Conversion & Cargo Organisation", "bott Taiwan insights: choosing van racking, crash testing and road safety, folding shelves for delivery vans.", body)

def article(slug, title, tag, img, desc, content):
    b = hero("INSIGHTS", title, "", img, btns=False, sub=True, crumbs=[("news.html", "Insights"), (None, tag)])
    b += section(f'<article class="post"><div class="meta">{DATE} | {AUTHOR} | {tag}</div>{content}'
                 f'<div class="btns"><a class="btn" href="contact.html#form">Book a free consultation</a><a class="btn ghost" href="news.html">Back to Insights</a></div></article>')
    schema = {"@context": "https://schema.org", "@type": "Article", "headline": title, "datePublished": DATE, "inLanguage": "en",
              "author": {"@type": "Organization", "name": AUTHOR}, "image": img, "description": desc}
    page(slug, title, desc, b, schema)

a1 = f'''<p>There are three common ways to fit out a work van: have a carpenter build plywood shelving, weld angle steel, or install modular German racking. The prices differ — but the real difference shows after three years of use. Here are five points of comparison.</p>
<h2>1. Weight and fuel consumption</h2><p>Plywood racking tends to use thick boards for strength, and angle steel is heavy in itself. Extra weight in the cargo area shows up in fuel use, braking and tyre wear. bott vario3 combines aluminium and steel — steel where rigidity is needed, aluminium elsewhere — to achieve structural strength at lower weight.</p>
<h2>2. Crash safety</h2><p>This is the most overlooked point, and the most important. In an emergency stop or collision, cargo surges forward. Home-built racking is hard to verify; bott vario3 has been <b>crash-tested at 50 km/h fully loaded</b> — drawers stay closed and the load stays in place. Further reading: <a href="article-crash-safety.html">Why crash testing matters</a>.</p>
<h2>3. Use of space</h2><p>A good layout doesn't fill every corner — it puts the things you use most within easiest reach. A modular system offers full-extension drawers (up to 70 kg each with bott), underfloor modules, parts boxes and perforated panels, arranged by frequency of use.</p>
<h2>4. Flexibility</h2><p>Work changes. Changing plywood or welded racking usually means rebuilding it. Modules can be added, moved or replaced, and transferring them to a new van can be assessed.</p>
<h2>5. Resale value</h2><p>Extensive drilling and welding affect the body and resale value. Vehicle-specific modular systems use original mounting points wherever possible, with side and floor linings protecting the body.</p>
<h2>Summary</h2>{spec([
    ["Weight", "Thick boards, heavy", "Heavy", "Aluminium-steel, comparatively light"],
    ["Crash safety", "Hard to verify", "Hard to verify", "Crash-tested at 50 km/h fully loaded"],
    ["Use of space", "Depends on the carpenter", "Mostly shelves", "Drawers, underfloor, parts boxes, panels"],
    ["Flexibility", "Rebuild needed", "Re-welding needed", "Add or move modules"],
    ["Resale value", "Many holes", "Welding and holes", "OEM mounting points + linings"],
], ["Criterion", "Plywood", "Welded angle steel", "bott modular racking"])}
<blockquote>Bottom line: the initial price isn't everything. Factor in weight, safety, service life and reuse in a new van, and modular racking is often the lower total cost.</blockquote>'''
article(*ARTS[0], a1)

a2 = '''<p>When converting a work van, most people ask "how much will fit?" — few ask "what happens in a crash?" Yet tools and parts in the cargo area are one of the most overlooked dangers in an accident.</p>
<h2>What happens to tools in an emergency stop?</h2><p>When a vehicle stops suddenly, unsecured items keep moving forward. The faster the speed and the harder the stop, the greater the impact force — potentially many times the item's own weight. An unlocked drawer or a loose power drill can break through a bulkhead into the cab.</p>
<h2>What does a crash test verify?</h2><p>For bott vario3, independent experts run a <b>50 km/h crash test on a fully loaded vehicle</b>, simulating a serious accident, and check that:</p>
<ul class="check"><li>the racking stays mounted and doesn't break loose</li><li>drawers stay closed rather than being pulled open by inertia</li><li>cases and contents don't fly out</li></ul>
<p>bott's bolted structure and drawer locking are designed to stay intact in exactly this situation.</p>
<h2>Three questions to ask before you convert</h2>
<h3>Q1: Has this racking been crash-tested — loaded or empty?</h3><p>Empty and fully loaded tests are very different; ask about the test conditions.</p>
<h3>Q2: How is the racking fixed to the vehicle?</h3><p>Whether it uses the vehicle's own structure, and which bolts and reinforcements are used, decides whether it holds under impact.</p>
<h3>Q3: Where do heavy items go, and are they secured?</h3><p>Heavy items belong low and forward, fixed with rails, straps or load bars. Good planning includes load distribution.</p>
<blockquote>Safety isn't an accessory — it's the foundation of van racking. A crash-tested system with proper load securing is the minimum protection for drivers and colleagues.</blockquote>
<p class="note">Test conditions summarised from bott's published information; bott's technical documentation applies.</p>'''
article(*ARTS[1], a2)

a3 = '''<p>The challenge for delivery vans is that every day is different: a full load of small parcels today, a few bulky items tomorrow. Fixed shelves take up space; no shelves means chaos and lost parcels.</p>
<h2>How do folding shelves help?</h2><p>bott vario3 folding shelves mount on the side walls. Fold them down to sort small parcels by level; fold them up against the wall to free the full space for bulky goods. Gas springs and damped profiles make it a one-hand job.</p>
<h2>Four things to check</h2>
<h3>1. Depth</h3><p>bott folding shelves come in three depths. Too deep blocks the aisle, too shallow won't take common cartons — choose by parcel size.</p>
<h3>2. Levels</h3><p>Up to three levels. More levels mean finer sorting, but consider the reach to the top shelf.</p>
<h3>3. Lighting</h3><p>Early mornings, evenings and underground car parks make lighting essential — an LED strip can be integrated.</p>
<h3>4. Load securing</h3><p>Shelves have anti-slip mats and work with C-Lash / Front-Lash securing and load bars, so parcels stay put under braking.</p>
<h2>Who is it for?</h2><div class="pill-row"><span class="pill">Courier & parcel</span><span class="pill">Home delivery</span><span class="pill">Parts distribution</span><span class="pill">Florists & fresh goods</span><span class="pill">Vending replenishment</span></div>
<p style="margin-top:20px">Product details: <a href="folding-shelves.html">bott folding shelves</a></p>'''
article(*ARTS[2], a3)
