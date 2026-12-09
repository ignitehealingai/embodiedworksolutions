"""Rebuild of the Embodied Work Solutions site (Nov 29, 2026).
Every page is generated from this one file: one head, one nav, one footer, one stylesheet.
Rule: each idea appears in exactly one place."""
import os, hashlib  # run: python3 tools/build-site.py
CSS_V = hashlib.md5(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "site.css"), "rb").read()).hexdigest()[:8]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
SITE = 'https://embodiedworksolutions.com/'
EMAIL = 'connect@embodiedworksolutions.com'

def mail(subject):
    from urllib.parse import quote
    return f'mailto:{EMAIL}?subject={quote(subject)}'

def head(title, desc, path):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title}</title>
<meta name="description" content="{desc}" />
<link rel="canonical" href="{SITE}{'' if path == 'index.html' else path}" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Embodied Work Solutions" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{desc}" />
<meta property="og:url" content="{SITE}{'' if path == 'index.html' else path}" />
<meta property="og:image" content="{SITE}assets/share-forest-3.jpg" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="Embodied Work Solutions: an outside perspective, a practical plan, a partner in getting it done, over a green forest" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:image" content="{SITE}assets/share-forest-3.jpg" />
<link rel="icon" type="image/webp" href="assets/leaf.webp" />
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500;1,700&amp;family=Lato:wght@400;700&amp;display=swap" rel="stylesheet" />
<link rel="stylesheet" href="assets/site.css?v={CSS_V}" />
<script>document.documentElement.classList.add('js');</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

NAV_ITEMS = [('index.html', 'Home'), ('who-i-work-with.html', 'Who I work with'), ('ai.html', 'Staying human with AI'), ('about.html', 'About'), ('index.html#contact', 'Free consultation')]

def nav(cur):
    c = lambda f: ' aria-current="page"' if f == cur else ''
    desk = ''.join(f'\n      <li><a href="{f}"{c(f)}>{l}</a></li>' for f, l in NAV_ITEMS[1:4])
    mob = ''.join(f'\n      <li><a href="{f}"{c(f)}>{l}</a></li>' for f, l in NAV_ITEMS)
    return f'''<nav aria-label="Main">
  <div class="wrap">
    <a href="index.html" class="brand" aria-label="Embodied Work Solutions, home"><img src="assets/leaf.webp" alt="" width="96" height="109" /><span>Embodied Work<br><em>Solutions</em></span></a>
    <ul class="nav-links">{desk}
      <li><a href="index.html#contact" class="btn">Free consultation ↗</a></li>
    </ul>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Open menu"><span></span><span></span><span></span></button>
  </div>
  <div class="mobile-menu" id="mobile-menu" hidden>
    <ul>{mob}
    </ul>
  </div>
</nav>
'''

FOOT = f'''<footer>
  <div class="wrap">
    <p class="wordmark">Embodied Work Solutions</p>
    <p class="tagline">An outside perspective. A practical plan. A partner in getting it done.</p>
    <div class="foot-row">
      <span><a href="mailto:{EMAIL}">{EMAIL}</a></span>
      <div class="foot-links">
        <a href="who-i-work-with.html">Who I work with</a><a href="ai.html">Staying human with AI</a><a href="about.html">About</a><a href="index.html#contact">Free consultation</a>
        <a href="https://cracksandseeds.substack.com/" target="_blank" rel="noopener">Writing: Cracks &amp; Seeds</a>
      </div>
      <span>© 2026 Embodied Work Solutions, LLC</span>
    </div>
  </div>
</footer>
<script>
(function () {{
  var b = document.querySelector('.menu-toggle'), m = document.getElementById('mobile-menu');
  if (b && m) {{
    var set = function (o) {{ b.setAttribute('aria-expanded', String(o)); b.setAttribute('aria-label', o ? 'Close menu' : 'Open menu'); m.hidden = !o; }};
    b.addEventListener('click', function () {{ set(b.getAttribute('aria-expanded') !== 'true'); }});
    m.addEventListener('click', function (e) {{ if (e.target.closest('a')) set(false); }});
    document.addEventListener('keydown', function (e) {{ if (e.key === 'Escape' && !m.hidden) {{ set(false); b.focus(); }} }});
  }}
  var f = document.querySelectorAll('.lens-pair .focus');
  if (!f.length) return;
  if (!('IntersectionObserver' in window)) {{ f.forEach(function (el) {{ el.classList.add('in-focus'); }}); return; }}
  var io = new IntersectionObserver(function (es) {{
    es.forEach(function (e) {{ if (e.isIntersecting) {{ e.target.classList.add('in-focus'); io.unobserve(e.target); }} }});
  }}, {{ threshold: 0.45 }});
  f.forEach(function (el) {{ io.observe(el); }});
}})();
</script>
</body>
</html>
'''

def bg(img, a=0.6, b=0.55, rgb='8,51,38'):
    return f'style="background-image:linear-gradient(rgba({rgb},{a}),rgba({rgb},{b})),url(assets/photos/{img})"'

def page_hero(img, eyebrow, h1, lede, extra='', figure=''):
    return f'''<header class="photo-hero page-hero" {bg(img, .68, .62)}>
  <div class="wrap grid">
    <div>
      <p class="eyebrow">{eyebrow}</p>
      <h1>{h1}</h1>
      <p class="lede">{lede}</p>{extra}
    </div>
    {figure}
  </div>
</header>
'''

