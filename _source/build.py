#!/usr/bin/env python3
"""Builds the multi-page LGF Chalets site into ./dist (run: python3 build.py)."""
import os, shutil, html

BASE = "https://www.lgfchalets.co.uk/"
# Photos load from the old site until they are bundled: change IMG_BASE to "images/" once downloaded.
IMG_BASE = "https://irp.cdn-website.com/a7f7689a/dms3rep/multi/opt/"
CAL_ID = "YOUR_CALENDAR_ID%40group.calendar.google.com"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=12+Rue+Saint-Jean%2C+06470+Valberg%2C+P%C3%A9one%2C+France"
OG_IMG = IMG_BASE + "Snowy_Chalet2-1920w.jpg"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")


def T(en, fr):
    return '<span class="en">%s</span><span class="fr">%s</span>' % (en, fr)


def attr(s):
    return html.escape(s, quote=True)


PH = {  # key: (file, width, height)
    "hero": ("IMG_0721-1920w.jpg", 1920, 1440),
    "chalet_winter": ("Snowy_Chalet2-1920w.jpg", 640, 480),
    "chalet_summer": ("Chalet_Exterior_1-1920w.jpg", 567, 425),
    "view_south": ("The_View_South_1-1920w.jpg", 886, 664),
    "facade": ("steffan36-2880w.jpg", 600, 450),
    "slopes": ("mountains3-1920w.jpg", 640, 480),
    "sunset": ("b37a5b50-f5f2-48de-9ebd-856517c13b19-1920w.jpg", 1024, 768),
    "village": ("Snowy_Sapet_6-1920w.jpg", 1920, 1440),
    "roquefort": ("bedroom_1_a-2880w.jpg", 567, 425),
    "brie": ("bedrooom_2-41643aed-2880w.jpg", 425, 567),
    "caprice": ("bedroom_3-2880w.jpg", 1181, 886),
    "kitchen": ("The_Chalet_Kitchen-716ce081-2880w.jpg", 567, 425),
    "lounge": ("IMG_4454-2880w.jpg", 1920, 2560),
    "studio": ("The_Studio_Lounge_And_Kitchen-2880w.jpg", 1024, 768),
    "alcove": ("alcove_stagur-2880w.jpg", 1920, 1440),
    "snowboard": ("1458697_10154641726595164_7923207248933710761_n-1920w.jpg", 604, 455),
    "skier": ("IMG_0609-1920w.JPG", 1920, 1440),
    "golf": ("Approaching_The_Third_Hole-1920w.jpg", 720, 540),
    "snowed_in": ("snowed_in6-85940462-1920w.jpg", 640, 480),
}

ALT = {
    "hero": ("Snowy ski piste beside a lake above Valberg", "Piste enneigée au bord d'un lac au-dessus de Valberg"),
    "chalet_winter": ("The Chalet under snow, with balconies on every level", "Le Chalet sous la neige, avec ses balcons à chaque niveau"),
    "chalet_summer": ("The Chalet in summer, timber balconies above a lawn", "Le Chalet en été, balcons en bois au-dessus de la pelouse"),
    "view_south": ("Snow-covered chalet roofs with the mountains behind", "Toits enneigés et montagnes en arrière-plan"),
    "facade": ("Chalet facade with three levels of balconies", "Façade du Chalet avec trois niveaux de balcons"),
    "slopes": ("Open ski slopes and larch trees", "Pistes dégagées et mélèzes"),
    "sunset": ("Orange and violet sunset over the mountain ridge", "Coucher de soleil orange et violet sur la crête"),
    "village": ("Valberg village in fresh snow", "Le village de Valberg sous la neige fraîche"),
    "roquefort": ("Roquefort bedroom with wooden beds and red striped linen", "Chambre Roquefort, lits en bois et linge rayé rouge"),
    "brie": ("Brie bedroom with bunk beds under a pine ceiling", "Chambre Brie, lits superposés sous un plafond en pin"),
    "caprice": ("Caprice des Dieux bedroom with a double bed and striped linen", "Chambre Caprice des Dieux, lit double et linge rayé"),
    "kitchen": ("Chalet kitchen with a breakfast bar and wooden stools", "Cuisine du Chalet avec bar et tabourets en bois"),
    "lounge": ("Chalet lounge with red sofas and tall windows", "Salon du Chalet, canapés rouges et grandes fenêtres"),
    "studio": ("Studio living area with kitchen behind", "Séjour du Studio avec la cuisine en arrière-plan"),
    "alcove": ("Bunk-bed alcove in the Studio", "Alcôve avec lits superposés dans le Studio"),
    "snowboard": ("A snowboarder on a wide, empty piste", "Un snowboardeur sur une large piste déserte"),
    "skier": ("A skier on a mountain piste with peaks behind", "Un skieur sur une piste de montagne, sommets en arrière-plan"),
    "golf": ("A golfer on the mountain course in summer", "Un golfeur sur le parcours de montagne en été"),
    "snowed_in": ("The Chalet in winter snow", "Le Chalet sous la neige en hiver"),
}


def img(key, cls="r43", lazy=True, eager=False):
    f, w, h = PH[key]
    en, fr = ALT[key]
    extra = ' fetchpriority="high" decoding="async"' if eager else ' loading="lazy" decoding="async"'
    return ('<figure class="ph %s"><img src="%s%s" width="%d" height="%d" alt="%s" data-fr="%s"%s onerror="this.remove()"></figure>'
            % (cls, IMG_BASE, f, w, h, attr(en), attr(fr), extra)).replace("ph ", "ph ", 1)


def imgsrc(key):
    return IMG_BASE + PH[key][0]


# ---------------------------------------------------------------- navigation
NAV = [
    ("home", "index.html", T("Home", "Accueil"), None),
    ("grp-chalet", None, T("The Chalet", "Le Chalet"), [
        ("chalet", "chalet.html", T("Chalet", "Chalet")),
        ("studio", "studio.html", T("Studio", "Studio")),
        ("rooms", "rooms.html", T("Rooms", "Chambres")),
    ]),
    ("rates", "rates.html", T("Rates", "Tarifs"), None),
    ("availability", "availability.html", T("Availability", "Disponibilités"), None),
    ("grp-info", None, T("Practical info", "Infos pratiques"), [
        ("getting", "getting-there.html", T("Getting there", "Accès")),
        ("valberg", "valberg.html", T("Valberg", "Valberg")),
        ("faq", "faq.html", T("FAQ", "FAQ")),
    ]),
    ("contact", "contact.html", T("Contact", "Contact"), None),
]


