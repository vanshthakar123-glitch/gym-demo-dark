from pathlib import Path
from html import escape

ROOT=Path(__file__).resolve().parents[1]
ARROW='<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M5 12h14m-6-6 6 6-6 6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
UPARROW='<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M6 18 18 6M7 6h11v11" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK='<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="m5 12 4 4L19 6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
LOGO='<a class="logo" href="index.html" aria-label="The Gym Club home"><img width="40" height="40" src="assets/logo.svg" alt=""><span>THE GYM<span class="brand-dot">.</span><small>CLUB</small></span></a>'
PAGES=[('index.html','Home'),('training.html','Training'),('coaches.html','Coaches'),('facilities.html','Facilities'),('membership.html','Membership'),('gallery.html','Gallery'),('about.html','About')]
def nav(active):
    return ''.join(f'<a href="{path}" {"aria-current="+chr(34)+"page"+chr(34) if path==active else ""}>{name}</a>' for path,name in PAGES)
def btn(href,label,secondary=False):
    return f'<a class="button {"button-secondary" if secondary else "button-primary"}" href="{href}">{label} {ARROW}</a>'
def link(href,label):
    return f'<a class="text-link" href="{href}">{label} {UPARROW}</a>'
def pic(name,alt,classes='',loading='lazy'):
    return f'<img class="{classes}" src="assets/images/{name}.webp" alt="{escape(alt)}" loading="{loading}" decoding="async" width="800" height="800">'
def micro(n):
    return f'<span class="section-code"><i></i>{n}</span>'
def kicker(n):
    return f'<span class="eyebrow"><i></i>{n}</span>'
def page_hero(number,title,desc,imgname=None):
    m=f'<div class="page-hero-image">{pic(imgname,"Concept imagery of the club",loading="eager")}</div>' if imgname else ''
    return f'''<section class="page-hero {'has-image' if imgname else ''}">{m}<div class="wrap page-hero-inner"><a class="crumb" href="index.html">HOME</a><span class="crumb-divider">/</span><span class="crumb">{number}</span><div class="reveal-trigger">{kicker(number)}<h1 class="page-title">{title}</h1><p>{desc}</p></div></div></section>'''
def cta(title='YOUR NEXT REP<br>STARTS HERE.',desc='Try a session. See the space. Meet the team. Take the first step, your way.'):
    return f'''<section class="closing"><div class="wrap closing-inner"><div class="closing-type">{kicker('YOUR MOVE')}<h2>{title}</h2></div><div><p>{desc}</p>{btn("trial.html","PLAN YOUR FIRST SESSION",True)}<span class="caption">Demonstration only · No commitment</span></div><span class="closing-watermark" aria-hidden="true">↗</span></div></section>'''
def section_head(code,title,desc='',action=''):
    return f'<div class="section-heading reveal"><div>{micro(code)}<h2>{title}</h2></div><div>{f"<p>{desc}</p>" if desc else ""}{action}</div></div>'
def template(file,title,description,content):
    navhtml=nav(file)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#111210"><meta name="description" content="{escape(description)}">