def cta_band(h2, btn='Schedule a free consultation', href='index.html#contact'):
    return f'''<section class="cta-band">
  <div class="wrap narrow">
    <h2>{h2}</h2>
    <div class="actions"><a href="{href}" class="btn light">{btn} ↗</a></div>
  </div>
</section>
</main>
'''

def write(path, title, desc, body, extra_head=''):
    html = head(title, desc, path).replace('</head>', extra_head + '</head>') + nav(path) + body + FOOT
    open(OUT + path, 'w', encoding='utf-8').write(html)
    print('wrote', path, len(html))

HELP_SEC = f'''<section class="band help" id="help">
  <div class="wrap">
    <h2 class="sr-only">How I can help</h2>
    <div class="halves">
      <article class="half" id="individuals">
        <img src="assets/photos/entrepreneur-messy-middle.webp" style="object-position:50% 0%" alt="A woman at her desk with a hand pressed to her forehead, looking down at her laptop" loading="lazy" width="1200" height="900" />
        <div class="body">
          <h3 class="title">For Individuals</h3>
          <p class="subhead">Another brain, another set of eyes, another pair of hands.</p>
          <ul class="types">
            <li><span class="who">The overwhelmed entrepreneur</span><span class="q">What could you accomplish if you didn’t have to do it all yourself?</span>We turn the idea into a plan and work through it together.</li>
            <li><span class="who">The person with scattered systems</span><span class="q">Are your tools working together, or are you holding everything together?</span>We connect, organize, simplify, and automate.</li>
            <li><span class="who">The AI-curious</span><span class="q">Curious about AI, but not sure where to start?</span>We learn by doing, at your pace, with examples from your own life.</li>
            <li><span class="who">Bringing your vision to life</span><span class="q">What idea have you been sitting on for way too long?</span>Let’s turn it into something real. Big or small, work or personal: a business plan, a client onboarding process, organizing, sorting, and tagging your digital files, a book project, a care plan for an aging parent, a meal plan that fits your week. Not sure it counts? Ask.</li>
          </ul>
          <p class="why"><span class="why-label">From my writing</span>Why I start with the system, not with blame: when things keep falling through the cracks, it’s usually the setup, not you. I wrote about that in <a href="https://cracksandseeds.substack.com/p/cracks-and-seeds-19-when-the-system" target="_blank" rel="noopener">When the System Silences the Signal</a>.</p>
          <div class="foot"><a href="index.html#contact" class="btn warm">Get your time back ↗</a></div>
        </div>
      </article>
      <article class="half org" id="organizations">
        <img src="assets/photos/organizational-change-team.webp" alt="A team’s hands placing colorful sticky notes on a large printed journey map" loading="lazy" width="1200" height="900" />
        <div class="body">
          <h3 class="title">For Organizations</h3>
          <p class="subhead">Technology creates real value when people can actually use it.</p>
          <ul class="types">
            <li><span class="who">The leader bringing in AI</span><span class="q">Is your team using the new tools, or working around them?</span>AI readiness, training, and rollout plans people actually follow.</li>
            <li><span class="who">The team in the middle of a change</span><span class="q">Is your team on board with the change, or just going along with it?</span>We help people make a real, personal connection to what’s in it for them.</li>
            <li><span class="who">The project that keeps stalling</span><span class="q">What’s really slowing it down?</span>We find the resistance and tackle it head-on, so your project moves forward.</li>
            <li><span class="who">The team running on empty</span><span class="q">Do your meetings leave people clearer, or more drained?</span>Training built on <a href="about.html#rcsd">Regulation-Centered System Design™</a>: meeting rhythms, feedback norms, and short resets that help people think clearly together.</li>
          </ul>
          <p class="why"><span class="why-label">From my writing</span>Why the body is part of how I lead change: hesitation is information, and the rooms we build either support people or strain them. I wrote about learning this through improv in <a href="https://cracksandseeds.substack.com/p/cracks-and-seeds-18-practicing-leadership" target="_blank" rel="noopener">Practicing Leadership in a Zoo</a>.</p>
          <div class="foot"><a href="{mail('Organizational consulting inquiry')}" class="btn">Bring everyone along ↗</a></div>
        </div>
      </article>
    </div>
    <p class="note">Photos are illustrative, not actual clients.</p>
  </div>
</section>

'''

