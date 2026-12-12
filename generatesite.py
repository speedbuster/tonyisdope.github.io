import datetime
import html
import itertools
import os
import urllib.parse

DOMAIN = "https://www.tonyisdope.com.ng"
TEMPLATE_PATH = "template.html"
CHUNK_SIZE = 50000

if not os.path.exists(TEMPLATE_PATH):
    print("Error: template.html not found!")
    raise SystemExit(1)

with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
    template = f.read()

standalone_pages = [
    {
        "slug": "facebook-ads-landing-page",
        "title": "Meta & Facebook Ads Agency",
        "description": "High-ROI Facebook and Instagram advertising services by TIDA Ltd.",
        "badge": "Paid Traffic Management",
        "heading": "Meta & Facebook Ads Management",
        "subheading": "Hyper-targeted campaigns built to acquire customers and scale revenue predictably.",
        "target_market": "High-Growth Brands",
        "service_name": "Meta & Facebook Ads",
        "industry_name": "Consumer & B2B Brands",
        "industry_context": "Rising CPMs and signal loss require server-side tracking, rapid creative iteration, and structured campaign consolidation.",
        "service_deliverables": "Full account restructuring, Meta Pixel + CAPI server-side tracking, weekly creative testing sprints, and ROAS optimization.",
        "industry_kpis": "Lower cost per qualified acquisition, higher thumb-stop ratios, and verified pipeline attribution.",
    },
    {
        "slug": "google-ads-landing-page",
        "title": "Google Ads & PPC Management",
        "description": "Capture high-intent search traffic with expert Google Ads management.",
        "badge": "PPC Advertising",
        "heading": "Google Ads & Search PPC Management",
        "subheading": "Capture ready-to-buy search traffic and scale high-intent customer acquisition.",
        "target_market": "B2B & Service Brands",
        "service_name": "Google Ads & Search PPC",
        "industry_name": "High-Intent Service & B2B Brands",
        "industry_context": "Wasted spend on broad keywords and unoptimized landing pages drains PPC budgets before qualified prospects ever book a call.",
        "service_deliverables": "High-intent keyword architecture, negative keyword sculpting, enhanced conversion tracking, and dedicated landing pages.",
        "industry_kpis": "Higher search impression share on buyer terms, lower CPA, and improved SQL-to-close conversion rates.",
    },
    {
        "slug": "digital-strategy-landing-page",
        "title": "Sales Funnel Architecture & Digital Strategy",
        "description": "Custom sales funnel architecture and landing page setups by TIDA Ltd.",
        "badge": "Conversion Architecture",
        "heading": "Sales Funnel Setup & Digital Strategy",
        "subheading": "High-converting sales funnels designed to turn cold clicks into predictable clients.",
        "target_market": "Enterprise Brands",
        "service_name": "Sales Funnel Architecture",
        "industry_name": "Scaling Service & Enterprise Brands",
        "industry_context": "Sending paid traffic to generic homepages leaks up to 80% of potential pipeline.",
        "service_deliverables": "End-to-end funnel wireframing, custom landing page builds, pre-qualification forms, and automated CRM follow-ups.",
        "industry_kpis": "Higher landing page opt-in rates, shorter sales cycles, and predictable cost-per-booked-call.",
    },
    {
        "slug": "digital-marketing-agency-port-harcourt",
        "title": "Digital Marketing Agency in Port Harcourt",
        "description": "Top-tier performance marketing and lead generation agency headquartered in Port Harcourt, Nigeria.",
        "badge": "Port Harcourt Headquarters",
        "heading": "Digital Marketing Agency in Port Harcourt",
        "subheading": "Driving explosive growth, customer acquisition, and high-ROI ad funnels for brands in Port Harcourt and across Nigeria.",
        "target_market": "Port Harcourt & Rivers State",
        "service_name": "Full-Funnel Performance Marketing",
        "industry_name": "Port Harcourt & Rivers State Businesses",
        "industry_context": "From oil and gas contractors to healthcare clinics and retail brands in GRA and Trans-Amadi, local market dominance requires measurable digital acquisition.",
        "service_deliverables": "Localized Meta & Google Ads, WhatsApp closing funnels, Google Business optimization, and automated lead tracking.",
        "industry_kpis": "Verified local lead volume, lower customer acquisition cost, and measurable revenue growth.",
    },
    {
        "slug": "digital-marketing-agency-lagos",
        "title": "Digital Marketing Agency in Lagos",
        "description": "Leading growth marketing and performance agency scaling brands across Lagos, Nigeria.",
        "badge": "Lagos Hub",
        "heading": "Digital Marketing Agency in Lagos",
        "subheading": "Enterprise performance marketing, Meta ads, and custom sales funnels built for scaling Lagos businesses.",
        "target_market": "Lagos & Victoria Island",
        "service_name": "Enterprise Performance Marketing",
        "industry_name": "Lagos Commercial & Tech Enterprises",
        "industry_context": "Competing in Lagos's high-density commercial hubs requires sharp positioning, fast creative testing, and automated lead qualification.",
        "service_deliverables": "Multi-channel paid acquisition across Meta, Google, and TikTok paired with conversion-engineered landing pages.",
        "industry_kpis": "Scalable customer acquisition cost, higher qualified pipeline velocity, and transparent attribution.",
    },
]