<meta name="robots" content="noindex, nofollow">
<title>{title} | THE GYM CLUB — Concept</title>
<link rel="icon" href="assets/logo.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/display.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="assets/style.css">
<script>document.documentElement.classList.add('js');</script>
<script src="assets/main.js" defer></script>
</head>
<body>
<a href="#main" class="skip">Skip to content</a>
<div class="progress" aria-hidden="true"></div>
<div class="demo-bar"><span><span class="demo-dot"></span> CONCEPT WEBSITE <span class="demo-divider">/</span> FITNESS CLUB DEMO</span><span>NOT A LIVE GYM · SAMPLE CONTENT</span></div>
<header class="header"><div class="wrap nav-wrap">{LOGO}
<nav id="primary-nav" class="nav" aria-label="Main navigation">{navhtml}<a class="mobile-trial" href="trial.html">Plan a trial {ARROW}</a></nav>
<div class="nav-actions"><a class="button button-primary nav-cta" href="trial.html">TRY THE CLUB {ARROW}</a><button class="menu-toggle" aria-expanded="false" aria-controls="primary-nav" aria-label="Open navigation"><span></span><span></span></button></div>
</div></header>
<main id="main">{content}</main>
<footer class="footer"><div class="wrap">
<div class="footer-main"><div class="footer-brand">{LOGO}<p>A space to train with purpose.<br>Every rep. Every day. Your pace.</p><div class="footer-demo"><i></i> CONCEPT / NOT A REAL FACILITY</div></div>
<div class="footer-column"><h3>EXPLORE</h3><a href="training.html">Training</a><a href="coaches.html">Coaches</a><a href="facilities.html">Facilities</a><a href="gallery.html">Gallery</a></div>
<div class="footer-column"><h3>MEMBERSHIP</h3><a href="membership.html">Compare plans</a><a href="trial.html">Plan a trial</a><a href="about.html">Our approach</a><a href="membership.html#faq">Questions</a></div>
<div class="footer-hours"><h3>SAMPLE CLUB HOURS</h3><p>Mon–Fri <span>06:00 – 22:00</span></p><p>Sat–Sun <span>07:00 – 20:00</span></p><small>Illustrative hours only.</small></div></div>
<div class="footer-bottom"><span>THE GYM CLUB © <span data-year>2026</span> · DESIGN CONCEPT</span><span>Imagery and people are illustrative. No actual bookings or payments.</span><a href="#main">BACK TO TOP ↑</a></div>
</div></footer>
</body></html>'''

PROGRAMS=[
    ('01','Strength','Strength Training','Build fundamentals with guided barbell, dumbbell and machine work.','strength','45–60 MIN','ALL LEVELS'),
    ('02','Conditioning','HIIT & Conditioning','Intentional intervals for endurance, power and real-world fitness.','conditioning','40–45 MIN','ALL LEVELS'),
    ('03','Coaching','Personal Coaching','Training that accounts for your experience, schedule and goals.','coaching','45–60 MIN','1:1 COACHING'),
    ('04','Mobility','Mobility & Recovery','Move better, build a sustainable routine and make recovery count.','mobility','30–45 MIN','ALL LEVELS')
]
def program_card(p):
    idx,key,name,desc,img,time,level=p
    return f'''<article class="program-card reveal" data-cat="{key}"><div class="program-image">{pic(img, name+" concept photograph")}<span class="image-index">/{idx}</span><span class="image-meta">{level}</span></div><div class="program-content"><div><div class="mini-label">{time}</div><h3>{name}</h3></div>{link("trial.html?program="+key,"TRY IT")}<p>{desc}</p></div></article>'''
def facility_card(idx,title,subtitle,desc,img,tags):
    return f'<article class="facility-card reveal"><div class="facility-photo">{pic(img,title+" concept facility")}<span class="image-index">/{idx}</span></div><div class="facility-info">{micro(subtitle)}<h3>{title}</h3><p>{desc}</p><ul class="tag-list">'+''.join(f'<li>{t}</li>' for t in tags)+'</ul></div></article>'
def list_items(items):
    return ''.join(f'<li>{CHECK}<span>{i}</span></li>' for i in items)
def coach_card(name,role,img,desc,focus):
    return f'<article class="coach-card reveal"><div class="coach-photo">{pic(img,"Illustrative "+role+" portrait")}<span class="image-meta">SAMPLE PROFILE</span></div><div class="coach-info"><span class="mini-label">{role}</span><h3>{name}</h3><p>{desc}</p><div class="tag-list"><span>{focus[0]}</span><span>{focus[1]}</span></div>{link("trial.html?program=Coaching","EXPLORE COACHING")}</div></article>'
def faq(items):
    return '<div class="faq-list">'+''.join(f'<details class="faq reveal"><summary>{q}<span class="faq-icon" aria-hidden="true">+</span></summary><p>{a}</p></details>' for q,a in items)+'</div>'

def home():
    return f'''<section class="hero" aria-labelledby="hero-title">