# =====================================================================
# HOME: recognition → perspective → what I do → first step → invitation
# =====================================================================
home = f'''<header class="photo-hero home-hero" id="top" {bg('header-home.webp', .58, .52)}>
  <div class="wrap">
    <h1>You’re doing the work of five people. <em>Let’s fix that.</em></h1>
    <p class="lede">An outside perspective. A practical plan. A partner in getting it done.</p>
    <div class="actions">
      <a href="index.html#contact" class="btn warm">Book your free consult ↗</a>
      <a href="who-i-work-with.html" class="btn ghost">See how I can help</a>
    </div>
  </div>
</header>

<main id="main">

<section class="photo-hero band vacation" {bg('relief.webp', .52, .58, '12,22,18')}>
  <div class="wrap">
    <h2>When was the last time your mind <em>took a vacation?</em></h2>
    <p class="sub">Even when you’re not working, part of your brain is still holding everything.</p>
    <div class="tired-box">
      <h3>What are you tired of?</h3>
      <ul class="tired-list">
        <li>Hunting for a document you know you already have</li>
        <li>Apps that don’t talk to each other</li>
        <li>Putting off the same project month after month</li>
        <li>Your business depending on you remembering everything</li>
        <li>Wondering if you’re falling behind on AI</li>
        <li>Being the one holding all the pieces together</li>
      </ul>
      <p class="answer">Let’s do something about it.</p>
    </div>
  </div>
</section>

<section class="band lens" id="lens">
  <div class="wrap">
    <p class="eyebrow">From the trenches to the overlook</p>
    <h2>It’s hard to see the whole picture when you’re standing in the middle of it.</h2>
    <div class="lens-pair">
      <figure>
        <img src="assets/photos/ease.webp" alt="A path running between tall trees inside a green forest" loading="lazy" width="900" height="675" />
        <figcaption><strong>In the trenches</strong>You see the next tree, and the next one, and the next.</figcaption>
      </figure>
      <div class="lens-arrow" aria-hidden="true">
        <span>Forward,<br>together</span>
        <svg viewBox="0 0 140 100" width="140" height="100"><path d="M10 82 C 48 82, 74 64, 108 30" fill="none" stroke="currentColor" stroke-width="10" stroke-linecap="round"/><path d="M84 18 L128 10 L118 54 Z" fill="currentColor" stroke="currentColor" stroke-width="4" stroke-linejoin="round"/></svg>
      </div>
      <figure class="focus">
        <img src="assets/photos/clarity.webp" alt="A wide view from a mountain overlook: forested ridges stretching to the horizon" loading="lazy" width="900" height="675" />
        <figcaption><strong>At the overlook</strong>You see the shape of the land, and where the paths actually lead.</figcaption>
      </figure>
    </div>
    <p class="body">You’ve probably had a friend sort out in thirty minutes something you’d been struggling with for weeks. That’s the power of an outside view. But a friend comes with history, opinions, and their own stake in what you decide. I bring a fresh perspective with no strings attached. I spot how the pieces connect, what’s really in the way, and what needs to happen first.</p>
    <p class="serif-line">I don’t just help you figure it out. I help you do it.</p>
  </div>
</section>

<section class="band start" id="start">
  <div class="wrap start-split">
    <div>
      <p class="eyebrow">How we start</p>
      <h2>Where are you right now?</h2>
      <ol class="start-steps">
        <li><strong>Just curious?</strong> Your first conversation is free. <a class="more" href="#contact">Start there ↓</a></li>
        <li><strong>Ready to dig in?</strong> Finding the Start Button is where our work begins.</li>
        <li><strong>Then it’s your call.</strong> Take your next step on your own, or I’ll prepare a proposal for what working together could look like.</li>
      </ol>
    </div>
    <article class="path ready">
      <p class="tag">Finding the Start Button · $99</p>
      <h3>Ready to start the work?</h3>
      <p>In 90 minutes we get clear on your goals, what’s in the way, and where to begin. You walk away with a clear next step, whether you take it on your own or we work on it together. Online or in person.</p>
      <a href="{mail('Finding the Start Button session')}" class="btn warm">Find your start button ↗</a>
    </article>
  </div>
</section>

<section class="photo-hero page-hero home-contact" id="contact" {bg('header-contact.webp', .68, .62)}>
  <div class="wrap grid">
    <div>
      <p class="eyebrow">Free consultation</p>
      <h2>Your first conversation <em>is free.</em></h2>
      <p class="lede">Tell me what’s going on, and we’ll figure out together whether I can help.</p>
      <div class="actions"><a href="{mail('Free consultation')}" class="btn warm">Schedule now ↗</a></div>
      <p class="fine">Online, or in person around the Triangle. Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p class="refer">Know someone who could use this? <a href="{mail('A referral')}">Send them my way.</a></p>
    </div>
    <figure><img src="assets/photos/contact-conversation.webp" alt="Two women talking at a small table by a sunny window" width="1200" height="900" loading="lazy" /></figure>
  </div>
</section>
</main>
'''
ld = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"ProfessionalService","name":"Embodied Work Solutions","url":"https://embodiedworksolutions.com/","email":"connect@embodiedworksolutions.com","image":"https://embodiedworksolutions.com/assets/share-forest-3.jpg","description":"Business systems consulting, project management, AI education and adoption, organizational change management, and hands-on implementation for individuals, small businesses, and organizations.","areaServed":[{"@type":"Place","name":"Chapel Hill, NC"},{"@type":"Place","name":"Research Triangle, North Carolina"},{"@type":"Place","name":"Online"}]}
</script>
'''
write('index.html', 'Embodied Work Solutions · Business, Technology &amp; AI Consulting · Chapel Hill &amp; the Triangle',
      'You’re doing the work of five people. Let’s fix that. Business systems, project management, and AI support for individuals, small businesses, and organizations, online and around the Triangle, NC.',
      home, ld)

# =====================================================================
# HOW IT WORKS: the process, the body, what it produces, cost, questions
# =====================================================================
steps = [
    ('experience-recognition.webp', 'A young man in glasses rubbing his temples in front of his laptop',
     'You need a team.', 'Tell me what’s going on in a free consultation: what you’re trying to do, where you’re stuck, what you’ve tried.'),
    ('experience-perspective.webp', 'A glass lens ball held up to a mountain view; through it, forested ridges stand sharp and clear',
     'Let’s bring it into focus.', 'We find what’s connected and what’s really in the way, then agree on what we’ll do and what it costs.'),
    ('experience-action.webp', 'Two women laughing together as they work through something on a laptop',
     'Now let’s get to work.', 'We make decisions, build the plan, set up the technology, organize the information, and move it forward.'),
    ('finally-able-to-exhale.webp', 'A smiling woman leaning back with her hands behind her head, a steaming mug beside her laptop',
     'Imagine being able to exhale.', 'We check what’s working and adjust, using my Scrum for One™ method: one running list, regular check-ins, small changes.'),
]
steps_html = ''.join(f'''
      <li><img src="assets/photos/{i}" alt="{a}" loading="lazy" width="800" height="1000" /><div class="txt"><span class="num">STEP {n}</span><h3>{h}</h3><p>{p}</p></div></li>'''
                     for n, (i, a, h, p) in enumerate(steps, 1))
verbs = [
    ('CONNECT', 'Connect your scattered email and calendars.', 'Bring accounts, calendars, documents, and apps into one setup that makes sense, so you stop switching between systems and stop missing things.'),
    ('ORGANIZE', 'Create structure out of disorganization.', 'Sorting, tagging, and making things easy to find. A searchable library or knowledge base means no more hunting for information you know you already have.'),
    ('SIMPLIFY', 'Cut what’s creating extra work.', 'Unneeded steps, duplicate data entry, overlapping subscriptions, confusing processes. Fewer things to track, and less to pay for.'),
    ('AUTOMATE', 'Take repetitive tasks off your plate.', 'Templates, integrations, workflows, and AI-assisted steps where they genuinely fit, so your time goes to the work that needs you.'),
    ('FOCUS', 'Turn your ideas into an actionable plan.', 'What matters most, what’s in the way, what comes first, and where your energy counts. A business plan, a project roadmap, or a content schedule you can actually follow.'),
    ('BUILD', 'Build what your next stage needs.', 'Plans, systems, resources, simple tools, marketing graphics, and workflows that support where you’re headed.'),
    ('COMPARE', 'Compare software before you commit.', 'Make an informed choice without spending hours researching every tool, and stop paying for ones you don’t need.'),
    ('IMPLEMENT', 'Move an unfinished project forward.', 'Not just recommendations. We find where it’s stuck and put the solution into practice, step by step, until it’s working.'),
]
verbs_html = ''.join(f'\n      <div class="verb"><span class="v">{v}</span><div><h3>{h}</h3><p>{p}</p></div></div>' for v, h, p in verbs)
faq = [
    ('What happens after our first conversation?', 'If it feels like a fit, we start with Finding the Start Button. In 90 minutes we get clear on your goals and your next step. From there, you can take it on your own, or I’ll prepare a proposal to make sure we’re aligned on your goals, our plan, and any assumptions. Projects are scoped and agreed on before we start, so there are no surprises.'),
    ('What does “embodied” mean?', 'It means we pay attention to your body, not just your to-do list. Your energy, your stress, and the moments you tense up or light up all tell us something. Every session starts with a few minutes to get grounded and present, and we use what your body tells us to build plans you can actually live with.'),
    ('I’ve started and stopped this before. Is that a problem?', 'Not at all. Most people come to me after a few false starts. We look at what got in the way and build a plan that fits your life this time. And if life gets in the way partway through, we adjust or pause. Pausing isn’t failing.'),
    ('Will you do the work for me, or teach me to do it?', 'Either, or both. Sometimes I build it, sometimes we build it together, and sometimes I guide you through it. Either way, you leave understanding it and able to keep it going.'),
    ('Does this work for neurodivergent folks?', 'A lot of what we do is the hard part of starting: getting going, breaking big goals into steps, keeping track of the pieces, and holding priorities when life gets full. That’s why this approach often clicks for neurodivergent folks.'),
]
faq_html = ''.join(f'\n    <details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
how = page_hero('header-how.webp', 'How it works', 'From stuck to moving.',
                'What working together looks like, what it can produce, and what it costs.',
                figure='<figure><img src="assets/photos/how-it-works-team.webp" alt="A group of women talking together around a conference table" width="1200" height="900" fetchpriority="high" /></figure>') + f'''
