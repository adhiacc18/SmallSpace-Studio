# SmallSpace Studio - static site builder. Edit CONFIG, run: python build.py  (output goes to ./site)
import os, urllib.parse as up
SITE_NAME = "SmallSpace Studio"
SITE_URL = "https://smallspacestudio.pages.dev"  # update after deploy / custom domain
AMAZON_TAG = ""                                   # Amazon Associates tag, once approved
CONTACT_EMAIL = "hello@example.com"               # replace with your real contact email
PIN_VERIFY = ""                                   # Pinterest domain-claim code (meta tag)
OUT = "site"

CSS = """:root{--paper:#f5f7f4;--ink:#17252a;--pine:#2f5d50;--gold:#f2b134;--line:#cfd8d3;--mute:#52635d}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font:1.08rem/1.7 Newsreader,Georgia,serif}
h1,h2,h3,.brand,nav,.btn{font-family:'Bricolage Grotesque','Trebuchet MS',sans-serif}
a{color:var(--pine)}a:focus-visible,svg a:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
header{display:flex;flex-wrap:wrap;gap:.6rem 1.6rem;align-items:center;justify-content:space-between;padding:1rem 1.2rem;border-bottom:1px solid var(--line)}
.brand{font-weight:800;font-size:1.25rem;color:var(--ink);text-decoration:none}
nav a{margin-right:1.1rem;text-decoration:none;color:var(--ink);font-weight:500}nav a:hover{text-decoration:underline}
main{max-width:46rem;margin:0 auto;padding:2rem 1.2rem 3rem}
.wide{max-width:64rem}
h1{font-size:clamp(2rem,6vw,3.4rem);line-height:1.08;margin:.2em 0 .4em;letter-spacing:-.02em}
h2{font-size:1.5rem;margin:2em 0 .4em}h3{margin:1.6em 0 .2em;font-size:1.2rem}
.hero{display:grid;gap:2rem;align-items:center}@media(min-width:800px){.hero{grid-template-columns:1fr 1fr}}
.lede{color:var(--mute);font-size:1.2rem;max-width:30rem}
svg.plan{width:100%;height:auto;max-width:420px}
.plan .wall{fill:#fff;stroke:var(--ink);stroke-width:4}.plan .z{fill:transparent;stroke:var(--ink);stroke-width:1.5;stroke-dasharray:5 4}
.plan a:hover .z,.plan a:focus .z{fill:var(--gold);stroke-dasharray:0}
.plan text{font:600 14px 'Bricolage Grotesque',sans-serif;fill:var(--ink)}.plan .m{fill:var(--mute);font-weight:400}
.guides{list-style:none;padding:0;margin:1rem 0}.guides li{border-top:1px solid var(--line);padding:1rem 0}
.guides li:last-child{border-bottom:1px solid var(--line)}.guides a{font:700 1.3rem 'Bricolage Grotesque',sans-serif;color:var(--ink)}
.guides p{margin:.2rem 0 0;color:var(--mute)}
.note{background:#fff;border-left:4px solid var(--gold);padding:.7rem 1rem;font-size:.95rem;color:var(--mute)}
.item{border-top:1px solid var(--line);padding-bottom:.4rem}.item h3{margin-top:1rem}
.btn{display:inline-block;margin:.2rem 0 .8rem;padding:.35rem .9rem;border:2px solid var(--pine);border-radius:3px;color:var(--pine);text-decoration:none;font-weight:600;font-size:.95rem}
.btn:hover{background:var(--pine);color:#fff}
footer{border-top:1px solid var(--line);padding:1.5rem 1.2rem;font-size:.92rem;color:var(--mute);text-align:center}
footer a{margin:0 .5rem;color:var(--mute)}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}"""

def shop(q):
    u = "https://www.amazon.com/s?k=" + up.quote_plus(q)
    if AMAZON_TAG: u += "&tag=" + AMAZON_TAG
    return f'<a class="btn" href="{u}" target="_blank" rel="sponsored nofollow noopener">Browse options on Amazon</a>'