<div class="hero-photo" aria-hidden="true"></div><div class="hero-grain" aria-hidden="true"></div>
<div class="wrap hero-inner">
<div class="hero-content">{kicker('STRENGTH / CONDITIONING / MOVEMENT')}
<h1 id="hero-title"><span>TRAIN WITH</span><span class="accent">PURPOSE<span class="hero-period">.</span></span></h1>
<p>More than a place to work out. A club built around becoming stronger, moving better and showing up for yourself.</p>
<div class="hero-actions">{btn("trial.html","PLAN A TRIAL")}{btn("training.html","EXPLORE TRAINING",True)}</div>
</div>
<div class="hero-side"><span class="hero-cross">+</span><span>THE GYM CLUB</span><span>VOL. 01 / MOVEMENT</span></div>
<div class="hero-footer"><span><i></i> A SPACE FOR EVERY BODY</span><a href="#discover">SCROLL TO DISCOVER <span>↓</span></a><span>01 / 07</span></div>
</div></section>
<div class="ticker" aria-hidden="true"><div class="ticker-track"><span>STRENGTH <b>✳</b> CONDITIONING <b>✳</b> PERSONAL TRAINING <b>✳</b> MOBILITY <b>✳</b> SHOW UP <b>✳</b></span><span>STRENGTH <b>✳</b> CONDITIONING <b>✳</b> PERSONAL TRAINING <b>✳</b> MOBILITY <b>✳</b> SHOW UP <b>✳</b></span></div></div>
<section class="section wrap" id="discover">
{section_head('01 / THE TRAINING','FIND YOUR<br>TRAINING STYLE.','Different days. Different goals. One place to make real progress.',link('training.html','ALL PROGRAMS'))}
<div class="program-grid">{''.join(program_card(p) for p in PROGRAMS[:3])}</div>
</section>
<section class="feature-section"><div class="feature-photo">{pic('floor','A modern industrial strength training floor')}<span class="feature-tag"><i></i>THE STRENGTH FLOOR</span></div><div class="feature-content reveal">{micro('02 / THE SPACE')}<h2>BUILT FOR<br><em>THE WORK.</em></h2><p>Dedicated training zones, thoughtfully arranged equipment and room to focus. Do the work that matters without the noise.</p><div class="feature-lines"><div><span>01</span> Strength & free weights</div><div><span>02</span> Conditioning & functional turf</div><div><span>03</span> Cardio, mobility & recovery</div></div>{btn('facilities.html','EXPLORE THE FACILITY')}</div></section>
<section class="section wrap">
{section_head('03 / THE PEOPLE','NO EGOS.<br>REAL COACHING.','Find guidance that meets you where you are.',link('coaches.html','MEET THE TEAM'))}
<div class="coach-highlight reveal"><div>{pic('coaching','Concept photo of a coach guiding a member')}</div><div class="coach-highlight-copy"><span class="quote-mark" aria-hidden="true">“</span><h3>Progress starts with the right plan, not the perfect starting point.</h3><p>Our approach brings structure, coaching and a culture of consistency together. The first step is yours.</p><span class="mini-label">OUR COACHING PHILOSOPHY</span></div></div>
</section>
<section class="section border-section"><div class="wrap">{section_head('04 / YOUR MEMBERSHIP','MAKE IT<br>YOUR ROUTINE.','Choose the right fit for the way you train. Sample membership structures are shown for this concept.',link('membership.html','COMPARE ALL PLANS'))}
<div class="home-membership reveal"><div><span class="mini-label">01 / SELF-GUIDED</span><h3>OPEN GYM</h3><p>Train independently with full gym floor access.</p>{link('membership.html#plans','EXPLORE')}</div><div class="featured"><span class="mini-label">02 / GUIDED TRAINING</span><h3>ALL ACCESS</h3><p>Gym access and group classes in one plan.</p>{link('membership.html#plans','EXPLORE')}</div><div><span class="mini-label">03 / PERSONALIZED</span><h3>COACHED</h3><p>Structure and support from a dedicated coach.</p>{link('membership.html#plans','EXPLORE')}</div></div>
</div></section>
{cta()}'''

def training():
    return page_hero('01 / TRAINING','A STRONGER<br><em>WAY TO TRAIN.</em>','From your first session to your next personal best, choose training that works for your goals and your life.','strength')+f'''