def header(active):
    desk, mob = [], []
    for key, href, label, subs in NAV:
        if subs is None:
            cur = ' aria-current="page"' if key == active else ""
            on = ' class="on"' if key == active else ""
            desk.append('<li%s><a href="%s"%s>%s</a></li>' % (on, href, cur, label))
            mob.append('<a href="%s"%s>%s</a>' % (href, cur, label))
        else:
            is_on = any(k == active for k, _, _ in subs)
            items = "".join('<li><a href="%s"%s>%s</a></li>' % (h, ' aria-current="page"' if k == active else "", l) for k, h, l in subs)
            desk.append('<li class="dd%s"><button class="dd-btn" type="button" aria-expanded="false" aria-haspopup="true">%s</button><ul class="sub">%s</ul></li>'
                        % (" on" if is_on else "", label, items))
            mob.append('<span class="gt">%s</span><div class="sublinks">%s</div>' % (
                label, "".join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if k == active else "", l) for k, h, l in subs)))
    return '''<header class="site">
  <div class="wrap">
    <div class="bar">
      <a class="mark" href="index.html">Le Grand Fromage</a>
      <nav class="main" aria-label="Main"><ul>%s</ul></nav>
      <div class="tools">
        <div class="lang" role="group" aria-label="Language">
          <button type="button" data-set="en" aria-pressed="true">EN</button>
          <button type="button" data-set="fr" aria-pressed="false">FR</button>
        </div>
        <button class="burger" id="burger" type="button" aria-expanded="false" aria-controls="menu">%s</button>
      </div>
    </div>
    <div class="menu" id="menu" hidden>%s</div>
  </div>
</header>''' % ("".join(desk), T("Menu", "Menu"), "".join(mob))


def footer():
    links = []
    for key, href, label, subs in NAV:
        if subs is None:
            links.append('<a href="%s">%s</a>' % (href, label))
        else:
            links += ['<a href="%s">%s</a>' % (h, l) for _, h, l in subs]
    return '''<footer>
  <div class="wrap">
    <div>
      <div>© LGF Chalets · %s</div>
      <div>12 Rue Saint-Jean, Valberg, 06470 Péone</div>
    </div>
    <nav aria-label="Footer">%s</nav>
  </div>
</footer>''' % (T("welcoming guests since 2002", "à votre service depuis 2002"), "".join(links))


def page_shell(fname, active, title_en, title_fr, desc, body, extra_head=""):
    return '''<!DOCTYPE html>
<html lang="en" data-title-en="%(te)s" data-title-fr="%(tf)s">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(te)s</title>
<meta name="description" content="%(d)s">
<link rel="canonical" href="%(base)s%(canon)s">
<meta property="og:type" content="website">
<meta property="og:title" content="%(te)s">
<meta property="og:description" content="%(d)s">
<meta property="og:url" content="%(base)s%(canon)s">
<meta property="og:image" content="%(og)s">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Hanken+Grotesk:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
%(extra)s</head>
<body data-lang="en">
%(header)s
<main id="top" class="page">
%(body)s
</main>
%(footer)s
<script src="assets/site.js"></script>
</body>
</html>
''' % dict(te=attr(title_en), tf=attr(title_fr), d=attr(desc), base=BASE, canon="" if fname == "index.html" else fname,
           og=OG_IMG, extra=extra_head, header=header(active), body=body, footer=footer())


def pagehead(label, h1, lede):
    return '''<div class="pagehead">
  <div class="wrap">
    <p class="label">%s</p>
    <h1>%s</h1>
    <p class="lede">%s</p>
  </div>
</div>''' % (label, h1, lede)


def cta(h2=None, p=None):
    h2 = h2 or T("Plan your stay", "Préparez votre séjour")
    p = p or T("Check the calendar, then write to us to confirm your dates.", "Consultez le calendrier, puis écrivez-nous pour confirmer vos dates.")
    return '''<section class="cta">
  <div class="wrap">
    <p class="label">%s</p>
    <h2>%s</h2>
    <p>%s</p>
    <div class="cta-row">
      <a class="btn btn-gold" href="availability.html">%s</a>
      <a class="btn btn-ghost" href="contact.html">%s</a>
    </div>
  </div>
</section>''' % (T("Book", "Réserver"), h2, p, T("Check availability", "Vérifier les disponibilités"), T("Contact us", "Nous contacter"))


def room(key, label, h3, text, tags=None, flip=False):
    t = ""
    if tags:
        t = '<div class="tags">%s</div>' % "".join("<span>%s</span>" % x for x in tags)
    return '''    <article class="room%s">
      %s
      <div>
        <p class="label">%s</p>
        <h3>%s</h3>
        <p>%s</p>
        %s
      </div>
    </article>''' % (" flip" if flip else "", img(key), label, h3, text, t)


# ---------------------------------------------------------------- pages
pages = {}

# ---- HOME
def card(href, key, h3, text, wide=False):
    return '''<a class="card%s" href="%s">%s<div class="t"><h3>%s</h3><p>%s</p><span class="more">%s →</span></div></a>''' % (
        " w" if wide else "", href, img(key), h3, text, T("Discover", "Découvrir"))