<main id="main">

<section class="band" id="steps">
  <div class="wrap">
    <p class="eyebrow">Four steps</p>
    <h2>Simple, and built for action.</h2>
    <ol class="steps">{steps_html}
    </ol>
    <p class="ownership"><strong>You stay in charge.</strong> Your goals, decisions, and projects stay yours. I bring perspective, structure, and hands-on help, so you can act on them with more support and more room to think.</p>
  </div>
</section>

<section class="band dark" id="body">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Every session</p>
      <h2>We start in the body.</h2>
      <p>Learning new things and solving problems go better when you’re present and settled.</p>
      <ul class="bullets">
        <li><strong>Arrive.</strong>A few minutes of grounding and breath to get centered.</li>
        <li><strong>Notice.</strong>We pay attention to what your body is telling you as we work: held breath, tension, fatigue.</li>
        <li><strong>Adjust.</strong>When your body says slow down or take a break, we listen. The work goes better for it.</li>
      </ul>
    </div>
    <figure><img src="assets/photos/exhale.webp" alt="Autumn leaves resting on still water, the sky reflected among them" loading="lazy" width="900" height="675" /></figure>
  </div>
</section>

<section class="band accomplish" id="accomplish">
  <div class="wrap">
    <p class="eyebrow">What we could accomplish together</p>
    <h2>Concrete help. Things you can point to.</h2>
    <p class="lede">Each one starts with your situation, not a template.</p>
    <div class="verbs">{verbs_html}
    </div>
  </div>