<section class="section wrap" id="programs">{section_head('01 / PROGRAMS','CHOOSE YOUR<br>TRAINING TRACK.','Technique first. Challenge at your pace.')}
<div class="filter-tabs" id="program-tabs" role="group" aria-label="Filter training programs"><button class="filter-button active" type="button" data-program-filter="All" aria-pressed="true">All programs</button><button class="filter-button" type="button" data-program-filter="Strength" aria-pressed="false">Strength</button><button class="filter-button" type="button" data-program-filter="Conditioning" aria-pressed="false">Conditioning</button><button class="filter-button" type="button" data-program-filter="Coaching" aria-pressed="false">Coaching</button><button class="filter-button" type="button" data-program-filter="Mobility" aria-pressed="false">Mobility</button></div>
<div class="program-grid four-grid" id="program-grid">{''.join(program_card(p) for p in PROGRAMS)}</div></section>
<section class="section border-section" id="schedule"><div class="wrap">
{section_head('02 / YOUR WEEK','BUILD YOUR<br>WEEK.','Explore an example of how classes could fit around your schedule.')}
<div class="schedule-shell reveal">
<div class="schedule-controls"><div class="day-tabs" role="group" aria-label="Class schedule day">
{''.join(f'<button type="button" data-day="{d}" aria-pressed="{str(i==0).lower()}" class="day-button {"active" if i==0 else ""}"><span>{d[:3].upper()}</span><span>{i+1:02}</span></button>' for i,d in enumerate(['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']))}</div>
<label class="schedule-filter"><span>TRAINING TYPE</span><select id="schedule-category"><option value="All">All types</option><option>Strength</option><option>Conditioning</option><option>Mobility</option></select></label></div>
<div class="schedule-top"><span id="schedule-heading">MONDAY / TIMETABLE</span><span>ILLUSTRATIVE CLASSES</span></div><div id="schedule-results" aria-live="polite"><div class="schedule-row"><span class="time">06:30</span><div><strong>Strength Foundations</strong><span>Strength · 50 min</span></div><span class="class-level">ALL LEVELS</span><a class="button button-secondary" href="trial.html?program=Strength&amp;day=Monday">PLAN A TRIAL {ARROW}</a></div><div class="schedule-row"><span class="time">18:00</span><div><strong>Engine Room</strong><span>Conditioning · 45 min</span></div><span class="class-level">ALL LEVELS</span><a class="button button-secondary" href="trial.html?program=Conditioning&amp;day=Monday">PLAN A TRIAL {ARROW}</a></div></div>
<p class="caption schedule-note">This schedule is a concept for demonstration. Classes are not available to book.</p></div></div></section>
<section class="section wrap"><div class="simple-callout reveal"><div>{micro('03 / FIRST SESSION')}<h2>NOT SURE<br>WHERE TO START?</h2></div><div><p>Begin with an introductory session that helps you get familiar with the equipment, training styles and your goals.</p>{btn('trial.html','PLAN AN INTRO SESSION')}</div></div></section>{cta()}'''

def coaches():
    return page_hero('02 / COACHES','GOOD PEOPLE.<br><em>BETTER PROGRESS.</em>','A good coach listens first, makes training clear, and helps you improve at a pace you can sustain.','coaching')+f'''