def page(path, title, desc, body, wide=False, kind="article"):
    full = title if path == "index.html" else f"{title} | {SITE_NAME}"
    url = f"{SITE_URL}/" + ("" if path == "index.html" else path)
    pv = f'<meta name="p:domain_verify" content="{PIN_VERIFY}">' if PIN_VERIFY else ""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{full}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:site_name" content="{SITE_NAME}"><meta property="og:title" content="{full}"><meta property="og:description" content="{desc}"><meta property="og:type" content="{kind}"><meta property="og:url" content="{url}">{pv}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;700;800&family=Newsreader:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css"></head><body>
<header><a class="brand" href="/">{SITE_NAME}</a><nav><a href="/small-kitchen-storage-ideas.html">Kitchen</a><a href="/renter-friendly-storage-ideas.html">Renters</a><a href="/small-bedroom-organization-ideas.html">Bedroom</a><a href="/about.html">About</a></nav></header>
<main{' class="wide"' if wide else ''}>{body}</main>
<footer><p>Some links on this site are affiliate links; we may earn a commission at no extra cost to you.</p>
<p><a href="/about.html">About</a><a href="/affiliate-disclosure.html">Affiliate disclosure</a><a href="/privacy.html">Privacy</a><a href="/contact.html">Contact</a></p>
<p>&copy; {SITE_NAME}</p></footer></body></html>"""

POSTS = [
 dict(slug="small-kitchen-storage-ideas", title="15 Small Kitchen Storage Ideas",
  desc="Practical small kitchen storage ideas for cabinets, pantry, counters and drawers, from shelf risers to rails and rolling carts.",
  intro="A small kitchen runs out of room in the same three places: cabinets, counters and drawers. These ideas add storage without a remodel. Start with the one that fixes your biggest annoyance.",
  items=[("Add shelf risers in deep cabinets","A second level inside a deep cabinet stops plates and bowls from stacking into one heavy pile.","cabinet shelf risers"),
   ("Use the back of the door","An over-the-door rack holds foils, wraps, spices and cleaning supplies on a door that is otherwise wasted.","over the door pantry organizer"),
   ("Hang knives on a magnetic strip","It frees a drawer and keeps knives within reach on a bare wall.","magnetic knife strip"),
   ("Mount a rail with hooks","Mugs, ladles and small pans hang on a rail instead of taking drawer and counter space.","kitchen rail with hooks"),
   ("Switch to clear stackable containers","Same-shape containers stack tightly and show at a glance what is running low.","clear stackable pantry containers"),
   ("Put a lazy Susan in corners","Spin to reach the back of a corner cabinet or fridge shelf so nothing gets lost there.","lazy susan organizer"),
   ("Divide your drawers","Give each utensil its own lane and the drawer holds more and stays tidy.","adjustable drawer dividers"),
   ("Hang baskets under shelves","Clip-on baskets use the dead space under an existing shelf for lightweight items.","under shelf basket"),
   ("Step your spices","A tiered rack lets you see every jar without lifting the front row.","tiered spice rack"),
   ("Roll in a slim cart","A narrow cart fills a gap beside the fridge and moves away when you need the room.","slim rolling kitchen cart"),
   ("Stand your lids upright","A lid rack keeps lids sorted and out of the cabinet pile-up.","pot lid organizer rack"),
   ("Group the fridge in bins","Clear bins let you pull out a whole category, like snacks or sauces, in one move.","fridge organizer bins"),
   ("Go up with a shelf","A shelf above a door or window holds things you use rarely, out of the way.","floating shelves"),
   ("Organize under the sink","A two-tier organizer works around the pipes and makes cleaning supplies easy to reach.","under sink organizer"),
   ("Keep only daily items on the counter","If you do not use it every day, give it a home behind a door. Clear counters make a small kitchen feel larger.",None)],
  outro="Pick two or three ideas, measure your space first, and add more as you find what you actually need."),
 dict(slug="renter-friendly-storage-ideas", title="10 Renter-Friendly Storage Ideas (No Drilling)",
  desc="Damage-free storage ideas for rented homes: adhesive hooks, tension rods, freestanding shelves and more, with no drilling.",
  intro="Renting does not mean living with clutter. These ideas add storage without drilling into walls. Check your lease first, and test any adhesive on a hidden spot.",
  items=[("Use adhesive hooks","Hooks with a stated weight rating hold keys, towels and light bags without a single hole.","adhesive wall hooks heavy duty"),
   ("Add tension rods","Fit one inside a cabinet to make a shelf or divider, or across a nook to hang items.","tension rod"),
   ("Hang an over-the-door organizer","It adds pockets or shelves for shoes, cleaning supplies or pantry items and leaves no marks.","over the door organizer"),
   ("Choose freestanding shelving","Standalone units need no wall mounting. Secure tall ones following the maker's instructions.","freestanding shelving unit"),
   ("Try removable adhesive shelves","They suit smooth surfaces such as tile. Always check the weight limit.","adhesive shelf no drill"),
   ("Roll in a storage cart","A cart gives you movable shelves for the kitchen, bathroom or bedroom.","rolling storage cart"),
   ("Use the space under the bed","Flat bins slide under the bed for off-season clothes, bedding and shoes.","under bed storage bins"),
   ("Tidy the entrance","A slim shoe rack or a bench with storage keeps the front door area clear.","slim shoe rack"),
   ("Hang a shower caddy without tiles","Hang it from the showerhead or a tension pole instead of fixing it to the wall.","shower caddy no drilling"),
   ("Check your lease and test first","Rules on adhesives and nails vary. Ask your landlord if unsure, and test on a hidden spot before you commit.",None)],
  outro="Take everything with you when you move, and the wall is exactly as you found it."),
 dict(slug="small-bedroom-organization-ideas", title="10 Small Bedroom Organization Ideas",
  desc="Small bedroom organization ideas that add storage under the bed, in the closet and on the walls without crowding the room.",
  intro="In a small bedroom the bed takes most of the floor, so storage has to come from under, above and behind things. These ideas do that without crowding the room.",
  items=[("Store under the bed","Wheeled or flat bins hold clothes, bedding and shoes in space you already have.","under bed storage containers with wheels"),
   ("Raise the bed","Bed risers add a few inches of clearance for bigger bins. Check the weight rating.","bed risers"),
   ("Hang closet shelves","Hanging shelves turn one rail into extra shelf space for sweaters and folded items.","hanging closet organizer shelves"),
   ("Swap in slim hangers","Thin, non-slip hangers free up inches on a crowded closet rail.","slim velvet hangers"),
   ("Use hooks on the door","Over-the-door hooks hold the bag, robe and tomorrow's outfit.","over the door hooks"),
   ("Mount shelves above the bed or desk","Wall shelves use vertical space for books and baskets and keep the floor clear.","floating wall shelves"),
   ("Choose furniture that stores","A storage ottoman or bench at the foot of the bed holds spare bedding.","storage ottoman"),
   ("Divide dresser drawers","Dividers keep small items separate so a drawer holds more.","dresser drawer organizer"),
   ("Pick a nightstand with a drawer","One drawer keeps chargers and small items off the surface.","nightstand with drawer"),
   ("Rotate seasonal clothes","Pack off-season clothes into vacuum bags or bins to free the closet for what you wear now.","vacuum storage bags")],
  outro="Start with the closet and under-bed space; they usually give the biggest gain for the least money.")]

def post_html(p):
    items = "".join(f'<div class="item"><h3>{i+1}. {h}</h3><p>{t}</p>{shop(q) if q else ""}</div>' for i,(h,t,q) in enumerate(p["items"]))
    body = f'<h1>{p["title"]}</h1><p class="lede">{p["intro"]}</p><p class="note">This post contains affiliate links. See our <a href="/affiliate-disclosure.html">disclosure</a>.</p>{items}<h2>Where to start</h2><p>{p["outro"]}</p><p><a href="/">More small-space guides</a></p>'
    return page(p["slug"]+".html", p["title"], p["desc"], body)

def write(path, content):
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, path), "w", encoding="utf-8").write(content)

PLAN = """<svg class="plan" viewBox="0 0 360 290" role="img" aria-label="Floor plan of a small studio with links to the kitchen, bedroom and renter guides"><rect class="wall" x="6" y="6" width="348" height="278"/>
<a href="/small-kitchen-storage-ideas.html"><rect class="z" x="20" y="20" width="150" height="120"/><text x="34" y="86">Kitchen ideas</text></a>
<a href="/small-bedroom-organization-ideas.html"><rect class="z" x="190" y="20" width="150" height="160"/><text x="204" y="106">Bedroom ideas</text></a>
<a href="/renter-friendly-storage-ideas.html"><rect class="z" x="20" y="156" width="150" height="114"/><text x="34" y="218">Renter hacks</text></a>
<rect x="190" y="196" width="150" height="74" fill="none" stroke="#cfd8d3" stroke-width="1.5"/><text class="m" x="204" y="238">Bathroom, coming soon</text></svg>"""

home = f"""<div class="hero"><div><h1>Smart storage for small homes</h1><p class="lede">Practical, budget-friendly ideas for small apartments, studios and rentals. Pick a room on the plan, or choose a guide below.</p></div>{PLAN}</div>
<h2>Guides</h2><ul class="guides">""" + "".join(f'<li><a href="/{p["slug"]}.html">{p["title"]}</a><p>{p["desc"]}</p></li>' for p in POSTS) + "</ul>"

write("index.html", page("index.html", f"{SITE_NAME}: Smart Storage for Small Homes", "Smart storage and organization ideas for small homes, apartments and rentals. Budget-friendly, space-saving and easy to try.", home, wide=True, kind="website"))
for p in POSTS: write(p["slug"]+".html", post_html(p))

write("about.html", page("about.html","About","About SmallSpace Studio: practical storage and organization ideas for small homes, apartments and rentals.",
 f"<h1>About {SITE_NAME}</h1><p>{SITE_NAME} shares practical storage and organization ideas for small homes, apartments and rentals. Our guides focus on ideas that are affordable and easy to try, and on options that work in rented spaces.</p><h2>How the site is funded</h2><p>Some product links are affiliate links. If you buy through them we may earn a commission at no extra cost to you. Read the full <a href=\"/affiliate-disclosure.html\">affiliate disclosure</a>.</p><h2>Get in touch</h2><p>Questions or suggestions? Visit the <a href=\"/contact.html\">contact page</a>.</p>"))
write("affiliate-disclosure.html", page("affiliate-disclosure.html","Affiliate disclosure","How SmallSpace Studio uses affiliate links.",
 f"<h1>Affiliate disclosure</h1><p>{SITE_NAME} participates in affiliate programs. When you click some product links and make a purchase, we may earn a commission at no extra cost to you.</p><p>Affiliate links are marked with a button that says \"Browse options\". Our ideas are written to help you organize your space, and a commission never changes the advice we give.</p><p>As an Amazon Associate we earn from qualifying purchases (once we are accepted into the program).</p>"))
write("privacy.html", page("privacy.html","Privacy policy","Privacy policy for SmallSpace Studio.",
 f"<h1>Privacy policy</h1><p>{SITE_NAME} does not require an account and does not ask visitors for personal information.</p><h2>Information we collect</h2><p>This site does not intentionally collect personal data. Our hosting provider may keep standard server logs, such as IP address and browser type, for security and reliability.</p><h2>Third-party links and services</h2><p>Pages load fonts from Google Fonts. Product links go to other websites such as Amazon, which have their own privacy policies and may use cookies when you visit them. Our Pinterest profile is governed by Pinterest's privacy policy.</p><h2>Contact</h2><p>For questions about this policy, use the <a href=\"/contact.html\">contact page</a>.</p>"))
write("contact.html", page("contact.html","Contact","Contact SmallSpace Studio.",
 f"<h1>Contact</h1><p>Questions, corrections or ideas for a guide? Email us at <a href=\"mailto:{CONTACT_EMAIL}\">{CONTACT_EMAIL}</a>.</p>"))
write("404.html", page("404.html","Page not found","Page not found.","<h1>Page not found</h1><p>That page does not exist. Go back to the <a href=\"/\">home page</a> to find a guide.</p>"))
write("style.css", CSS)
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
urls = [""] + [p["slug"]+".html" for p in POSTS] + ["about.html","affiliate-disclosure.html","privacy.html","contact.html"]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE_URL}/{u}</loc></url>" for u in urls) + "</urlset>")
print("built", len(os.listdir(OUT)), "files in", OUT)