home_body = '''
<div class="hero">
  <figure class="ph"><img src="%(hero)s" width="1920" height="1440" alt="%(ha)s" data-fr="%(hf)s" fetchpriority="high" decoding="async" onerror="this.remove()"></figure>
  <div class="wrap">
    <div class="hero-in">
      <p class="label">%(lab)s</p>
      <h1>%(h1)s</h1>
      <p class="lede">%(lede)s</p>
      <div class="cta-row">
        <a class="btn btn-gold" href="availability.html">%(b1)s</a>
        <a class="btn btn-ghost" href="chalet.html">%(b2)s</a>
      </div>
    </div>
  </div>
</div>

<div class="band">
  <div class="wrap facts">
    <div class="fact"><b>15</b><span>%(f1)s</span></div>
    <div class="fact"><b>3</b><span>%(f2)s</span></div>
    <div class="fact"><b>400 m</b><span>%(f3)s</span></div>
    <div class="fact"><b>56</b><span>%(f4)s</span></div>
  </div>
</div>

<section class="tight">
  <div class="wrap">
    <div class="why">
      <div><h3>%(w1h)s</h3><p>%(w1p)s</p></div>
      <div><h3>%(w2h)s</h3><p>%(w2p)s</p></div>
      <div><h3>%(w3h)s</h3><p>%(w3p)s</p></div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="head">
      <p class="label">%(el)s</p>
      <h2>%(eh)s</h2>
    </div>
    <div class="cards">
      %(cards)s
    </div>
  </div>
</section>

<section class="cta">
  <div class="wrap">
    <p class="label">%(cl)s</p>
    <h2>%(ch)s</h2>
    <p>%(cp)s</p>
    <div class="cta-row">
      <a class="btn btn-gold" href="availability.html">%(cb1)s</a>
      <a class="btn btn-ghost" href="rates.html">%(cb2)s</a>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head">
      <p class="label">%(gl)s</p>
      <h2>%(gh)s</h2>
    </div>
    <div class="reviews">
      <figure class="review" style="margin:0"><blockquote>%(r1)s</blockquote><cite>Stevie G.</cite></figure>
      <figure class="review" style="margin:0"><blockquote>%(r2)s</blockquote><cite>Vanessa M.</cite></figure>
      <figure class="review" style="margin:0"><blockquote>%(r3)s</blockquote><cite>Samuel G.</cite></figure>
    </div>
  </div>
</section>
''' % dict(
    hero=imgsrc("hero"), ha=attr(ALT["hero"][0]), hf=attr(ALT["hero"][1]),
    lab=T("Valberg · Alpes d'Azur", "Valberg · Alpes d'Azur"),
    h1=T("Room for everyone, with the slopes right in front of you", "De la place pour tous, avec les pistes sous les yeux"),
    lede=T("A timber chalet and adjoining studio with space for up to 15, three balconies facing the slopes and the lift 400 m away. Ski in winter, hike and golf in summer.",
           "Un chalet en bois et son studio attenant pour jusqu'à 15 personnes, trois balcons face aux pistes et la remontée à 400 m. Ski en hiver, randonnée et golf en été."),
    b1=T("Check availability", "Vérifier les disponibilités"), b2=T("Explore the chalet", "Découvrir le chalet"),
    f1=T("guests across Chalet and Studio", "personnes, Chalet et Studio réunis"),
    f2=T("private balconies with slope views", "balcons privés avec vue sur les pistes"),
    f3=T("to the Garibeuil ski lift", "de la remontée de Garibeuil"),
    f4=T("pistes, 90 km of skiing", "pistes, 90 km de ski"),
    w1h=T("Room for everyone", "De la place pour tous"),
    w1p=T("Sleeps 2 to 15 across the Chalet and the Studio. Book one or both for a big group, and each keeps its own kitchen and privacy.",
          "De 2 à 15 personnes entre le Chalet et le Studio. Réservez l'un ou les deux pour un grand groupe, chacun avec sa cuisine et son intimité."),
    w2h=T("An easy walk to the lift", "À pied jusqu'aux pistes"),
    w2p=T("400 m from the Garibeuil lift, and close to the bakers, bars and shops, as our guests tell us.",
          "À 400 m de la remontée de Garibeuil, et près de la boulangerie, des bars et des commerces, comme nous le disent nos hôtes."),
    w3h=T("A holiday in every season", "Des vacances en toute saison"),
    w3p=T("56 pistes and 90 km of skiing in winter. Hiking, cycling, kayaking, golf and summer luge when the snow goes.",
          "56 pistes et 90 km de ski l'hiver. Randonnée, vélo, kayak, golf et luge d'été quand la neige fond."),
    el=T("Explore", "Découvrir"), eh=T("Everything you need to plan your stay", "Tout pour préparer votre séjour"),
    cards="".join([
        card("chalet.html", "chalet_winter", T("The Chalet", "Le Chalet"), T("Timber-framed, up to 11 guests, balconies facing the slopes.", "Chalet à pans de bois, jusqu'à 11 personnes, balcons face aux pistes."), False),
        card("studio.html", "studio", T("The Studio", "Le Studio"), T("Interlinked with the Chalet, with its own kitchen. Up to 4 guests.", "Relié au Chalet, avec sa propre cuisine. Jusqu'à 4 personnes."), False),
        card("rooms.html", "caprice", T("Rooms", "Chambres"), T("Three bedrooms, each different, with views from the balconies.", "Trois chambres, chacune différente, avec vue depuis les balcons."), False),
        card("valberg.html", "slopes", T("Valberg", "Valberg"), T("56 pistes in winter, hiking, golf and water sports in summer.", "56 pistes l'hiver, randonnée, golf et sports d'eau l'été."), True),
        card("getting-there.html", "village", T("Getting there", "Accès"), T("Address, parking and how to reach the chalet.", "Adresse, parking et accès au chalet."), True),
    ]),
    cl=T("Book", "Réserver"), ch=T("Check the calendar", "Consultez le calendrier"),
    cp=T("See which weeks are free, look at the rates, then write to us to confirm.", "Voyez quelles semaines sont libres, consultez les tarifs, puis écrivez-nous pour confirmer."),
    cb1=T("Check availability", "Vérifier les disponibilités"), cb2=T("See the rates", "Voir les tarifs"),
    gl=T("Guests", "Nos hôtes"), gh=T("What guests say", "Ce qu'ils en disent"),
    r1=T("“The chalet exceeded our expectations: modern, clean, well maintained and well equipped. The show-stopper is the view from the balconies.”",
         "« Le chalet a dépassé nos attentes : moderne, propre, bien entretenu et bien équipé. La vue depuis les balcons est spectaculaire. »"),
    r2=T("“Very comfortable and spacious, which is usually not the case in the mountains. Nothing is missing, even for babies.”",
         "« Très confortable et spacieux, ce qui n'est pas toujours le cas en montagne. Rien ne manque, même pour les bébés. »"),
    r3=T("“We came for the restaurant and stayed for the rooms. The atmosphere was so good we stayed the whole weekend.”",
         "« Nous sommes venus pour le restaurant et restés pour les chambres. L'ambiance était si bonne que nous sommes restés tout le week-end. »"),
)
JSONLD = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"LodgingBusiness","name":"Chalet Le Grand Fromage","description":"Self-catering Chalet and Studio in Valberg, sleeping 2 to 15.","url":"%s","telephone":"+33677040077","address":{"@type":"PostalAddress","streetAddress":"12 Rue Saint-Jean","addressLocality":"Valberg, Péone","postalCode":"06470","addressCountry":"FR"},"geo":{"@type":"GeoCoordinates","latitude":44.0996,"longitude":6.9285},"image":"%s"}
</script>
''' % (BASE, OG_IMG)
pages["index.html"] = page_shell(
    "index.html", "home",
    "Family Ski Chalet in Valberg, Sleeps 15 | Chalet à louer",
    "Chalet de famille à Valberg, 15 personnes | Chalet à louer",
    "Spacious self-catering chalet in Valberg for families and groups of up to 15. Balconies facing the slopes, 400 m to the lift. Chalet à louer à Valberg, Alpes-Maritimes.",
    home_body, JSONLD)

# ---- CHALET
chalet_body = pagehead(
    T("The Chalet", "Le Chalet"),
    T("A timber chalet with balconies facing the slopes", "Un chalet en bois avec balcons face aux pistes"),
    T("Built from Canadian spruce, the Chalet sleeps up to 11 across three bedrooms and a lounge with a sofa bed. The Place Centrale and the Garibeuil lift are 400 m away.",
      "Construit en épicéa canadien, le Chalet accueille jusqu'à 11 personnes dans trois chambres et un salon avec canapé-lit. La Place Centrale et la remontée de Garibeuil sont à 400 m.")) + '''