</section>

<section class="band" id="ways">
  <div class="wrap">
    <p class="eyebrow">Ways to work together</p>
    <h2>Just enough support for what you need.</h2>
    <div class="cards3">
      <div class="card feature"><span class="tag">Start here</span><h3>Finding the Start Button</h3><p class="cost">$99 · 90 minutes</p><p>We untangle what’s going on and find a practical place to begin.</p></div>
      <div class="card"><span class="tag">Build together</span><h3>A defined project</h3><p class="cost">Priced by project, quoted up front</p><p>A piece of work with a clear finish line.</p></div>
      <div class="card"><span class="tag">Ongoing</span><h3>Partnership</h3><p class="cost">Hourly, or a monthly package</p><p>Bigger projects, organizational engagements, team rollouts, or continuing support.</p></div>
    </div>
    <p class="muted" style="margin-top:1.5rem">The first conversation is free. Nothing starts until you’ve agreed to the cost. Invoices go through Wave.</p>
  </div>
</section>


''' + cta_band('What would you love to stop talking about and start doing?')
write('how-it-works.html', extra_head='<meta name="robots" content="noindex" />\n', title='How It Works · Process, Pricing &amp; What We Could Accomplish · Embodied Work Solutions',
      desc='How working together goes: a free consultation, a clear focus, hands-on work, and regular check-ins.', body=how)

# =====================================================================
# USING AI: why a person, real examples, commitments, questions
# =====================================================================
stories = [
    ('Getting unstuck in a brainstorm', 'When I’m stuck, I talk the tangle through with ChatGPT, ask it to reflect back what it hears, and push on ideas I’m not sure about. The ideas stay mine; AI helps me see them more clearly. More in <a href="https://cracksandseeds.substack.com/p/ai-as-structured-reflection" target="_blank" rel="noopener">AI as Structured Reflection</a>.', 'Getting past the blank page on a plan, a project, or a big decision.'),
    ('Building my own apps', 'I use Claude to build apps around how we actually live. Two recent examples: a habit tracker designed around how my brain and body work, and a math practice app made for how one of my kids learns. I wrote about building it in <a href="https://cracksandseeds.substack.com/p/cracks-and-seeds-24-inside-the-lab" target="_blank" rel="noopener">Inside the Lab: How I Write With AI</a>.', 'A tool shaped and customized around your needs, instead of a generic app.'),
    ('Learning something new', 'When I started learning to play new instruments, AI became a patient practice partner. I asked it to explain what I didn’t understand by connecting it to things I already knew, as many times as I needed, and it helped me plan practice around the time I actually had.', 'Learning anything new with a guide that never runs out of patience.'),
    ('Prioritizing my work day', 'At work, with my careful oversight and guidance, Copilot pulls together my relevant chats, emails, calendar events, meeting notes, and project context. It helps me quickly prioritize my next steps, first thing in the morning and throughout the day.', 'Starting the day knowing what matters, instead of digging through notes and email.'),
]
stories_html = ''.join(f'\n      <article class="story"><h3>{t}</h3><p>{p}</p><p class="for"><strong>For you:</strong> {f}</p></article>' for t, p, f in stories)
aifaq = [
    ('Do I have to use AI?', 'No. You’re always the one deciding, including where AI doesn’t belong.'),
    ('What happens to what I type into AI?', 'With most commercial tools, what you type may be kept or used to train future models, so I won’t promise “safe.” I’ll show you how to check what a tool keeps, help you decide what to share and what should stay yours, and point you to tools that run on your own computer when the work is tender or unfinished.'),
    ('Can I trust what it tells me?', 'Not blindly. AI can be wrong and sound completely sure. You’ll practice checking it, so the judgment stays with you. I wrote about questioning what it gave me in <a href="https://cracksandseeds.substack.com/p/cracks-and-seeds-26-why-i-used-ai" target="_blank" rel="noopener">Why I Used AI to Help Me With My Homework</a>.'),
    ('What about bias?', 'Bias in AI isn’t a glitch. It reflects whose stories got recorded and whose didn’t. We practice noticing where a tool flattens or misses people, and pushing back when it does. I wrote about what this looks like up close in <a href="https://cracksandseeds.substack.com/p/cracks-and-seeds-10-living-beyond" target="_blank" rel="noopener">Living Beyond the Statistical Norm</a>.'),
    ('What about the climate cost, and jobs?', 'Both are real. Data centers use a lot of energy, and some jobs are already changing or disappearing, often for the people with the least say. I won’t smooth that over. I also don’t think stepping away is the answer. When more of us understand how AI works and where it fails, more of us can push for the choices that make it less harmful: better guardrails, fairer use, and people in the room when it’s built. Using it with care means deciding where it’s worth the cost. I write about both in <a href="https://cracksandseeds.substack.com/p/cracks-and-seeds-23-before-you-decide" target="_blank" rel="noopener">Before You Decide You’re Against AI</a>.'),
    ('I’m skeptical of AI. Is this for me?', 'Yes. Especially you. The people who feel what’s wrong before they can name it are exactly who should be in the room. I wrote <a href="https://cracksandseeds.substack.com/p/cracks-and-seeds-23-before-you-decide" target="_blank" rel="noopener">Before You Decide You’re Against AI</a> with you in mind.'),
]
aifaq_html = ''.join(f'\n    <details><summary>{q}</summary><p>{a}</p></details>' for q, a in aifaq)
ai = page_hero('ai.webp', 'Staying human with AI', 'Let’s take the mystery out of AI.',
               'I help you learn what AI can really do for you, step by step and with no judgment. I also help teams start using it well. You stay in charge of the choices that matter.',
               extra='\n      <div class="actions"><a href="index.html#contact" class="btn warm">Bring me your AI questions ↗</a></div>',
               figure='<figure><img src="assets/photos/home-ageing-better.webp" style="object-position:center 25%" alt="A woman with white hair and glasses smiles while talking on the phone at an outdoor table, her laptop open in front of her" width="960" height="1200" fetchpriority="high" /></figure>') + f'''