services = [
    {"name": "Meta Ads Management", "slug": "meta-ads-agency", "heading": "Meta Ads Agency", "deliverables": "Full-funnel Facebook & Instagram campaign architecture, server-side CAPI tracking, and weekly creative testing sprints."},
    {"name": "Google PPC Agency", "slug": "google-ppc-agency", "heading": "Google PPC Agency", "deliverables": "High-intent Search and Performance Max campaigns, negative keyword sculpting, and conversion-focused landing pages."},
    {"name": "Sales Funnel Architecture", "slug": "sales-funnel-architects", "heading": "Sales Funnel Architecture", "deliverables": "End-to-end click-to-close funnel engineering, pre-qualification forms, and automated pipeline routing."},
    {"name": "B2B Lead Generation", "slug": "b2b-lead-generation", "heading": "B2B Lead Generation Agency", "deliverables": "Account-targeted paid acquisition, decision-maker lead capture funnels, and CRM qualification workflows."},
    {"name": "E-Commerce Scaling", "slug": "ecommerce-scaling", "heading": "E-Commerce Scaling Agency", "deliverables": "Catalog feed optimization, dynamic retargeting, high-converting product landers, and blended MER scaling."},
    {"name": "Conversion Rate Optimization", "slug": "cro-agency", "heading": "CRO & Funnel Optimization", "deliverables": "Funnel bottleneck audits, A/B landing page split testing, checkout friction removal, and offer positioning."},
    {"name": "Meta CAPI Setup", "slug": "meta-capi-tracking", "heading": "Server-Side Meta CAPI Tracking", "deliverables": "First-party server-side event deduplication, Event Match Quality optimization, and resilient conversion reporting."},
    {"name": "Local SEO Optimization", "slug": "local-seo-agency", "heading": "Local SEO Optimization", "deliverables": "Local search entity structuring, service-area landing architecture, and high-intent regional visibility."},
    {"name": "Instagram & TikTok Ads", "slug": "social-ads-agency", "heading": "Instagram & TikTok Ad Agency", "deliverables": "Short-form direct-response video creative frameworks, hook testing, and social-to-WhatsApp conversion funnels."},
    {"name": "Agency White-Label Services", "slug": "white-label-agency", "heading": "White-Label Agency Services", "deliverables": "Dedicated media buying pods, funnel builds, and white-label reporting dashboards for partner agencies."},
    {"name": "Multi-Channel Attribution", "slug": "attribution-tracking", "heading": "Multi-Channel Attribution Setup", "deliverables": "Cross-platform UTM governance, server-side tracking, and CRM revenue-to-ad-spend reconciliation."},
    {"name": "Programmatic Display Ads", "slug": "programmatic-display", "heading": "Programmatic Display Agency", "deliverables": "Contextual audience targeting, sequential retargeting, and brand-safe programmatic media placements."},
    {"name": "CRM Automation Workflows", "slug": "crm-automation", "heading": "CRM Automation & Lead Nurturing", "deliverables": "Automated lead scoring, instant WhatsApp/email speed-to-lead triggers, and pipeline stage automation."},
    {"name": "Performance Creative Testing", "slug": "creative-testing", "heading": "Performance Creative Testing", "deliverables": "Modular ad hook variations, direct-response scriptwriting, and data-backed creative iteration."},
    {"name": "WhatsApp Marketing Funnels", "slug": "whatsapp-marketing", "heading": "WhatsApp Sales Funnel Agency", "deliverables": "Click-to-WhatsApp ad campaigns, automated lead qualification flows, and high-velocity chat closing systems."},
    {"name": "Enterprise GA4 & GTM Setup", "slug": "ga4-gtm-analytics", "heading": "Enterprise GA4 & GTM Analytics", "deliverables": "Custom Google Tag Manager containers, server-side tagging, and clean GA4 funnel event tracking."},
    {"name": "SaaS Growth Marketing", "slug": "saas-growth-marketing", "heading": "SaaS Growth Marketing Agency", "deliverables": "Trial and demo acquisition campaigns, onboarding funnel optimization, and pipeline CAC reduction."},
    {"name": "Fintech User Acquisition", "slug": "fintech-user-acquisition", "heading": "Fintech User Acquisition Agency", "deliverables": "Compliant paid user acquisition, KYC drop-off reduction funnels, and active-user retention campaigns."},
    {"name": "Real Estate Digital Marketing", "slug": "real-estate-marketing", "heading": "Real Estate Digital Marketing", "deliverables": "Investor and buyer lead funnels, virtual inspection booking systems, and high-net-worth targeting."},
    {"name": "Oil & Gas B2B Marketing", "slug": "oil-gas-marketing", "heading": "Oil & Gas B2B Marketing Agency", "deliverables": "Technical capability positioning, procurement decision-maker targeting, and B2B RFQ generation funnels."},
    {"name": "AI Lead Qualification", "slug": "ai-lead-qualification", "heading": "AI Lead Qualification & Chatbot Agency", "deliverables": "Automated 24/7 lead screening assistants, instant calendar booking, and CRM enrichment workflows."},
    {"name": "LinkedIn B2B Advertising", "slug": "linkedin-ads-agency", "heading": "LinkedIn B2B Advertising Agency", "deliverables": "Job-title and company-size account targeting, thought-leader ads, and executive demo funnels."},
    {"name": "YouTube Video Funnels", "slug": "youtube-video-funnels", "heading": "YouTube Video Ads & Funnel Agency", "deliverables": "In-stream direct-response video funnels, intent-based audience layering, and VSL conversion pages."},
    {"name": "Email Marketing Automation", "slug": "email-automation-agency", "heading": "Klaviyo & ActiveCampaign Agency", "deliverables": "Lifecycle retention flows, abandoned-funnel recovery sequences, and segmented revenue campaigns."},
    {"name": "High-Ticket Closing Funnels", "slug": "high-ticket-funnels", "heading": "High-Ticket Sales Funnel Agency", "deliverables": "Application-based VSL funnels, pre-call indoctrination sequences, and qualified calendar booking systems."},
    {"name": "Programmatic SEO Agency", "slug": "programmatic-seo-agency", "heading": "Programmatic SEO & Content Scale", "deliverables": "Structured landing page matrices, schema automation, and internal hub-and-spoke crawl architecture."},
    {"name": "Influencer Whitelisting Ads", "slug": "influencer-whitelisting", "heading": "Creator Whitelisting & Spark Ads", "deliverables": "Creator handle ad permissions, UGC performance editing, and paid amplification of top organic assets."},
    {"name": "App Install Campaigns", "slug": "app-install-agency", "heading": "Mobile App Install & UA Agency", "deliverables": "SKAdNetwork/MMP event optimization, cost-per-install reduction, and in-app activation campaigns."},
    {"name": "B2B Demand Generation", "slug": "demand-generation-agency", "heading": "B2B Demand Generation Agency", "deliverables": "Full-funnel category education, retargeting ecosystems, and high-intent inbound pipeline capture."},
    {"name": "Full-Funnel Media Buying", "slug": "full-funnel-media-buying", "heading": "Full-Funnel Media Buying Agency", "deliverables": "Integrated top-, middle-, and bottom-of-funnel media allocation across Meta, Google, TikTok, and YouTube."},
]