<section class="first">
  <div class="wrap split">
    <div>
      <p class="label">%s</p>
      <h2>%s</h2>
      <p>%s</p>
      <p>%s</p>
      <div class="cta-row" style="margin-top:28px"><a class="btn btn-line" href="rooms.html">%s</a><a class="btn btn-line" href="studio.html">%s</a></div>
    </div>
    %s
  </div>
</section>
''' % (
    T("Overview", "En bref"),
    T("Spacious, comfortable, well equipped", "Spacieux, confortable, bien équipé"),
    T("A timber-framed chalet, engineered and constructed from Canadian spruce. Three balconies look out over the ski slopes, and there are terraces and lawns outside.",
      "Un chalet à pans de bois, conçu et construit en épicéa canadien. Trois balcons donnent sur les pistes, et l'on trouve terrasses et pelouses à l'extérieur."),
    T("Inside you will find a fully equipped kitchen, a lounge with great views, and three bedrooms, each with fitted wardrobes. Highchairs and travel cots are available for little ones.",
      "À l'intérieur : une cuisine entièrement équipée, un salon avec une vue superbe et trois chambres, chacune avec armoires encastrées. Chaises hautes et lits parapluie sont disponibles pour les plus petits."),
    T("See the bedrooms", "Voir les chambres"), T("See the Studio", "Voir le Studio"),
    img("chalet_summer")) + '''
<section class="tight band" aria-label="Photos">
  <div class="wrap">
    <div class="strip" style="margin-top:0">%s%s%s</div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="head">
      <p class="label">%s</p>
      <h2>%s</h2>
    </div>
%s
%s
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="head">
      <p class="label">%s</p>
      <h2>%s</h2>
    </div>
    <div class="fac">
      <div><h3>%s</h3><ul>
        <li>%s</li><li>%s</li><li>%s</li><li>%s</li></ul></div>
      <div><h3>%s</h3><ul>
        <li>%s</li><li>%s</li><li>%s</li><li>%s</li></ul></div>
      <div><h3>%s</h3><ul>
        <li>%s</li><li>%s</li><li>%s</li><li>%s</li></ul></div>
    </div>
  </div>
</section>
''' % (
    img("facade"), img("view_south"), img("slopes"),
    T("Living spaces", "Espaces de vie"), T("Kitchen and lounge", "Cuisine et salon"),
    room("kitchen", T("Chalet", "Chalet"), T("Kitchen", "Cuisine"),
         T("Oven and hob with extractor fan, microwave, raclette set, dishwasher, fridge-freezer, toaster and coffee machine.",
           "Four et plaque de cuisson avec hotte, micro-ondes, appareil à raclette, lave-vaisselle, réfrigérateur-congélateur, grille-pain et cafetière.")),
    room("lounge", T("Chalet", "Chalet"), T("Lounge", "Salon"),
         T("A sofa and a sofa bed, with a screen for overnight privacy. TV, DVD and Wi-Fi, plus great views through the windows.",
           "Un canapé et un canapé-lit, séparés par un paravent pour préserver l'intimité la nuit. Télévision, lecteur DVD et Wi-Fi, avec une vue imprenable par les grandes fenêtres."), flip=True),
    T("Facilities", "Équipements"), T("What is included", "Ce qui est inclus"),
    T("Kitchen", "Cuisine"), T("Oven, hob and extractor fan", "Four, plaque et hotte"), T("Microwave and raclette set", "Micro-ondes et appareil à raclette"),
    T("Dishwasher and fridge-freezer", "Lave-vaisselle et réfrigérateur-congélateur"), T("Toaster and coffee machine", "Grille-pain et cafetière"),
    T("Living", "Séjour"), T("Wi-Fi throughout", "Wi-Fi partout"), T("TV and DVD", "Télévision et lecteur DVD"),
    T("Highchairs and travel cots", "Chaises hautes et lits parapluie"), T("Fitted wardrobes", "Armoires encastrées"),
    T("Outside", "Extérieur"), T("Three balconies", "Trois balcons"), T("Terrace and lawns", "Terrasse et pelouses"),
    T("Plenty of parking", "Nombreuses places de parking"), T("Ski, snowboard, golf, horse riding, climbing nearby", "Ski, snowboard, golf, équitation, escalade à proximité"),
) + cta()
pages["chalet.html"] = page_shell(
    "chalet.html", "chalet",
    "The Chalet, Valberg: Timber Chalet for up to 11 | Le Grand Fromage",
    "Le Chalet à Valberg : chalet en bois, jusqu'à 11 personnes | Le Grand Fromage",
    "Timber-framed self-catering chalet in Valberg for up to 11 guests: three bedrooms, equipped kitchen, three balconies facing the ski slopes, 400 m from the lift.",
    chalet_body)

# ---- STUDIO
studio_body = pagehead(
    T("The Chalet", "Le Chalet"),
    T("The Studio: a compact base for up to 4", "Le Studio : une petite base pour 4 personnes"),
    T("Interlinked with the Chalet but private when booked alone, with its own kitchen and bathroom. Add it to the Chalet for a group of up to 15.",
      "Relié au Chalet mais indépendant lorsqu'il est réservé seul, avec sa cuisine et sa salle de bains. Ajoutez-le au Chalet pour un groupe pouvant aller jusqu'à 15.")) + '''