<section class="section wrap">{section_head('01 / COACHING','GUIDANCE THAT<br>CHANGES THE GAME.','Illustrative coach profiles show how a real gym could introduce its own team.')}
<div class="coach-grid">
{coach_card('Strength coach','Strength & technique','coach-male','Movement fundamentals, barbell confidence and progressive training.', ['STRENGTH','TECHNIQUE'])}
{coach_card('Performance coach','Conditioning & mobility','coach-female','Session design for improved work capacity, confidence and movement quality.', ['CONDITIONING','MOBILITY'])}
{coach_card('Personal trainer','1:1 training','coaching','A focused approach built around your goals, routine and training experience.', ['PERSONAL TRAINING','HABITS'])}
</div></section>
<section class="section border-section"><div class="wrap">{section_head('02 / HOW IT WORKS','YOUR PLAN.<br>YOUR PROGRESS.','The coaching journey, one step at a time.')}
<div class="steps-grid reveal"><article><span>01</span><h3>START WITH YOU.</h3><p>Talk about your goals, experience and how much time you can realistically devote.</p></article><article><span>02</span><h3>BUILD A PLAN.</h3><p>Choose a sustainable training routine and learn the fundamentals of each movement.</p></article><article><span>03</span><h3>KEEP MOVING.</h3><p>Review how training feels, build confidence and progress with a supportive coach.</p></article></div>
</div></section>{cta('FIND YOUR<br>COACHING STYLE.','Explore what a one-to-one introduction could look like.') }'''

def facilities():
    return page_hero('03 / FACILITIES','SPACE TO<br><em>MAKE PROGRESS.</em>','Designed around the way you move. Explore a concept gym with dedicated training and recovery spaces.','floor')+f'''
<section class="section wrap">{section_head('01 / THE FLOOR','EVERY ZONE.<br>A PURPOSE.','Sample equipment and spaces are illustrated below.')}
<div class="facilities-grid">
{facility_card('01','The strength floor','STRENGTH', 'Power racks, benches, dumbbells and machines for focused, progressive strength sessions.','floor',['POWER RACKS','FREE WEIGHTS','MACHINES'])}
{facility_card('02','The cardio zone','ENDURANCE', 'Find room to warm up, build endurance and challenge your conditioning.','cardio',['TREADMILLS','ROWERS','BIKES'])}
{facility_card('03','Performance space','FUNCTIONAL TRAINING', 'A flexible space for sled-style training, battle ropes, kettlebells and group sessions.','conditioning',['BATTLE ROPES','KETTLEBELLS','TURF'])}
{facility_card('04','Movement studio','MOBILITY', 'A calmer space to work on movement, warm-up and post-training recovery.','mobility',['MATS','FLEXIBILITY','RECOVERY'])}
</div></section>
<section class="section border-section"><div class="wrap">{section_head('02 / CLUB DETAILS','THE LITTLE THINGS<br>THAT MATTER.','Example facility details to make the club easier to explore.')}
<div class="amenities-grid reveal"><div><strong>01</strong><h3>Welcoming layout</h3><p>Clear zones and room to train at a comfortable pace.</p></div><div><strong>02</strong><h3>Changing areas</h3><p>Space to prepare before training and reset afterwards.</p></div><div><strong>03</strong><h3>Equipment variety</h3><p>Options for beginners, regulars and experienced lifters.</p></div><div><strong>04</strong><h3>Coach support</h3><p>Learn movement basics and build familiarity with equipment.</p></div></div></div></section>{cta('SEE THE<br>SPACE YOURSELF.','Preview a first visit and explore the training areas that interest you.') }'''

PLANS=[
('01','Open Gym','ESSENTIAL ACCESS','1499','1199',['Gym floor access','Cardio & free weights','Introductory club orientation','Self-guided sessions']),
('02','All Access','COMPLETE TRAINING','2499','1999',['Everything in Open Gym','Group training sessions','All training zones','Schedule flexibility']),
('03','Coached','PERSONAL SUPPORT','4999','3999',['Everything in All Access','1:1 coaching sessions','Personal training plan','Progress check-ins'])
]
def plan_card(plan):
    idx,name,sub,month,yr,items=plan
    formatted=f'{int(month):,}'
    return f'''<article class="plan-card reveal {"recommended" if idx=="02" else ""}"><div class="plan-top"><span class="mini-label">/{idx} · {sub}</span>{"<span class='plan-badge'>BALANCED ACCESS</span>" if idx=="02" else ""}</div><h3>{name}</h3><div class="price"><span>₹</span><strong data-monthly="{month}" data-annual="{yr}">{formatted}</strong><span>/mo</span></div><p class="billing-caption" data-price-note>Illustrative monthly rate</p><ul class="check-list">{list_items(items)}</ul>{btn("trial.html?plan="+name.replace(" ","%20"),"EXPLORE THIS PLAN",idx!="02")}</article>'''
def membership():
    return page_hero('04 / MEMBERSHIP','YOUR ROUTINE.<br><em>YOUR RULES.</em>','Flexible membership examples for different ways of training. Choose how much support you want. All rates are illustrative.')+f'''