industries = [
    {"name": "Luxury Real Estate", "slug": "real-estate", "heading": "Luxury Real Estate & PropTech", "context": "High-value property buyers require trust, transparent ROI projections, and frictionless private viewing funnels rather than generic lead forms.", "kpis": "Qualified investor inquiries, booked site inspections, and lower cost per verified property buyer."},
    {"name": "Upstream Oil & Gas", "slug": "oil-and-gas", "heading": "Upstream Oil & Gas & Energy Services", "context": "Energy operators and EPC contractors evaluate vendors on technical compliance, safety track records, and rapid procurement responsiveness.", "kpis": "Verified vendor pre-qualification inquiries, B2B tender invitations, and enterprise contract pipeline."},
    {"name": "Fintech & Neobanks", "slug": "fintech", "heading": "Fintech, Neobanks & Payment Gateways", "context": "Fintech growth depends on lowering customer acquisition cost while driving completed KYC verifications and funded first transactions.", "kpis": "Cost per funded account, KYC completion rate, and 30-day active user retention."},
    {"name": "B2B SaaS & Tech Startups", "slug": "saas", "heading": "B2B SaaS & Cloud Software", "context": "Scaling recurring software revenue demands predictable demo bookings from decision-makers with clear pain-point alignment.", "kpis": "Cost per sales-qualified demo, trial-to-paid conversion rate, and LTV:CAC ratio."},
    {"name": "Global Logistics & Shipping", "slug": "logistics", "heading": "Global Logistics & Maritime Freight", "context": "Commercial shippers and supply chain managers prioritize transit reliability, customs speed, and instant freight quote workflows.", "kpis": "Commercial freight quote requests, recurring corporate shipping accounts, and lower cost per B2B lead."},
    {"name": "Renewable Energy & Solar", "slug": "renewable-energy", "heading": "Renewable Energy & Clean Tech", "context": "Commercial and residential solar buyers compare payback periods, system capacity, and installation warranties before committing.", "kpis": "Qualified energy audit bookings, commercial installation proposals, and lower acquisition cost."},
    {"name": "E-Commerce & D2C Brands", "slug": "ecommerce", "heading": "High-Growth E-Commerce & D2C Brands", "context": "Profitable e-commerce scaling requires balancing front-end acquisition efficiency with high average order values and repeat purchases.", "kpis": "Marketing Efficiency Ratio (MER), Contribution Margin, and 60-day repeat customer rate."},
    {"name": "Healthcare & MedTech", "slug": "healthcare", "heading": "Private Healthcare & MedTech Clinics", "context": "Patients and medical procurement teams look for clinical credibility, clear specialist access, and fast appointment scheduling.", "kpis": "Confirmed patient consultations, diagnostic bookings, and patient acquisition cost."},
    {"name": "Mining & Natural Resources", "slug": "mining", "heading": "Mining, Minerals & Heavy Industry", "context": "Industrial buyers and resource operators require direct B2B visibility for equipment supply, off-take agreements, and field services.", "kpis": "Qualified industrial RFQs, enterprise supplier contracts, and pipeline value generated."},
    {"name": "Enterprise B2B Consulting", "slug": "consulting", "heading": "Enterprise B2B Consulting & Advisory", "context": "High-ticket advisory firms win clients through authority positioning, diagnostic frameworks, and pre-qualified executive consultations.", "kpis": "Booked executive strategy calls, proposal close rate, and client retainer value."},
    {"name": "Legal & Corporate Services", "slug": "legal-services", "heading": "Corporate Law Firms & Legal Advisory", "context": "Corporate and commercial legal clients search with urgent, high-intent needs that reward authoritative positioning and fast intake.", "kpis": "Qualified corporate retainer inquiries, consultation show-up rate, and cost per retained client."},
    {"name": "EdTech & Online Academies", "slug": "edtech", "heading": "EdTech Platforms & E-Learning Academies", "context": "Enrolling students at scale requires persuasive curriculum positioning, webinar or VSL funnels, and automated enrollment follow-ups.", "kpis": "Cost per enrolled student, webinar-to-enrollment conversion rate, and cohort revenue."},
    {"name": "AgriTech & Agribusiness", "slug": "agritech", "heading": "AgriTech & Commercial Agribusiness", "context": "Commercial farms, input distributors, and commodity buyers respond to measurable yield improvements and reliable supply logistics.", "kpis": "Commercial distributor signups, bulk off-take leads, and B2B customer acquisition cost."},
    {"name": "Hospitality & Luxury Hotels", "slug": "hospitality", "heading": "Luxury Hospitality & Resort Chains", "context": "Direct bookings outperform third-party OTAs when supported by high-converting seasonal offers and targeted traveler campaigns.", "kpis": "Direct room-night bookings, corporate event inquiries, and return on ad spend."},
    {"name": "Cybersecurity & IT Infrastructure", "slug": "cybersecurity", "heading": "Enterprise Cybersecurity & Managed IT", "context": "CISOs and IT directors require technical proof, risk-assessment lead magnets, and enterprise-grade trust signals.", "kpis": "Qualified security assessment requests, enterprise POCs, and pipeline velocity."},
    {"name": "Automotive & Fleet Management", "slug": "automotive", "heading": "Commercial Automotive & Fleet Logistics", "context": "Dealerships and commercial fleet operators scale fastest with inventory-synced ads and instant test-drive or fleet quote funnels.", "kpis": "Booked showroom appointments, commercial fleet contracts, and cost per qualified buyer."},
    {"name": "Venture Capital & Private Equity", "slug": "venture-capital", "heading": "Venture Capital & Private Equity Portfolios", "context": "Funds and portfolio companies need repeatable customer acquisition playbooks to hit Series A/B growth milestones efficiently.", "kpis": "Portfolio CAC payback period, net dollar retention, and qualified deal-flow volume."},
    {"name": "Marine & Offshore Engineering", "slug": "marine-engineering", "heading": "Marine & Offshore Engineering Contractors", "context": "Offshore support and marine engineering firms win contracts by reaching project managers and procurement leads ahead of tender windows.", "kpis": "Qualified marine service inquiries, vessel/equipment charter leads, and B2B pipeline."},
    {"name": "Biotech & Pharmaceutical", "slug": "biotech", "heading": "Biotech Laboratories & Pharma Distributors", "context": "Medical distributors and laboratory networks require compliant B2B outreach and streamlined wholesale ordering pipelines.", "kpis": "Verified distributor accounts, wholesale order inquiries, and partner acquisition cost."},
    {"name": "Commercial Aviation & Aerospace", "slug": "aviation", "heading": "Commercial Aviation & Aerospace Services", "context": "Charter operators, MRO providers, and aviation suppliers capture high-value contracts through targeted executive and procurement funnels.", "kpis": "Private charter bookings, MRO service RFQs, and enterprise contract value."},
]