<section class="first">
  <div class="wrap">
%s
%s
    <p class="note">%s <a href="rates.html" style="color:var(--gold-text)">%s</a></p>
  </div>
</section>
''' % (
    room("studio", T("Studio", "Studio"), T("Studio living area", "Séjour du Studio"),
         T("A kitchen, bathroom, double sofa bed and single sofa bed, plus bunk beds in a separate area that can be screened off.",
           "Une cuisine, une salle de bains, un canapé-lit double et un canapé-lit simple, ainsi que des lits superposés dans un espace séparé que l'on peut dissimuler."),
         [T("Sleeps up to 4", "Jusqu'à 4 personnes"), T("Own kitchen", "Cuisine privée"), T("Own bathroom", "Salle de bains privée")]),
    room("alcove", T("Studio", "Studio"), "Alcove St Agur",
         T("An area that can be screened off for privacy, with bunk beds. Ideal for children, and a space saver that leaves more room in the main living area if only two adults are staying.",
           "Un espace que l'on peut isoler, avec lits superposés. Idéal pour les enfants, et un gain de place qui libère le séjour si deux adultes seulement occupent le Studio."), flip=True),
    T("Prices from €260 a week, depending on the season.", "Tarifs à partir de 260 € la semaine, selon la saison."),
    T("See all rates", "Voir tous les tarifs")) + cta()
pages["studio.html"] = page_shell(
    "studio.html", "studio",
    "The Studio, Valberg: Self-Catering Studio for up to 4 | Le Grand Fromage",
    "Le Studio à Valberg : studio indépendant, jusqu'à 4 personnes | Le Grand Fromage",
    "Self-catering studio in Valberg for up to 4, with its own kitchen and bathroom. Book it alone or together with the Chalet for up to 15 guests.",
    studio_body)

# ---- ROOMS
rooms_body = pagehead(
    T("The Chalet", "Le Chalet"),
    T("Three bedrooms, each different", "Trois chambres, chacune différente"),
    T("Every bedroom in the Chalet has fitted wardrobes and views, and extra pop-up beds can be added for larger families.",
      "Chaque chambre du Chalet a des armoires encastrées et une belle vue, et des lits d'appoint peuvent être ajoutés pour les familles nombreuses.")) + '''
<section class="first">
  <div class="wrap">
%s
%s
%s
    <p class="note">%s <a href="chalet.html" style="color:var(--gold-text)">%s</a> · <a href="studio.html" style="color:var(--gold-text)">%s</a></p>
  </div>
</section>
''' % (
    room("roquefort", T("Chalet", "Chalet"), "Chambre Roquefort",
         T("Two single beds, with room to add a third pop-up bed. Fitted wardrobes and a private balcony with views of the ski slopes.",
           "Deux lits simples, avec possibilité d'ajouter un troisième lit d'appoint. Armoires encastrées et balcon privé avec vue sur les pistes."),
         [T("2 single beds", "2 lits simples"), T("+1 pop-up bed", "+1 lit d'appoint"), T("Private balcony", "Balcon privé")]),
    room("brie", T("Chalet", "Chalet"), "Chambre Brie",
         T("Bunk beds plus one single bed, with room for two pop-up beds. Fitted wardrobes and access to a balcony with fabulous views. A good room for children's sleepovers.",
           "Lits superposés et un lit simple, avec deux lits d'appoint possibles. Armoires encastrées et accès à un balcon avec vue superbe. Idéale pour les pyjama-parties des enfants."),
         [T("Bunk beds", "Lits superposés"), T("+1 single", "+1 lit simple"), T("+2 pop-up beds", "+2 lits d'appoint")], flip=True),
    room("caprice", T("Chalet", "Chalet"), "Chambre Caprice des Dieux",
         T("One double bed, with room to add a pop-up bed. Fitted wardrobes, a Velux window and access to a balcony with fabulous views.",
           "Un lit double, avec possibilité d'ajouter un lit d'appoint. Armoires encastrées, fenêtre de toit et accès à un balcon avec vue superbe."),
         [T("Double bed", "Lit double"), T("+1 pop-up bed", "+1 lit d'appoint"), T("Velux window", "Fenêtre de toit")]),
    T("More places to sleep:", "Autres couchages :"),
    T("lounge sofa bed in the Chalet", "canapé-lit du salon au Chalet"),
    T("the Studio and its bunk-bed alcove", "le Studio et son alcôve avec lits superposés")) + cta()
pages["rooms.html"] = page_shell(
    "rooms.html", "rooms",
    "Bedrooms in the Chalet, Valberg: Roquefort, Brie, Caprice | Le Grand Fromage",
    "Les chambres du Chalet à Valberg : Roquefort, Brie, Caprice | Le Grand Fromage",
    "Three bedrooms in a Valberg ski chalet: Roquefort, Brie and Caprice des Dieux. Fitted wardrobes, balcony views and pop-up beds for families.",
    rooms_body)

# ---- RATES
rates_body = pagehead(
    T("Rates", "Tarifs"),
    T("Prices by the week", "Prix à la semaine"),
    T("The price depends on the time of year.", "Le prix dépend de la période de l'année.")) + '''
<section class="first">
  <div class="wrap">
    <ul class="rates">
      <li><span>%s</span><span>€1,000 – €2,500</span></li>
      <li><span>%s</span><span>€260 – €650</span></li>
      <li><span>%s</span><span>€1,180 – €2,950</span></li>
    </ul>
    <div class="specials">
      <div><p class="label">%s</p><h3>%s</h3><p>%s</p></div>
      <div><p class="label">%s</p><h3>%s</h3><p>%s</p></div>
    </div>
    <p class="note">%s</p>
  </div>
