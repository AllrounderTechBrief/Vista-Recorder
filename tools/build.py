import json,os,html
B='https://vistarecorder.thestreamic.in/';D='2026-12-24'
# Paste checkout links here when they exist; the pages switch from "On sale soon" to Buy buttons.
BUY={'std':'','pro':''}
tr=json.load(open('tr.json'))
def pic(n,alt,sizes,r,cls='shot',lazy=True,h=1000):
    return f'<img class="{cls}" src="{r}a/{n}-1600.webp" srcset="{r}a/{n}-800.webp 800w, {r}a/{n}-1600.webp 1600w" sizes="{sizes}" width="1600" height="{h}" alt="{alt}"{" loading=lazy" if lazy else ""} decoding="async">'
def buy(k,label): return f'<a class="b b1" href="{BUY[k]}">{label}</a>' if BUY[k] else '<a class="b b1" href="mailto:feedback@thestreamic.in?subject=Vista%20Recorder%20beta">Get notified</a>'
app=lambda n,p,u,d:{"@type":"SoftwareApplication","name":n,"operatingSystem":"Windows 10, Windows 11","applicationCategory":"MultimediaApplication","applicationSubCategory":"Screen recorder","url":B+u,"image":B+"a/og.png","screenshot":B+"a/edit-1600.webp","description":d,"offers":{"@type":"Offer","price":p,"priceCurrency":"EUR"}}
def page(path,title,desc,body,ld,r):
    crumbs=[] if not path else [{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Vista Recorder","item":B},{"@type":"ListItem","position":2,"name":title.split(' | ')[0],"item":B+path}]}]
    assert len(title)<=62 and 110<=len(desc)<=160,(title,len(title),len(desc))
    t=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{B+path}">
<meta name="robots" content="index,follow,max-image-preview:large,max-video-preview:-1">
<meta name="theme-color" content="#1d4ed8">
<meta property="og:type" content="website"><meta property="og:site_name" content="Vista Recorder"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{B+path}"><meta property="og:image" content="{B}a/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Vista Recorder zoomed in on a click in a demo recording">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="96x96" href="{r}a/icon-96.png"><link rel="apple-touch-icon" href="{r}a/icon-180.png">
<link rel="preload" href="{r}a/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}a/s.css">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":ld+crumbs},ensure_ascii=False).replace("</","<\\/")}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="w"><a class="logo" href="{r or "./"}"><img src="{r}a/icon-96.png" width="36" height="36" alt="">Vista Recorder</a><nav aria-label="Main"><a href="{r or "./"}#zoom">Features</a><a href="{r}pro/">Pro</a><a href="{r or "./"}#questions">Questions</a><a class="keep" href="{r or "./"}#prices">Prices</a></nav></div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="w"><div><b>Vista Recorder</b><p>A screen recorder and editor for Windows. Screenshots and videos on this site come from the app itself; the trip planner in them is a made-up demo.</p></div><div><b>Guides</b><ul><li><a href="{r}auto-zoom-screen-recorder/">Auto-zoom</a></li><li><a href="{r}edit-video-by-text/">Edit video by text</a></li><li><a href="{r}screen-studio-alternative-windows/">Screen Studio alternative</a></li></ul></div><div><b>Product</b><ul><li><a href="{r or "./"}#prices">Prices</a></li><li><a href="{r}pro/">Vista Recorder Pro</a></li><li><a href="{r}privacy/">Privacy</a></li></ul></div></div></footer>
<script src="{r}a/s.js" defer></script>
</body>
</html>
'''
    os.makedirs('w/'+path,exist_ok=True); open('w/'+path+'index.html','w').write(t)
fill={'um','uh'}
words='\n'.join('<p class="words" style="display:inline">'+' '.join(f'<button type="button" aria-pressed="false" data-s="{w["start"]}" data-e="{w["end"]}"{" class=um" if w["text"].lower().strip(",.") in fill else ""}>{html.escape(w["text"])}</button>' for w in tr['words'][s['wordFrom']:s['wordTo']+1])+'</p>' for s in tr['segments']).replace('<p class="words" style="display:inline">','<span>').replace('</p>','</span>')
faq=[
('When can I get it?','Vista Recorder is coming soon as a free beta, for a limited time. Everything in the beta is free to use.'),
('Is Vista Recorder a subscription?','No. After the beta you pay once: €10 for Vista Recorder or €15 for Vista Recorder Pro. One licence covers two of your own computers.'),
('Which computers does it run on?','64-bit Windows 10 and Windows 11. There is no Mac or Linux version.'),
('Does it put a watermark on my video?','No. Your recordings and exports carry no logo.'),
('Are my recordings uploaded anywhere?','No. They are saved in your Videos folder. The standard edition downloads a speech model once, the first time you transcribe, and sends nothing you record. In Pro, Online AI sends sound or text to Groq only after you turn it on and ask for it.'),
('Can it record sound from the computer and my microphone?','Yes, both at once, each with its own switch and level meter.'),
('Can I use my phone as the camera?','Yes, once your phone is set up as a webcam. Recent Android phones can do this by USB cable or wirelessly with Windows 11. For iPhone, use a webcam app such as Iriun or Camo.'),
('Which file types can it save?','WebM on every PC, MP4 where Windows and your PC support it (the Export window lists what yours can do), and animated GIF.'),
('How long does an export take?','About as long as the video. A ten-minute video takes roughly ten minutes, because the app plays it once while saving.'),
]
q=lambda items:''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in items)
qld=lambda items:{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in items]}
vid=lambda:{"@type":"VideoObject","name":"Auto-zoom in Vista Recorder","description":"A 21-second screen recording after auto-zoom, captions and a background were added in Vista Recorder.","thumbnailUrl":B+"a/after.webp","contentUrl":B+"a/after.mp4","uploadDate":D+"T21:00:00+00:00","duration":"PT21S"}
def demo(r): return f'''<div class="w demo"><div class="screen"><video class="fin" src="{r}a/after.mp4" poster="{r}a/after.webp" muted loop playsinline preload="metadata" width="1280" height="720" aria-label="The same recording after auto-zoom: the view moves in on each click, with captions"></video><video class="raw" src="{r}a/before.mp4" muted loop playsinline preload="metadata" width="1280" height="720" aria-label="A plain screen recording of a trip planner"></video></div>
<div class="sw"><div class="seg" role="group" aria-label="Compare"><button type="button" data-v="raw" aria-pressed="false">Before</button><button type="button" data-v="fin" aria-pressed="true">After</button></div><button type="button" class="plain" id="pp">Pause</button><p class="note">Same recording, both times. The zooms were added with one click.</p></div></div>'''
prices=lambda r:f'''<div class="tw"><table><thead><tr><td><span class="skip">Feature</span></td><th scope="col">Vista Recorder <span class="pr">€10 after beta</span></th><th scope="col">Vista Recorder Pro <span class="pr">€15 after beta</span></th></tr></thead><tbody>
<tr><th scope="row">Record screen, camera and sound</th><td>Yes</td><td>Yes</td></tr>
<tr><th scope="row">Auto-zoom, captions, backgrounds, full editor</th><td>Yes</td><td>Yes</td></tr>
<tr><th scope="row">English transcripts, made on your PC</th><td>Yes</td><td>Yes</td></tr>
<tr><th scope="row">Transcripts in other languages, or translated into English</th><td>No</td><td>Yes, online</td></tr>
<tr><th scope="row">Titles, descriptions, tags and chapters written for you</th><td>No</td><td>Yes, online</td></tr>
<tr><th scope="row">Can anything you record leave your PC?</th><td>No. There is no online AI in this edition.</td><td>Sound or text, only when you turn on Online AI and ask</td></tr>
<tr><td></td><td>{buy("std","Buy for €10")}</td><td>{buy("pro","Buy for €15")}</td></tr></tbody></table></div>
<p class="note" style="margin-top:24px"><b>Before you choose Pro for its online features:</b> they need your own Groq account and key, which are not included. Groq’s terms say users must be 18 or over and that its service is not for consumer use. Groq sets its own limits and prices. Everything else in Pro works without it.</p>'''
home=f'''<div class="hero"><div class="w"><h1>The Windows screen recorder that zooms in for you</h1><p>Record your screen, camera and voice. Vista Recorder finds the moments that matter, moves in on them, and hands you a video people can follow.</p><div class="go"><a class="b w1" href="#prices">Coming soon: free beta for a limited time</a><a class="b w2" href="#record">How it works</a></div></div></div>
{demo('')}
<nav class="tl" aria-label="On this page"><div class="w"><ol><li><a class="c1" href="#record">Record</a></li><li><a class="c2" href="#zoom">Zoom</a></li><li><a class="c3" href="#words">Words</a></li><li><a class="c4" href="#shape">Shape</a></li><li><a class="c5" href="#export">Export</a></li><li class="ph" aria-hidden="true"></li></ol></div></nav>
<section id="record"><div class="w two"><div class="tx"><h2>Pick a window. Press the red button.</h2><p>Record a whole monitor, one app, or a box you draw yourself. Add your camera and it sits in any corner, at the size you like.</p><ul><li>Microphone and computer sound together, with live meters</li><li>Open on your face, then switch to the screen while recording</li><li>Pause or stop from any app with a shortcut</li></ul></div>{pic('record','Vista Recorder ready to record one window with the camera in the corner and sound meters below','(max-width:860px) 92vw, 760px','')}</div></section>
<section id="zoom" class="band"><div class="w"><div class="two" style="align-items:end"><h2>It watched where you clicked</h2><p>One click on Auto-zoom turns your clicks, typing and pauses into smooth camera moves. Every zoom lands on the timeline, so you can drag, soften or delete any of them. <a href="auto-zoom-screen-recorder/">How auto-zoom works</a></p></div><div style="margin-top:48px">{pic('edit','The Vista Recorder editor, zoomed in on a click, with zooms, captions and sound on the timeline','(max-width:1360px) 92vw, 1216px','')}</div></div></section>
<section id="words" class="band v"><div class="w"><div class="two" style="align-items:end"><h2>Cut a word, cut the video</h2><p>Vista Recorder writes down what you said, on your own PC. Remove a word and that moment goes too. Try it: click any word, or clear every “um” at once.</p></div>
<div class="ed" style="margin-top:44px"><p class="words">{words}</p><div class="strip" aria-hidden="true"></div><div class="edr"><button type="button" class="plain" id="um">Remove filler words</button><button type="button" class="plain" id="all">Restore all</button><output id="len" aria-live="polite">22.5 seconds</output></div></div>
<p class="note" style="margin-top:20px">This is a small copy of the real feature. In the app you double-click a word. <a href="edit-video-by-text/">More about editing by text</a></p></div></section>
<section id="shape" class="band s"><div class="w trio"><video src="a/vertical.mp4" poster="a/vertical.webp" muted loop playsinline preload="none" width="540" height="960" aria-label="The same recording cropped to a tall video for Shorts"></video><img class="shot" src="a/background-640.webp" width="640" height="859" loading="lazy" alt="Background and Effects panel replacing the room behind the speaker with a blue studio"><div class="tx" style="align-self:center"><h2>One recording, every shape</h2><p>Turn a wide recording into a tall one for Shorts, Reels or TikTok, or a square for a post. Smart re-frame keeps the action in view.</p><p>Untidy room? Blur it or replace it before you record. Your camera picture is processed on your PC.</p></div></div></section>
<section id="export" class="band o"><div class="w two flip"><div class="tx"><h2>Ready for where it’s going</h2><p>Choose YouTube, Shorts, Teams or GIF and the size is set for you. Your original recording stays untouched.</p><ul><li>No watermark</li><li>Captions in the picture, or as a separate .srt file</li><li>WebM on every PC, MP4 where your PC supports it</li></ul><p class="note">An export takes about as long as the video itself.</p></div>{pic('export','Export window with choices for YouTube, Shorts and Reels, Teams or Slack, and animated GIF','(max-width:860px) 92vw, 760px','',h=1200)}</div></section>
<section class="band"><div class="w"><h2>Your screen is your business</h2><dl class="facts"><div><dt>Saved in your Videos folder</dt><dd>There is no upload step, because there is nowhere to upload to. We run no servers for your recordings.</dd></div><div><dt>No account</dt><dd>Install it and record. No sign-in, no email, no usage tracking, no adverts.</dd></div><div><dt>Clicks, never letters</dt><dd>For auto-zoom it notes where you clicked and that a key was pressed. It does not note which key.</dd></div><div><dt>One download, then offline</dt><dd>The speech model is fetched the first time you transcribe, about 75 MB. After that, built-in transcripts work without the internet.</dd></div></dl></div></section>
<section id="prices"><div class="w"><h2>Coming soon: free beta</h2><p style="margin-top:18px">Vista Recorder is free during the beta, for a limited time. After the beta you pay once, with no subscription, and one licence covers two of your own computers.</p>{prices('')}</div></section>
<section class="band"><div class="w"><h2>When something else suits you better</h2><p style="margin:22px 0 0">Vista Recorder makes polished screen videos on a Windows PC. Choose another tool if you need a Mac app, live streaming, shared links with viewer statistics, or several people editing one video. It does none of those.</p></div></section>
<section id="questions"><div class="w"><h2 style="margin-bottom:26px">Questions</h2>{q(faq)}</div></section>'''
d1="Record your screen, camera and voice on Windows. Auto-zoom follows your clicks, and you cut mistakes by deleting words. Coming soon, free during the beta."
page('','Screen Recorder for Windows with Auto-Zoom | Vista Recorder',d1,home,[{"@type":"WebSite","name":"Vista Recorder","url":B},app('Vista Recorder','10.00','',d1),vid(),qld(faq)],'')
R='../'
def art(path,title,h1,lead,body,desc,ld=[]): page(path,title,desc,f'<div class="w page"><p class="crumb"><a href="../">Vista Recorder</a></p><h1>{h1}</h1><p class="lead">{lead}</p><div class="art">{body}</div></div>',ld,R)
P=lambda n,a:pic(n,a,'(max-width:1160px) 92vw, 1080px',R)
cta='<h2>Try it on your next recording</h2><p>Vista Recorder is coming soon as a free beta for a limited time, on Windows 10 and 11. <a href="../#prices">Compare the two editions</a>.</p>'
art('auto-zoom-screen-recorder/','Auto-Zoom Screen Recorder for Windows | Vista Recorder','A screen recorder that zooms in where you click','Small buttons are hard to see in a full-screen video. Auto-zoom moves the view in when you do something, and back out when you finish.',f'''
<video class="shot" src="../a/after.mp4" poster="../a/after.webp" muted loop playsinline controls preload="metadata" width="1280" height="720" aria-label="A recording after auto-zoom"></video>
<h2>What makes it zoom</h2><p>While you record, the app notes four things: clicks, dragging, bursts of typing, and places where the pointer rests. It never notes which keys you press. When you choose Auto-zoom, moments that are close together become one smooth move, so the picture glides between them instead of bouncing in and out.</p>
<h2>How to use it</h2><ol class="steps"><li>Record your screen as usual.</li><li>Open Edit and choose the recording.</li><li>Click <b>Auto-zoom</b>. Zooms appear on the timeline.</li><li>Use the small arrow beside the button to set the strength (subtle, balanced or aggressive) and how close it goes: 1.5, 2 or 2.5 times.</li><li>Drag a zoom to move it, or delete the ones you don’t want.</li></ol>
{P('edit','Zooms shown as blue shapes on the Vista Recorder timeline')}
<h2>Prefer to say it?</h2><p>The Zoom Assistant takes plain requests such as “zoom in a little at 0:15” or “make it vertical”. It works on your PC and knows a set list of requests; type “help” to see them.</p>
{P('assistant','The Zoom Assistant changing a video to a vertical shape after the request make it vertical')}
<h2>Good to know</h2><ul><li>Auto-zoom needs the pointer information saved with recordings made in Vista Recorder. For a video from another app, you add zooms by hand.</li><li>If part of your screen was small to begin with, zooming makes it larger but cannot add detail. Record at your monitor’s full size.</li></ul>{cta}''',
"See how auto-zoom works in Vista Recorder for Windows: it follows clicks, typing and pauses, then puts every zoom on a timeline you can change.",[vid()])
art('edit-video-by-text/','Edit Video by Deleting Text on Windows | Vista Recorder','Edit your video by deleting words','You said “um” eleven times. Finding each one on a timeline is slow. Finding them in a sentence is easy.',f'''
{P('transcript','A transcript beside the video in Vista Recorder with filler words marked in orange')}
<h2>How it works</h2><ol class="steps"><li>Open a recording and choose <b>Transcript</b>.</li><li>Press <b>Transcribe</b>. The first time, the app downloads a speech model of about 75 MB. A more accurate one of about 145 MB is also available.</li><li>Click a word to jump to it. Double-click to cut it from the video.</li><li>Press <b>Remove filler words</b> to cut every um, uh and similar sound at once.</li><li>Press <b>Restore all</b> if you change your mind. Nothing is lost.</li></ol>
<h2>Why “like” and “so” stay in</h2><p>They are often real words. Cutting them automatically would damage good sentences, so the app leaves those to you.</p>
<h2>Captions from the same words</h2><p>Once you have a transcript, one button turns it into captions with matching times. Keep them in the picture, or save them as an .srt file for YouTube.</p>
<h2>Languages</h2><p>The built-in transcript understands English and runs on your PC. <a href="../pro/">Vista Recorder Pro</a> adds other languages through an online service, using your own key.</p>
<h2>Good to know</h2><p>Transcripts are less accurate with loud background noise, people talking over each other, or strong accents. Read through before you cut.</p>{cta}''',
"Cut words from a transcript and the video follows. Remove every um in one click, add captions, and keep the recording on your own Windows PC.")
art('screen-studio-alternative-windows/','Screen Studio Alternative for Windows | Vista Recorder','Looking for Screen Studio on Windows?','Screen Studio is a Mac app. If you like the look of its smooth zooms but work on Windows, here is what Vista Recorder does, and what it doesn’t.',f'''
{P('record-dark','Vista Recorder in its dark theme, ready to record')}
<h2>What you get on Windows</h2><ul><li>Zooms added from your clicks, typing and pauses, all adjustable</li><li>A smoothed, larger pointer with click highlights</li><li>Backgrounds, rounded corners, shadows and laptop or phone frames</li><li>Your camera in a corner, with blur or a replaced background</li><li>Editing by text, silence removal and captions</li><li>Free during the beta, then one payment of €10</li></ul>
<h2>What it doesn’t do</h2><ul><li>There is no Mac version.</li><li>There are no hosted share links or viewer statistics. You save a file and share it yourself.</li><li>The camera is part of the recording, so you choose its corner before you start, not afterwards.</li><li>Export runs at playing speed: ten minutes of video takes about ten minutes.</li></ul>
<h2>Which should you choose?</h2><p>On a Mac, look at Screen Studio itself. If your team needs links, comments and viewing figures, choose an online recorder. If you make demos or lessons on a Windows PC and want the files to stay with you, Vista Recorder is made for that.</p>{cta}
<p class="note">Screen Studio is a product of its own maker. Vista Recorder is not connected with it. Checked in December 2026.</p>''',
"Screen Studio runs only on Mac. See what Vista Recorder offers on Windows: auto-zoom, a smooth pointer and text editing, plus what it does not do.")
pf=[('Do I have to use Online AI?','No. It is off when you install Pro, and everything else works without it.'),('What does Groq cost?','Groq offers a free plan with daily limits, and paid plans. Groq decides both, so check your account page for the current figures.'),('Where is my key kept?','On your PC, encrypted by Windows. It is never shown again after you save it, and never sent to us.')]
d2="Vista Recorder Pro adds transcripts in 28 languages and writes titles, descriptions and chapters with your own Groq key. Coming soon, free in beta."
art('pro/','Vista Recorder Pro: Transcripts, Titles and Chapters','Vista Recorder Pro','Everything in Vista Recorder, plus an optional online helper for other languages and for the writing around your video. Coming soon, free during the beta.',f'''
{P('pro-settings','Vista Recorder Pro settings with Online AI switched off')}
<h2>What it adds</h2><ul><li><b>28 languages to choose from</b>, including Spanish, French, German, Hindi, Tamil and Arabic, or let it detect the language.</li><li><b>Translation into English.</b> Speak in your language and caption in English.</li><li><b>Titles, a description, tags and chapters</b> written from your transcript, ready to paste into YouTube.</li><li><b>A more understanding Zoom Assistant</b>, if you switch that on.</li></ul>
<h2>What leaves your PC, and when</h2><p>Online AI is off until you accept a short note and add your own key. After that, only the sound or the text a feature needs goes to Groq, and only when you press the button. Your video, camera and files are never sent. We receive nothing.</p>
<h2>Before you buy</h2><p>You need your own Groq account and key, which are not included. Groq’s terms say users must be 18 or over and that its service is not for consumer use, so Pro’s online features are for people using them for work or business. Groq sets its own limits and prices, and may change them.</p><p>AI makes mistakes. Read what it writes before you publish it.</p>
<h2>Questions</h2><div>{q(pf)}</div><h2>Compare the editions</h2>{prices(R)}''',d2,[app('Vista Recorder Pro','15.00','pro/',d2),qld(pf)])
art('privacy/','Privacy | Vista Recorder','Privacy','The short version: this website does not track you, and Vista Recorder keeps your recordings on your computer.','''
<h2>This website</h2><p>There are no cookies, no analytics, no adverts and no forms here. The font, pictures and videos all come from this site. The site is hosted on GitHub Pages, and GitHub may log visitors’ internet addresses for security. Its privacy statement explains how.</p>
<h2>Vista Recorder</h2><p>Recordings, transcripts and settings stay on your computer. The first time you use built-in transcription, the app downloads a speech model from Hugging Face, which can see your internet address, as with any download. Nothing you record is sent.</p>
<h2>Vista Recorder Pro</h2><p>If you turn on Online AI, the sound or text you choose goes to Groq, under your own Groq account. Video, camera pictures and files are never sent. You can turn it off or remove your key at any time.</p>
<h2>Full documents</h2><p>Each edition comes with its own complete privacy policy and licence, in the Help menu. They will also be published here when the app goes on sale.</p>''',
"This site uses no cookies or tracking. Vista Recorder keeps your recordings on your PC. Read what each edition sends, when, and to whom.")
page('404/','Page not found | Vista Recorder',"That page does not exist on the Vista Recorder site. Go to the home page to see the screen recorder, its features and prices.",'<div class="w page"><h1>That page isn’t here</h1><p class="lead">Try the <a href="/">home page</a>.</p></div>',[],'/')
t=open('w/404/index.html').read().replace('index,follow,max-image-preview:large,max-video-preview:-1','noindex').replace(f'<link rel="canonical" href="{B}404/">\n',''); open('w/404.html','w').write(t); os.remove('w/404/index.html'); os.rmdir('w/404')
urls=['','auto-zoom-screen-recorder/','edit-video-by-text/','screen-studio-alternative-windows/','pro/','privacy/']
open('w/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{B+u}</loc><lastmod>{D}</lastmod></url>\n' for u in urls)+'</urlset>\n')
open('w/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {B}sitemap.xml\n'); open('w/.nojekyll','w').write('')