base_cities = [
    ("Port Harcourt", "ph"), ("Lagos", "lagos"), ("Abuja", "abuja"), ("London", "london"),
    ("New York", "ny"), ("Toronto", "toronto"), ("Dubai", "dubai"), ("Johannesburg", "joburg"),
    ("Nairobi", "nairobi"), ("Accra", "accra"), ("Singapore", "singapore"), ("Sydney", "sydney"),
    ("Berlin", "berlin"), ("Paris", "paris"), ("Tokyo", "tokyo"), ("Hong Kong", "hk"),
    ("Houston", "houston"), ("Atlanta", "atlanta"), ("Chicago", "chicago"), ("Montreal", "montreal"),
]
districts = [
    "Central", "North", "South", "East", "West", "Downtown", "Metro", "Industrial",
    "Tech Hub", "Financial District", "Commercial Zone", "Harbor", "Bay", "Heights",
    "Valley", "Plaza", "Airport Hub", "Energy Zone", "Free Zone", "Suburbs",
    "Phase 1", "Phase 2", "GRA", "Expressway", "Boulevard", "Waterfront",
    "Innovation Hub", "Export Zone", "Terminal", "Cove",
]

locations = []
for city, slug_prefix in base_cities:
    for d in districts:
        locations.append({
            "name": f"{d} {city}",
            "slug": f"{slug_prefix}-{d.lower().replace(' ', '-')}",
            "market": f"{d} {city}",
            "city": city,
        })