<main id="main">

<section class="band" id="why-learn">
  <div class="wrap two-col">
    <div>
      <p class="eyebrow">Why learn it</p>
      <h2>AI is becoming the new Google.</h2>
      <p class="lede">When Google was new, people had real fears about it, and some of them were right. Now “Did you google it?” is the first thing we ask when someone doesn’t know how to do something.</p>
      <p class="muted">AI is moving the same way. It has real problems. It also has real benefits. You don’t have to love it to learn how it works. Knowing how it works helps you keep up as the world changes, and lets you join the conversation about AI from your own lived experience, not just the headlines.</p>
    </div>
    <div>
      <h3>What it’s actually good for, used well</h3>
      <ul class="qlist">
        <li>Turning a messy pile of notes into a plan</li>
        <li>Explaining something confusing in plain language</li>
        <li>Drafting the email you’ve been avoiding</li>
        <li>Summarizing long documents or meeting notes</li>
        <li>Comparing options before you decide</li>
        <li>Practicing a hard conversation before you have it</li>
        <li>Turning a rough idea into a first draft</li>
        <li>Refining a checklist or routine you’ll actually follow</li>
      </ul>
    </div>
  </div>
</section>

<section class="band why" id="why-a-person">
  <div class="wrap">
    <p class="eyebrow">Why work with a person</p>
    <h2>AI is a powerful tool. Knowing what to do with it is another thing entirely.</h2>
    <div class="two-col" style="margin-top:2rem">
      <div>
        <p>The hard part usually isn’t getting access to AI. It’s knowing:</p>
        <ul class="qlist">
          <li>which problem to solve, and which tool fits</li>
          <li>how to check the answer, and what’s missing from it</li>
          <li>when an assumption is wrong</li>
          <li>how to turn an answer into something that works</li>
          <li>how to bring a change in so people actually use it</li>
        </ul>
      </div>
      <div>
        <p>I teach AI the way I approach any system: who does it serve, what does it ask of you, and what are you giving up to use it? Sometimes we’ll use AI to help build your solution. Sometimes I’ll recommend something simpler. The goal is to solve the problem, not to use AI for its own sake.</p>
        <p class="serif-line">AI can give you answers. I help you sort through the details and sharpen what you ask, so you get what you’re really after.</p>
        <p style="margin-top:1.25rem">Leading AI adoption across a team? <a class="more" href="who-i-work-with.html#organizations">How I help organizations →</a></p>
      </div>
    </div>
    <div class="two-col grounded" style="margin-top:3rem">
      <div>
        <h3>Staying grounded while you use it</h3>
        <p>AI can quiet the noise or add to it. It can hand you ten answers when you needed one, and it’s easy to keep asking until you’re more scattered than when you started. We practice using it in a way that leaves you clearer, not more overwhelmed:</p>
        <ul class="qlist">
          <li>Know what you came for before you open it</li>
          <li>Ask for one step at a time, not everything at once</li>
          <li>Notice your body: tight shoulders, held breath, “just one more question”</li>
          <li>Stop when you’ve got what you need, or when you’re spinning</li>
          <li>Push back. AI agrees easily, and your no matters</li>
          <li>Take what helps and leave the rest</li>
        </ul>
      </div>
      <div>
        <figure class="grounded-photo"><img src="assets/photos/grounded-roots.webp" alt="A tree’s roots spreading wide across the leaf-covered forest floor" loading="lazy" width="900" height="675" /></figure>
        <h3>More on this from Cracks &amp; Seeds</h3>
        <ul class="res">
          <li><a href="https://cracksandseeds.substack.com/p/the-believable-no" target="_blank" rel="noopener">The Believable No</a>. Consent, repair, and the AI that never refuses us.</li>
          <li><a href="https://cracksandseeds.substack.com/p/cracks-and-seeds-22-i-tried-to-switch" target="_blank" rel="noopener">I Tried to Switch from ChatGPT to Claude</a>. Why different AI tools feel different in the body.</li>
          <li><a href="https://cracksandseeds.substack.com/p/cracks-and-seeds-20-sometimes-its" target="_blank" rel="noopener">Sometimes It’s Just Hummus</a>. AI, overwhelm, and the small pause before I react.</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="band" id="examples">
  <div class="wrap">
    <p class="eyebrow">How I use it in my own life</p>
    <h2>Real examples, not promises.</h2>
    <div class="stories">{stories_html}
    </div>
  </div>
</section>