<section class="section wrap" id="plans">
<div class="section-heading reveal"><div>{micro('01 / COMPARE PLANS')}<h2>TRAIN ON<br>YOUR TERMS.</h2></div><div><p>Switch billing examples to compare sample monthly and annual equivalent rates.</p><div class="billing-toggle" role="group" aria-label="Billing example"><button type="button" class="active" data-billing="monthly" aria-pressed="true">Monthly</button><button type="button" data-billing="annual" aria-pressed="false">Annual <small>EXAMPLE SAVINGS</small></button></div></div></div>
<div class="plans-grid">{''.join(plan_card(p) for p in PLANS)}</div>
<p class="caption plans-note">Sample prices only · Annual rates shown as the monthly equivalent of an illustrative 12-month plan. No purchases or payments are available.</p>
</section>
<section class="section border-section"><div class="wrap">{section_head('02 / PLAN FEATURES','WHAT YOU GET.','Compare the concept plans side by side.')}
<div class="comparison reveal"><table><caption class="sr-only">Illustrative gym membership comparison</caption><thead><tr><th scope="col">FEATURE</th><th scope="col">OPEN GYM</th><th scope="col">ALL ACCESS</th><th scope="col">COACHED</th></tr></thead><tbody>{''.join('<tr><th scope="row">'+f+'</th>'+''.join('<td><span class="table-check" aria-label="Included">✓</span></td>' if val else '<td><span aria-label="Not included">—</span></td>' for val in values)+'</tr>' for f,values in [('Gym floor',(1,1,1)),('Intro orientation',(1,1,1)),('Group classes',(0,1,1)),('All training zones',(0,1,1)),('1:1 coaching',(0,0,1)),('Personal training plan',(0,0,1))])}</tbody></table></div>
</div></section>
<section class="section wrap" id="faq">{section_head('03 / QUESTIONS','GOOD TO KNOW.','A few things to consider before your first session.')}
{faq([('Can I start if I have never trained before?','The introductory visit is designed to help new members become familiar with the training space and basic movements.'),('Can I try a class before choosing a plan?','The demo lets you preview the flow of a trial enquiry. A real club could confirm class availability and any trial policy.'),('Is there a long-term commitment?','These are example membership structures, not actual offers. Confirm commitment, cancellation and payment policies with the real gym.'),('Are these prices available now?','No. The amounts are illustrative examples for a design concept. There is no live gym, membership sale or payment process.')])}</section>
{cta()}'''

def gallery():
    images=[('floor','Strength floor','Spaces'),('hero','Training atmosphere','Spaces'),('strength','Barbell training','Training'),('conditioning','Conditioning work','Training'),('coaching','Coaching session','People'),('coach-female','Performance coach','People'),('cardio','Cardio zone','Spaces'),('mobility','Movement studio','Spaces')]
    return page_hero('05 / GALLERY','FEEL THE<br><em>ENERGY.</em>','A visual concept of what the club experience could look like. Explore spaces, training and people.','hero')+f'''