locations = locations[:500]

def build_faq_html(service_name, industry_name, market_name):
    faqs = [
        (
            f"How does {service_name} help {industry_name} companies in {market_name}?",
            f"We build targeted acquisition campaigns and custom conversion funnels tailored to buyer intent in {market_name}, turning ad spend into qualified {industry_name} pipeline."
        ),
        (
            f"How quickly can TIDA Ltd launch a {service_name} funnel for our {market_name} team?",
            f"Most {industry_name} tracking, funnel architecture, and initial campaign builds go live within 7 to 14 business days following onboarding."
        ),
        (
            f"How do you measure ROI for {industry_name} campaigns in {market_name}?",
            f"We connect server-side conversion tracking directly to your CRM or WhatsApp sales pipeline so every lead and closed deal in {market_name} is traced back to campaign spend."
        ),
    ]
    cards = []
    for q, a in faqs:
        cards.append(
            f'<div class="service-card">'
            f'<h3>{html.escape(q)}</h3>'
            f'<p>{html.escape(a)}</p>'
            f'</div>'
        )
    return "\n                ".join(cards)

def build_related_links(s_idx, l_idx, i_idx):
    links = [
        '<a href="services.html">All Digital Marketing Services</a>',
        '<a href="facebook-ads-landing-page.html">Meta &amp; Facebook Ads</a>',
        '<a href="google-ads-landing-page.html">Google Ads &amp; PPC</a>',
        '<a href="digital-strategy-landing-page.html">Sales Funnel Architecture</a>',
    ]
    # Add 3 neighboring programmatic links for crawl connectivity
    next_s = services[(s_idx + 1) % len(services)]
    next_i = industries[(i_idx + 1) % len(industries)]
    next_l = locations[(l_idx + 1) % len(locations)]
    curr_s = services[s_idx]
    curr_i = industries[i_idx]
    curr_l = locations[l_idx]

    links.append(f'<a href="{next_s["slug"]}-{curr_i["slug"]}-{curr_l["slug"]}.html">{html.escape(next_s["name"])} for {html.escape(curr_i["name"])} in {html.escape(curr_l["name"])}</a>')
    links.append(f'<a href="{curr_s["slug"]}-{next_i["slug"]}-{curr_l["slug"]}.html">{html.escape(curr_s["name"])} for {html.escape(next_i["name"])} in {html.escape(curr_l["name"])}</a>')
    links.append(f'<a href="{curr_s["slug"]}-{curr_i["slug"]}-{next_l["slug"]}.html">{html.escape(curr_s["name"])} for {html.escape(curr_i["name"])} in {html.escape(next_l["name"])}</a>')
    return " &bull; ".join(links)