<div class="nature-break" role="img" aria-label="A creek rushing over rocks through a spring forest, with a redbud blooming above the water"></div>
<section class="band faq" id="questions" style="background:var(--forest-pale)">
  <div class="wrap narrow">
    <p class="eyebrow">The real concerns</p>
    <h2>Questions people ask about AI.</h2>{aifaq_html}
  </div>
</section>

<section class="band" id="learn-on-your-own">
  <div class="wrap">
    <p class="eyebrow">Prefer to learn on your own?</p>
    <h2>Free places to start.</h2>
    <p class="lede">Not everyone wants a person beside them, and that’s okay. These are free, and they’re good.</p>
    <div class="two-col" style="margin-top:1.5rem">
      <div>
        <h3>Independent &amp; responsible AI</h3>
        <ul class="res">
          <li><a href="https://www.elementsofai.com/" target="_blank" rel="noopener">Elements of AI</a> · University of Helsinki. What AI is and isn’t, with no math or coding.</li>
          <li><a href="https://www.humanetech.com/" target="_blank" rel="noopener">Center for Humane Technology</a> · Nonprofit. The bigger questions about AI and what it’s doing to us.</li>
          <li><a href="https://aiforgood.itu.int/" target="_blank" rel="noopener">AI for Good</a> · United Nations (ITU). Free talks on using AI to serve people and the planet.</li>
          <li><a href="https://cracksandseeds.substack.com/" target="_blank" rel="noopener">Cracks &amp; Seeds</a> · My own writing on staying human with AI.</li>
        </ul>
      </div>
      <div>
        <h3>From the companies that make the tools</h3>
        <p class="muted">Good beginner courses. Just know they also teach their own products.</p>
        <ul class="res">
          <li><a href="https://www.anthropic.com/ai-fluency" target="_blank" rel="noopener">AI Fluency: Framework &amp; Foundations</a> · Anthropic (Claude). Working with AI effectively and ethically, about 3–4 hours.</li>
          <li><a href="https://academy.openai.com/" target="_blank" rel="noopener">OpenAI Academy</a> · OpenAI (ChatGPT). Courses and videos for getting started.</li>
          <li><a href="https://www.microsoft.com/microsoft-365/copilot-learning-center" target="_blank" rel="noopener">Copilot Learning Center</a> · Microsoft. Quick ways to start with Copilot, plus free live help.</li>
        </ul>
      </div>
    </div>
  </div>
</section>

''' + cta_band('Curious, skeptical, or somewhere in between?', 'Bring me your AI questions')
write('ai.html', 'Staying Human with AI · Personalized AI Training &amp; Responsible AI Adoption · Embodied Work Solutions',
      'Approachable, personalized AI training and AI adoption support, with honest answers about privacy, trust, and when a simpler tool is better.', ai)

# =====================================================================
# ABOUT: the thread, how I work (RCSD), credentials
# =====================================================================
about = page_hero('header-about.webp', 'About', 'Hi, I’m SK.',
                  'I’m an embodied project manager. I help you get from idea to done, while staying grounded along the way.',
                  figure='<figure class="round"><img src="assets/photos/sk-headshot.webp" alt="SK smiling warmly, with swept-up copper hair and navy glasses, in a navy blazer and light blue shirt" width="720" height="720" fetchpriority="high" /></figure>') + f'''
<main id="main">

<section class="band" id="thread">
  <div class="wrap split thread-split">
    <div>
      <p class="eyebrow">The common thread</p>
      <h2>I see how things connect.</h2>
      <p>Whether I’m leading a technology rollout, sitting with a friend in a hard moment, teaching someone a new tool, or building an app for one of my kids, the work comes down to the same things: noticing what’s really happening, making connections, finding what’s in the way, and taking the next step together.</p>
      <p>For more than twenty years I’ve done that work in a lot of different rooms: as a project manager, business analyst, and change leader in technology; through clinical social work training, public health, and DEI work; and through years of practicing and teaching embodiment. For a long time those felt like separate parts of my life. Now I see the thread that runs through all of them: pattern recognition. I notice how people, tools, and systems affect each other, and where a small change will make the biggest difference.</p>
      <p>I’m also a lifelong learner. This past year I taught myself bass and drums well enough to play on stage, and it reminded me what being a beginner really takes: daily practice, visual reminders, small wins, and getting body and mind to work together.</p>
      <p>What I love most is helping people bring their visions to life, find more ease in how they work, and see possibilities they couldn’t see before.</p>
      <h3 class="serif-line">What sets me apart</h3>
      <ul class="heartlist">
        
        <li>I translate between technology and the people using it</li><li>I tune into your body’s signals, like facial expressions, changes in tone, and small gestures that hint at what’s getting in your way</li>
        <li>I help you hold a lot at once, without making you feel behind</li><li>I build the solution with you, and we refine it over time</li><li>I explore resistance with curiosity</li>
      </ul>
    </div>
    <figure class="land"><img src="assets/photos/thread-trunks.webp" alt="Four tree trunks rising from one shared base on a leaf-covered forest floor" loading="lazy" width="1200" height="900" /></figure>
  </div>
</section>