<section class="section wrap">{section_head('01 / THROUGH THE LENS','THE CLUB<br>IN MOTION.','Click an image to explore. All imagery is illustrative.')}
<div class="filter-tabs" role="group" aria-label="Filter gallery">{''.join(f'<button class="filter-button {"active" if i==0 else ""}" type="button" data-gallery-filter="{f}" aria-pressed="{str(i==0).lower()}">{f}</button>' for i,f in enumerate(['All','Spaces','Training','People']))}</div>
<div class="gallery-grid" id="gallery-grid">{''.join(f'<button class="gallery-item reveal" type="button" data-gallery-category="{cat}" data-image="assets/images/{img}.webp" data-title="{title}" aria-label="View {title}">{pic(img,title+" concept image")}<span class="gallery-caption"><span><small>{cat.upper()}</small>{title}</span><span class="gallery-plus">+</span></span></button>' for img,title,cat in images)}</div>
</section>
<dialog class="lightbox" id="lightbox" aria-labelledby="lightbox-title"><div class="lightbox-inner"><div class="lightbox-top"><span class="mini-label" id="lightbox-count">01 / 08</span><button type="button" class="icon-button close-lightbox" aria-label="Close image">×</button></div><div class="lightbox-image-wrap"><img id="lightbox-image" src="assets/images/floor.webp" alt="Concept gym image"></div><div class="lightbox-bottom"><div><p id="lightbox-title">Strength floor</p><small>ILLUSTRATIVE CONCEPT IMAGERY</small></div><div><button type="button" class="icon-button prev-photo" aria-label="Previous image">←</button><button type="button" class="icon-button next-photo" aria-label="Next image">→</button></div></div></div></dialog>
{cta()}'''

def about():
    return page_hero('06 / OUR APPROACH','THE WORK<br><em>IS WORTH IT.</em>','Built around a simple idea: everyone deserves a place to become stronger, move better and develop a routine that lasts.','coaching')+f'''
<section class="section wrap"><div class="about-grid">
<div class="reveal">{micro('01 / THE PHILOSOPHY')}<h2>SHOW UP.<br>MOVE WELL.<br><em>KEEP GOING.</em></h2></div><div class="about-copy reveal"><p class="lead-text">Fitness isn't one kind of person, one number on a bar or one look. It's the work you do for yourself, consistently.</p><p>The club concept brings different training styles under one roof. A purposeful space, supportive coaching and an approach that puts movement and confidence first.</p><p>Make your own goals. Start where you are. Build a training habit that fits your life.</p>{btn('training.html','FIND YOUR TRAINING STYLE')}</div></div></section>
<section class="feature-section about-feature"><div class="feature-photo">{pic('conditioning','Concept photo of athlete in conditioning session')}<span class="feature-tag"><i></i>INTENTIONAL TRAINING</span></div><div class="feature-content reveal">{micro('02 / WHAT WE VALUE')}<h2>STRONG<br>TOGETHER.</h2><div class="value-list"><div><h3>Every body belongs.</h3><p>Different experience levels and backgrounds, one shared space.</p></div><div><h3>Progress, not pressure.</h3><p>Train with purpose. Take your time. Build the basics.</p></div><div><h3>Coaching with intention.</h3><p>Get guidance when you need it and independence when you're ready.</p></div></div></div></section>
<section class="section wrap">{section_head('03 / A DESIGN CONCEPT','REAL EXPERIENCE.<br>ILLUSTRATIVE CONTENT.','This is a reusable gym website concept. It is not a working facility, and no actual membership or booking is offered.') }<div class="simple-callout reveal"><div><h3>Explore the website as if you were a new member.</h3></div><div><p>Discover programs, compare the example membership plans, or preview a trial enquiry without sharing personal information.</p>{btn('trial.html','PREVIEW THE EXPERIENCE')}</div></div></section>{cta()}'''

def trial():
    return page_hero('07 / FIRST VISIT','LET’S GET<br><em>TO WORK.</em>','Explore how a first-visit enquiry could work. This website is a concept; use the sample form to preview the experience.')+f'''