def render_page(data):
    out = template
    replacements = {
        "{{TITLE}}": data["title"],
        "{{DESCRIPTION}}": data["description"],
        "{{SLUG}}": data["slug"],
        "{{BADGE}}": data["badge"],
        "{{HEADING}}": data["heading"],
        "{{SUBHEADING}}": data["subheading"],
        "{{TARGET_MARKET}}": data["target_market"],
        "{{SERVICE_NAME}}": data["service_name"],
        "{{INDUSTRY_NAME}}": data["industry_name"],
        "{{INDUSTRY_CONTEXT}}": data["industry_context"],
        "{{SERVICE_DELIVERABLES}}": data["service_deliverables"],
        "{{INDUSTRY_KPIS}}": data["industry_kpis"],
        "{{FAQ_BLOCK}}": data["faq_block"],
        "{{RELATED_LINKS}}": data["related_links"],
        "{{ENCODE_TITLE}}": urllib.parse.quote(data["heading"]),
    }
    for key, val in replacements.items():
        out = out.replace(key, val)
    return out

print("Generating upgraded standalone pages...")
for page in standalone_pages:
    page_data = dict(page)
    page_data["faq_block"] = build_faq_html(page["service_name"], page["industry_name"], page["target_market"])
    page_data["related_links"] = (
        '<a href="services.html">All Services</a> &bull; '
        '<a href="case-studies.html">Client Case Studies</a> &bull; '
        '<a href="digital-marketing-agency-port-harcourt.html">Port Harcourt Agency</a> &bull; '
        '<a href="digital-marketing-agency-lagos.html">Lagos Agency</a>'
    )
    with open(f"{page['slug']}.html", "w", encoding="utf-8") as f:
        f.write(render_page(page_data))

total_pages = len(services) * len(locations) * len(industries)
print(f"Generating {total_pages:,} upgraded programmatic pages...")