</section>
''' % (
    T("Chalet", "Chalet"), T("Studio", "Studio"), T("Chalet and Studio combined", "Chalet et Studio combinés"),
    T("Summer", "Été"), T("Second week half price", "Deuxième semaine à moitié prix"),
    T("Book an extra week in the summer season and get 50% off the rental price of that week.", "Réservez une semaine supplémentaire en été et bénéficiez de 50% de réduction sur le prix de cette semaine."),
    T("Winter", "Hiver"), T("Winter weekends", "Week-ends d'hiver"),
    T("Two nights in the ski season for €1,000 in the Chalet, or €1,200 for the whole property.", "Deux nuits en saison de ski pour €1 000 au Chalet, ou €1 200 pour l'ensemble de la propriété."),
    T("Other durations? Get in touch and we will sort something out.", "Une autre durée ? Contactez-nous, nous trouverons une solution.")) + cta(
    T("Found your week?", "Vous avez trouvé votre semaine ?"),
    T("Check the calendar for free dates, then write to us to reserve.", "Consultez le calendrier pour les dates libres, puis écrivez-nous pour réserver."))
pages["rates.html"] = page_shell(
    "rates.html", "rates",
    "Rates: Chalet Rental in Valberg from €260 a Week | Le Grand Fromage",
    "Tarifs : location de chalet à Valberg dès 260 € la semaine | Le Grand Fromage",
    "Weekly prices for the Chalet, the Studio or both in Valberg, plus winter weekend deals and half-price second week in summer.",
    rates_body)

# ---- AVAILABILITY
cal_src = "https://calendar.google.com/calendar/embed?src=%s&ctz=Europe%%2FParis&showTitle=0&showPrint=0&showTabs=0&showCalendars=0&mode=MONTH" % CAL_ID
avail_body = pagehead(
    T("Availability", "Disponibilités"),
    T("Check the calendar", "Consultez le calendrier"),
    T("Booked dates are marked. If the week you want is free, write to us to confirm and reserve it.",
      "Les dates réservées sont indiquées. Si la semaine souhaitée est libre, écrivez-nous pour confirmer et réserver.")) + '''
<section class="first">
  <div class="wrap">
    <div class="cal">
      <div class="fallback">
        <b class="en">The calendar appears here once your Google Calendar is connected.</b>
        <b class="fr">Le calendrier s'affiche ici une fois votre Google Agenda connecté.</b>
        <span class="en">Until then, email us to check dates.</span>
        <span class="fr">En attendant, écrivez-nous pour vérifier les dates.</span>
      </div>
      <iframe src="%s" title="Availability calendar" loading="lazy"></iframe>
    </div>
    <p class="note">%s <a href="rates.html" style="color:var(--gold-text)">%s</a></p>
  </div>
</section>
''' % (cal_src,
       T("Bookings are confirmed by email or phone, not through this calendar.", "Les réservations sont confirmées par e-mail ou par téléphone, pas via ce calendrier."),
       T("See the rates", "Voir les tarifs")) + cta(T("Ready to reserve?", "Prêt à réserver ?"), T("Tell us your dates and group size and we will reply in English or French.", "Indiquez-nous vos dates et la taille de votre groupe, nous répondrons en français ou en anglais."))
pages["availability.html"] = page_shell(
    "availability.html", "availability",
    "Availability Calendar: Chalet in Valberg | Le Grand Fromage",
    "Calendrier de disponibilités : chalet à Valberg | Le Grand Fromage",
    "See which weeks are free at the Chalet and Studio in Valberg, then get in touch to reserve.",
    avail_body)

# ---- GETTING THERE
getting_body = pagehead(
    T("Practical info", "Infos pratiques"),
    T("Getting there", "Accès"),
    T("We are in Valberg, in the mountains of the Alpes-Maritimes, 400 m from the Garibeuil lift and the Place Centrale.",
      "Nous sommes à Valberg, dans l'arrière-pays des Alpes-Maritimes, à 400 m de la remontée de Garibeuil et de la Place Centrale.")) + '''
<section class="first">
  <div class="wrap split">
    <div>
      <p class="label">%s</p>
      <h2>%s</h2>
      <dl class="facts2">
        <div><dt>%s</dt><dd>12 Rue Saint-Jean, Valberg, 06470 Péone</dd></div>
        <div><dt>%s</dt><dd>%s</dd></div>
        <div><dt>%s</dt><dd>%s</dd></div>
        <div><dt>%s</dt><dd>%s</dd></div>
      </dl>
      <div class="cta-row"><a class="btn btn-line" href="%s" target="_blank" rel="noopener">%s</a></div>
    </div>
    %s
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="fac">
      <div><h3>%s</h3><p>%s</p></div>
      <div><h3>%s</h3><p>%s</p></div>
      <div><h3>%s</h3><p>%s</p></div>
    </div>
  </div>
</section>
''' % (
    T("Find us", "Nous trouver"), T("Close to the centre of Valberg", "Près du centre de Valberg"),
    T("Address", "Adresse"),
    T("Ski lift", "Remontée"), "Garibeuil, 400 m",
    T("Parking", "Parking"), T("Plenty of space", "Nombreuses places"),
    T("Ski area", "Domaine"), T("56 pistes, 90 km", "56 pistes, 90 km"),
    MAPS, T("Open in Google Maps", "Ouvrir dans Google Maps"),
    img("village"),
    T("By air", "En avion"),
    T("The nearest international airport is Nice Côte d'Azur. Valberg is about an hour and a half away by road.",
      "L'aéroport international le plus proche est Nice Côte d'Azur. Valberg se trouve à environ une heure et demie de route."),
    T("By car", "En voiture"),
    T("A car is the easiest way to arrive, and there is plenty of parking at the chalet. Enter the address into your sat nav or open it in Google Maps.",
      "La voiture est le moyen le plus simple d'arriver, et le chalet dispose de nombreuses places de parking. Saisissez l'adresse dans votre GPS ou ouvrez-la dans Google Maps."),
    T("In winter", "En hiver"),
    T("Mountain roads can be snowy. Carry snow chains or winter tyres, and check conditions before you set off.",
      "Les routes de montagne peuvent être enneigées. Prévoyez chaînes ou pneus neige, et vérifiez les conditions avant de partir.")) + cta()
pages["getting-there.html"] = page_shell(
    "getting-there.html", "getting",
    "Getting to Valberg: Address, Parking, Directions | Le Grand Fromage",
    "Accès à Valberg : adresse, parking, itinéraire | Le Grand Fromage",
    "How to reach Chalet Le Grand Fromage at 12 Rue Saint-Jean, Valberg: by air via Nice, by car, parking and winter driving tips.",
    getting_body)

# ---- VALBERG
valberg_body = pagehead(
    T("Practical info", "Infos pratiques"),
    T("Valberg, in every season", "Valberg, en toute saison"),
    T("An unspoilt, tranquil resort in the Azure Alps, open all year: skiing in winter, mountain adventures in summer.",
      "Une station tranquille et préservée des Alpes d'Azur, ouverte toute l'année : ski l'hiver, aventures en montagne l'été.")) + '''