<section class="band" id="rcsd" style="background:var(--forest-pale)">
  <div class="wrap split flip">
    <figure><img src="assets/photos/rcsd-mushrooms.webp" alt="A cluster of mushrooms rising from the forest floor" loading="lazy" width="900" height="1125" /></figure>
    <div>
      <p class="eyebrow">How I work</p>
      <h2>Regulation-Centered System Design™</h2>
      <p>The idea at the center of my work is simple: systems work when they align with our nervous systems. Every plan, tool, or system we build gets the same test: does it help you stay steady, connected to yourself, and in charge of how you use it?</p>
      <p>We start with you, not your calendar. How you work best, and what helps you feel steady, shapes everything we build.</p>
      <p>I use it with individuals and families, with teams and organizations, and in how I think about designing technology solutions and working with AI.</p>
      <p class="muted" style="margin-top:1rem">Where the framework came from: <a href="https://cracksandseeds.substack.com/p/the-cracks-we-dont-see" target="_blank" rel="noopener">The Cracks We Don’t See</a> on Cracks &amp; Seeds.</p>
    </div>
  </div>
  <div class="wrap">
    <p class="serif-line principles-lead">People first. Tools second.</p>
    <ul class="principles">
      <li><strong>Body before system.</strong> Our energy and focus rise and fall. We plan for that instead of fighting it.</li>
      <li><strong>Friction is information.</strong> When a system keeps breaking down, it tells us what to change, not what’s wrong with you.</li>
      <li><strong>We steady each other.</strong> Working side by side and checking in makes hard things easier. We settle faster in good company.</li>
      <li><strong>Data for care, not control.</strong> Your trackers and dashboards are mirrors, not report cards.</li>
      <li><strong>Joy counts.</strong> Small rewards that feel good keep you going longer than willpower does.</li>
      <li><strong>Pausing isn’t failing.</strong> Building something sustainable is success. Stopping on purpose lets you come back.</li>
    </ul>
  </div>
</section>

<section class="band" id="credentials">
  <div class="wrap split">
    <div>
      <h2>My background</h2>
      <p class="lede">You bring your ideas, your knowledge, what you’re great at. I bring the structure to hold it. Together, we alchemize it into what you set out to do.</p>
      <p class="serif-line" style="margin:0 0 1.5rem">Your magic sauce, plus structure.</p>
      <ul class="creds">
        <li><strong>20+ years in project management</strong> · business analysis, change leadership, technology</li>
        <li><strong>3+ years of daily AI use at work</strong> · Copilot, ChatGPT, Claude, Gemini</li>
        <li><strong>Responsible Generative AI</strong> · University of Michigan</li>
        <li><strong>Generative AI for Project Managers</strong> · IBM</li>
        <li><strong>Change Leadership &amp; Organizational Development</strong> · Executive Certificate · Georgetown</li>
        <li><strong>Diversity, Equity &amp; Inclusion</strong> · Executive Certificate · Georgetown · CDE®</li>
        <li><strong>Certified ScrumMaster</strong> (CSM®)</li>
        <li><strong>MSW, BS Business, BA Psychology</strong> · UNC-Chapel Hill</li>
        <li><strong>Founder</strong> · Embodied Work Solutions, LLC</li>
      </ul>
    </div>
    <figure><img src="assets/photos/thrill.webp" alt="A yellow swallowtail butterfly landing on purple blooms" loading="lazy" width="900" height="675" /></figure>
  </div>
</section>

<section class="band faq" id="faq" style="background:var(--forest-pale)">
  <div class="wrap narrow">
    <p class="eyebrow">Questions</p>
    <h2>Questions people ask.</h2>{faq_html}
    <p class="muted" style="margin-top:1.5rem">Questions about AI, privacy, and trust are on the <a href="ai.html#questions">Staying human with AI</a> page.</p>
  </div>
</section>

''' + cta_band('Want to work together?', 'Start with a free call')
write('about.html', 'About SK · Project Manager, Business Analyst &amp; AI Educator · Embodied Work Solutions',
      'I’m SK: a thinking partner and implementation partner with 20+ years in technology, project management, business analysis, and organizational change.', about)

# old URLs keep working

# =====================================================================
# WHO I WORK WITH: individuals and organizations, side by side
# =====================================================================
who = page_hero('header-offerings.webp', 'How I can help', 'Who I work with.',
                'Some people come to me on their own. Some bring their whole team.')
who += '''
<main id="main">

''' + HELP_SEC + cta_band('Not sure where you fit? Let’s talk.', 'Start with a free call')
write('who-i-work-with.html', 'Who I Work With · Support for Individuals &amp; Organizations · Embodied Work Solutions',
      'Support for overwhelmed entrepreneurs, people with scattered systems, the AI-curious, and organizations bringing people through technology change and AI adoption.', who)

redirect = '<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>Embodied Work Solutions</title><meta http-equiv="refresh" content="0; url=who-i-work-with.html"><link rel="canonical" href="https://embodiedworksolutions.com/who-i-work-with.html"></head><body><p>This page has moved. <a href="who-i-work-with.html">Continue to Who I work with</a>.</p></body></html>\n'
for p in ('help.html', 'offerings.html'):
    open(OUT + p, 'w', encoding='utf-8').write(redirect)
open(OUT + 'contact.html', 'w', encoding='utf-8').write(redirect.replace('who-i-work-with.html"><link rel="canonical" href="https://embodiedworksolutions.com/who-i-work-with.html', 'index.html#contact"><link rel="canonical" href="https://embodiedworksolutions.com/').replace('<a href="who-i-work-with.html">Continue to Who I work with', '<a href="index.html#contact">Continue to the home page'))