programmatic_slugs = []
count = 0
for (s_idx, s), (l_idx, l), (i_idx, i) in itertools.product(
    enumerate(services), enumerate(locations), enumerate(industries)
):
    slug = f"{s['slug']}-{i['slug']}-{l['slug']}"
    heading = f"{s['heading']} for {i['name']} in {l['name']}"
    page_data = {
        "slug": slug,
        "title": f"{s['name']} for {i['name']} in {l['name']}",
        "description": f"Drive verified revenue and scale customer acquisition for {i['name']} brands in {l['name']} with expert {s['name']} by TIDA Ltd.",
        "badge": i["heading"],
        "heading": heading,
        "subheading": f"Scale your {i['name']} operations across {l['name']} with enterprise-grade ad architectures and automated sales funnels built by TIDA Ltd.",
        "target_market": l["market"],
        "service_name": s["name"],
        "industry_name": i["name"],
        "industry_context": i["context"],
        "service_deliverables": s["deliverables"],
        "industry_kpis": i["kpis"],
        "faq_block": build_faq_html(s["name"], i["name"], l["name"]),
        "related_links": build_related_links(s_idx, l_idx, i_idx),
    }
    with open(f"{slug}.html", "w", encoding="utf-8") as f:
        f.write(render_page(page_data))
    programmatic_slugs.append(slug)
    count += 1
    if count % 50000 == 0:
        print(f"  Written {count:,} / {total_pages:,} pages...")

# Build clean sitemaps with unified www domain and real ISO timestamps
now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
sitemap_files = []

static_core_slugs = [
    "index", "about", "contact", "blog", "services", "courses", "case-studies",
    "salesandmarketingclinicpremium", "instagram-ads-landing-page",
    "landingpagedesign-landing-page", "facebook-ads-mastery",
    "case-study-1", "case-study-2", "case-study-3",
    "case-study-4", "case-study-5", "case-study-6",
] + [p["slug"] for p in standalone_pages]

existing_core = [s for s in static_core_slugs if os.path.exists(f"{s}.html")]
core_xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for slug in existing_core:
    loc = f"{DOMAIN}/" if slug == "index" else f"{DOMAIN}/{slug}.html"
    prio = "1.0" if slug == "index" else "0.8"
    mtime = datetime.datetime.fromtimestamp(os.path.getmtime(f"{slug}.html"), tz=datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    core_xml.append(
        f"  <url>\n"
        f"    <loc>{loc}</loc>\n"
        f"    <lastmod>{mtime}</lastmod>\n"
        f"    <changefreq>weekly</changefreq>\n"
        f"    <priority>{prio}</priority>\n"
        f"  </url>"
    )
core_xml.append("</urlset>")
with open("sitemap-core.xml", "w", encoding="utf-8") as f:
    f.write("\n".join(core_xml))
sitemap_files.append("sitemap-core.xml")

for idx in range(0, len(programmatic_slugs), CHUNK_SIZE):
    chunk = programmatic_slugs[idx : idx + CHUNK_SIZE]
    fname = f"sitemap-pages-{idx // CHUNK_SIZE + 1}.xml"
    sm_xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for slug in chunk:
        sm_xml.append(
            f"  <url>\n"
            f"    <loc>{DOMAIN}/{slug}.html</loc>\n"
            f"    <lastmod>{now_iso}</lastmod>\n"
            f"    <changefreq>monthly</changefreq>\n"
            f"    <priority>0.6</priority>\n"
            f"  </url>"
        )
    sm_xml.append("</urlset>")
    with open(fname, "w", encoding="utf-8") as f:
        f.write("\n".join(sm_xml))
    sitemap_files.append(fname)

index_xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for sf in sitemap_files:
    index_xml.append(
        f"  <sitemap>\n"
        f"    <loc>{DOMAIN}/{sf}</loc>\n"
        f"    <lastmod>{now_iso}</lastmod>\n"
        f"  </sitemap>"
    )
index_xml.append("</sitemapindex>")
with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write("\n".join(index_xml))

print(f"All done! Core URLs: {len(existing_core)} | Programmatic URLs: {len(programmatic_slugs):,} | Total Sitemaps: {len(sitemap_files)}")