<div class="band">
  <div class="wrap facts">
    <div class="fact"><b>56</b><span>%s</span></div>
    <div class="fact"><b>90 km</b><span>%s</span></div>
    <div class="fact"><b>85%%</b><span>%s</span></div>
    <div class="fact"><b>400</b><span>%s</span></div>
  </div>
</div>

<section>
  <div class="wrap">
    <div class="fac c2">
      <div>
        <p class="label">%s</p>
        <h3>%s</h3>
        <p>%s</p>
        <ul style="margin-top:14px">
          <li>%s</li><li>%s</li><li>%s</li>
        </ul>
      </div>
      <div>
        <p class="label">%s</p>
        <h3>%s</h3>
        <p>%s</p>
        <ul style="margin-top:14px">
          <li>%s</li><li>%s</li><li>%s</li>
        </ul>
      </div>
    </div>
    <div class="strip">%s%s%s</div>
  </div>
</section>

<section class="band">
  <div class="wrap split">
    <div>
      <p class="label">%s</p>
      <h2>%s</h2>
      <p>%s</p>
    </div>
    %s
  </div>
</section>
''' % (
    T("pistes open daily", "pistes ouvertes chaque jour"), T("of skiing", "de ski"),
    T("snow coverage at least", "d'enneigement au minimum"), T("snow cannons", "canons à neige"),
    T("Winter", "Hiver"), T("Ski and snowboard", "Ski et snowboard"),
    T("Up to 56 ski runs open daily, covering 90 km, with at least 85% snow coverage guaranteed by 400 snow cannons.",
      "Jusqu'à 56 pistes sont ouvertes chaque jour sur 90 km, avec au moins 85% d'enneigement garanti par 400 canons à neige."),
    T("Skiing and snowboarding", "Ski et snowboard"), T("400 m from the Garibeuil lift", "À 400 m de la remontée de Garibeuil"), T("Back to the chalet for raclette", "Retour au chalet pour une raclette"),
    T("Summer", "Été"), T("Hike, ride, paddle", "Randonner, pédaler, pagayer"),
    T("Cycling, hiking, swimming, kayaking, angling, rock climbing, quad biking, summer luge, pony trekking and white-water rafting.",
      "Vélo, randonnée, natation, kayak, pêche, escalade, quad, luge d'été, poney et rafting."),
    T("Golf on the mountain course", "Golf sur le parcours de montagne"), T("Horse riding and climbing", "Équitation et escalade"), T("Or simply put your feet up", "Ou simplement se reposer"),
    img("snowboard"), img("skier"), img("golf"),
    T("Relax", "Se détendre"), T("For pure air and a slower pace", "Pour l'air pur et prendre son temps"),
    T("For activities, for relaxation, for company and for solitude. If it all sounds too energetic, the balconies have a view worth sitting with.",
      "Pour les activités, la détente, la compagnie et la solitude. Si tout cela est trop énergique, les balcons offrent une vue qui se savoure."),
    img("sunset")) + cta()
pages["valberg.html"] = page_shell(
    "valberg.html", "valberg",
    "Valberg Ski Resort and Summer Activities | Le Grand Fromage",
    "Valberg : station de ski et activités d'été | Le Grand Fromage",
    "Valberg in the Alpes d'Azur: 56 pistes and 90 km of skiing in winter, hiking, cycling, golf and water sports in summer.",
    valberg_body)

# ---- FAQ
faqs = [
    (T("How many people can stay?", "Combien de personnes peuvent séjourner ?"),
     T("The Chalet sleeps up to 11 and the Studio up to 4, so 15 in total when both are booked together.",
       "Le Chalet accueille jusqu'à 11 personnes et le Studio jusqu'à 4, soit 15 au total lorsque les deux sont réservés ensemble.")),
    (T("Can I book the Chalet or the Studio on its own?", "Puis-je réserver le Chalet ou le Studio séparément ?"),
     T("Yes. They are interlinked, but each keeps its own privacy and its own kitchen when booked separately.",
       "Oui. Ils sont reliés, mais chacun garde son intimité et sa cuisine lorsqu'il est réservé séparément.")),
    (T("How far is the ski lift?", "À quelle distance se trouve la remontée mécanique ?"),
     T("The main Garibeuil lift is 400 m from the chalet, close to the Place Centrale.",
       "La remontée principale de Garibeuil est à 400 m du chalet, près de la Place Centrale.")),
    (T("Is it suitable for babies and young children?", "Convient-il aux bébés et aux jeunes enfants ?"),
     T("Highchairs and travel cots are available, and the Brie bedroom and the Studio alcove have bunk beds children love.",
       "Chaises hautes et lits parapluie sont disponibles, et la chambre Brie ainsi que l'alcôve du Studio ont des lits superposés que les enfants adorent.")),
    (T("Is there Wi-Fi?", "Y a-t-il le Wi-Fi ?"),
     T("Yes, Wi-Fi is available throughout.", "Oui, le Wi-Fi est disponible partout.")),
    (T("Is there parking?", "Y a-t-il un parking ?"),
     T("Yes, there is plenty of parking.", "Oui, il y a de nombreuses places de parking.")),
    (T("What is in the kitchen?", "Que trouve-t-on dans la cuisine ?"),
     T("Oven and hob with extractor fan, microwave, raclette set, dishwasher, fridge-freezer, toaster and coffee machine.",
       "Four et plaque de cuisson avec hotte, micro-ondes, appareil à raclette, lave-vaisselle, réfrigérateur-congélateur, grille-pain et cafetière.")),
    (T("Are pets allowed?", "Les animaux sont-ils acceptés ?"),
     T("Sorry, no pets are allowed in the Chalet or the Studio.",
       "Désolés, les animaux ne sont pas acceptés au Chalet ni au Studio.")),
    (T("Are bed linen and towels provided?", "Le linge de lit et les serviettes sont-ils fournis ?"),
     T("Bed linen and towels are not provided, but extras can be arranged on request. Just ask when you book.",
       "Le linge de lit et les serviettes ne sont pas fournis, mais des fournitures supplémentaires sont possibles sur demande. Il suffit de le demander lors de la réservation.")),
    (T("What are the check-in and check-out times?", "Quels sont les horaires d'arrivée et de départ ?"),
     T("Check-in is from 3:00 pm (15:00) and check-out is by 10:00 am.",
       "L'arrivée se fait à partir de 15h00 et le départ avant 10h00.")),
    (T("How much does it cost?", "Quel est le prix ?"),
     T("Prices are by the week and depend on the season. See the <a href=\"rates.html\" style=\"color:var(--gold-text)\">rates page</a>. There are winter weekend deals, and in summer a second week is half price.",
       "Les prix sont à la semaine et dépendent de la saison. Voir la <a href=\"rates.html\" style=\"color:var(--gold-text)\">page des tarifs</a>. Des week-ends d'hiver sont proposés, et l'été la deuxième semaine est à moitié prix.")),
    (T("How do I book?", "Comment réserver ?"),
     T("Check the <a href=\"availability.html\" style=\"color:var(--gold-text)\">availability calendar</a>, then email or phone us to confirm your dates.",
       "Consultez le <a href=\"availability.html\" style=\"color:var(--gold-text)\">calendrier de disponibilités</a>, puis écrivez-nous ou appelez-nous pour confirmer vos dates.")),
    (T("What language do you speak?", "Quelle langue parlez-vous ?"),
     T("English and French. We reply in the language you write in.", "Français et anglais. Nous répondons dans la langue de votre message.")),
]
faq_body = pagehead(
    T("Practical info", "Infos pratiques"),
    T("Questions, answered", "Vos questions, nos réponses"),
    T("The things guests ask us most. If yours is not here, just get in touch.", "Ce que nos hôtes nous demandent le plus souvent. Si votre question n'y est pas, contactez-nous.")) + '''