<section class="section wrap trial-section"><div class="trial-layout">
<div class="trial-side reveal">{micro('01 / FIRST SESSION')}<h2>YOUR<br>FIRST MOVE.</h2><p>Choose a training style and preferred day to see what a real gym’s enquiry flow could look like.</p><div class="visit-steps"><div><span>01</span><div><h3>Pick a training style</h3><p>Choose the session that interests you.</p></div></div><div><span>02</span><div><h3>Choose a time</h3><p>Tell the gym about your preferred visit.</p></div></div><div><span>03</span><div><h3>Preview your enquiry</h3><p>See a local summary, without sending it.</p></div></div></div>{pic('coaching','Concept photo of a trainer introducing a member','trial-photo')}</div>
<div class="form-panel reveal"><span class="mini-label">TRIAL SESSION · DEMO FORM</span><h2>PLAN YOUR<br>FIRST SESSION.</h2><p class="form-note"><i></i> Demonstration only. Please use fictional details. Nothing is submitted, stored or sent.</p>
<noscript><p class="form-note">This local preview needs JavaScript. Nothing can be submitted without it.</p></noscript><form id="trial-form" autocomplete="off">
<fieldset disabled class="trial-fields"><legend class="sr-only">Local preview fields</legend><div class="form-grid">
<label><span>YOUR SAMPLE NAME *</span><input id="trial-name" name="name" placeholder="e.g. Alex" autocomplete="off" maxlength="70" required></label>
<label><span>TRAINING EXPERIENCE *</span><select id="trial-experience" name="experience" required><option value="">Select experience</option><option>New to training</option><option>Some experience</option><option>Regular gym member</option></select></label>
<label><span>TRAINING STYLE *</span><select id="trial-program" name="program" required><option value="">Select training type</option><option value="Strength">Strength Training</option><option value="Conditioning">HIIT & Conditioning</option><option value="Coaching">Personal Coaching</option><option value="Mobility">Mobility & Recovery</option><option value="Intro">Introductory Visit</option></select></label>
<label><span>PREFERRED DAY *</span><select id="trial-day" name="day" required><option value="">Select day</option>{''.join(f'<option>{d}</option>' for d in ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'])}</select></label>
<label><span>PREFERRED TIME *</span><select id="trial-time" name="time" required><option value="">Select time</option><option>Morning (6–10 AM)</option><option>Daytime (10 AM–4 PM)</option><option>Evening (4–9 PM)</option></select></label>
<label><span>MEMBERSHIP INTEREST</span><select id="trial-plan" name="plan"><option value="">Not sure yet</option><option>Open Gym</option><option>All Access</option><option>Coached</option></select></label>
</div>
<label class="checkbox-label"><input type="checkbox" id="demo-agree" required><span>I understand this is only a concept preview. No session will be booked.</span></label>
<button class="button button-primary full-button" type="submit">PREVIEW MY ENQUIRY {ARROW}</button>
<p class="caption" id="form-message" aria-live="polite"></p>
</fieldset></form>
<div id="trial-summary" class="trial-summary" hidden tabindex="-1"><span class="mini-label">PREVIEW COMPLETE · NOT SENT</span><h3 id="summary-title">Your example visit</h3><dl id="summary-details"></dl><p>This is how your enquiry could appear to a real gym. No data was transmitted, and no visit is booked.</p><button type="button" class="button button-secondary" id="edit-trial">EDIT PREVIEW</button></div>
</div></div></section>
<section class="section border-section"><div class="wrap">{section_head('02 / BEFORE YOU GO','A FIRST VISIT<br>MADE SIMPLE.','Sample first-session information for new members.') }<div class="amenities-grid reveal"><div><strong>01</strong><h3>Bring the basics</h3><p>Comfortable workout clothes, shoes and a water bottle.</p></div><div><strong>02</strong><h3>Arrive a little early</h3><p>Make time for an introductory chat and a look around.</p></div><div><strong>03</strong><h3>Ask questions</h3><p>Talk about your goals, experience and any accessibility needs.</p></div><div><strong>04</strong><h3>Train at your pace</h3><p>Get familiar with the space before building intensity.</p></div></div></div></section>'''

pages=[('index.html','Train with purpose','A premium fitness club website concept.',home),('training.html','Training and classes','Explore training programs and an illustrative class schedule.',training),('coaches.html','Coaching','Explore sample coach profiles and a personal training approach.',coaches),('facilities.html','Facilities','Explore illustrative strength, conditioning, cardio and recovery zones.',facilities),('membership.html','Membership','Compare sample membership plans and features.',membership),('gallery.html','Gallery','Explore concept imagery of a modern gym.',gallery),('about.html','About the club','A purposeful approach to training in a fitness club concept.',about),('trial.html','Plan a trial','Preview the trial enquiry experience. No data is sent.',trial)]
for filename,title,description,fn in pages:
    (ROOT/filename).write_text(template(filename,title,description,fn()),encoding='utf8')