<section class="first">
  <div class="wrap">
    <div class="faq">
%s
    </div>
  </div>
</section>
''' % "\n".join('      <details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in faqs) + cta(
    T("Still have a question?", "Une autre question ?"), T("Write to us in English or French.", "Écrivez-nous en français ou en anglais."))
faq_ld = '<script type="application/ld+json">\n{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[%s]}\n</script>\n'
import re
def plain(s):
    # English only, strip tags
    m = re.search(r'<span class="en">(.*?)</span>', s, re.S)
    return re.sub(r"<[^>]+>", "", m.group(1)) if m else s
import json
faq_json = ",".join('{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}' % (
    json.dumps(plain(q), ensure_ascii=False), json.dumps(plain(a), ensure_ascii=False)) for q, a in faqs)
pages["faq.html"] = page_shell(
    "faq.html", "faq",
    "FAQ: Chalet Rental in Valberg | Le Grand Fromage",
    "FAQ : location de chalet à Valberg | Le Grand Fromage",
    "Answers to common questions about the Chalet and Studio in Valberg: capacity, parking, Wi-Fi, babies, rates and booking.",
    faq_body, faq_ld % faq_json)

# ---- CONTACT
contact_body = pagehead(
    T("Contact", "Contact"),
    T("Plan your stay", "Préparez votre séjour"),
    T("Write in English or French. We reply in the language you use.", "Écrivez en français ou en anglais. Nous répondons dans votre langue.")) + '''
<section class="first">
  <div class="wrap split">
    <div>
      <p class="label">%s</p>
      <h2>%s</h2>
      <dl class="facts2">
        <div><dt>Email</dt><dd><a href="mailto:rigoberti@btinternet.com">rigoberti@btinternet.com</a></dd></div>
        <div><dt>Email</dt><dd><a href="mailto:louise.prieto@wanadoo.fr">louise.prieto@wanadoo.fr</a></dd></div>
        <div><dt>%s</dt><dd><a href="tel:+33677040077">+33 (0)6 77 04 00 77</a></dd></div>
        <div><dt>%s</dt><dd>12 Rue Saint-Jean, Valberg, 06470 Péone</dd></div>
      </dl>
      <div class="cta-row">
        <a class="btn btn-gold" href="availability.html">%s</a>
        <a class="btn btn-line" href="%s" target="_blank" rel="noopener">%s</a>
      </div>
    </div>
    %s
  </div>
</section>
''' % (
    T("Get in touch", "Nous contacter"), T("We would love to host you", "Nous serions ravis de vous accueillir"),
    T("Phone", "Téléphone"), T("Address", "Adresse"),
    T("Check availability", "Vérifier les disponibilités"), MAPS, T("Open in Google Maps", "Ouvrir dans Google Maps"),
    img("snowed_in"))
pages["contact.html"] = page_shell(
    "contact.html", "contact",
    "Contact and Booking: Chalet Le Grand Fromage, Valberg",
    "Contact et réservation : Chalet Le Grand Fromage, Valberg",
    "Contact Chalet Le Grand Fromage in Valberg to check dates and book the Chalet or Studio. English and French spoken.",
    contact_body)

# ---------------------------------------------------------------- write
if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)
shutil.copytree(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets"), os.path.join(OUT, "assets"))
for name, content in pages.items():
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for name in pages:
        loc = BASE if name == "index.html" else BASE + name
        f.write("  <url><loc>%s</loc></url>\n" % loc)
    f.write("</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write("User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n" % BASE)
print("built", len(pages), "pages")
