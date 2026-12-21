from project_pages import figure
from urllib.parse import quote
from html import escape
services={
'carpentry':('Carpentry','Timber floors, fitted shelving and decking in North London. See ATD project photographs and send measurements for a fixed quotation.','kitchen',
'From shelves in a narrow recess to a new terrace frame, we price the work around the dimensions, material and finish.',
[('Shelves and worktops','Send the length, depth and a straight-on photograph. Mark sockets, pipes and any uneven walls that could affect the fit.'),('Timber floors','A picture in daylight helps us see wear and earlier coatings. We inspect the timber before agreeing what can be sanded and refinished.'),('Decking and repairs','Do you need new boards, a supporting frame or both? We check access and confirm the condition of concealed timber on inspection.')],
[('Timber floor before and after','Compare the colour and grain across the same floor before and after finishing.',[('project-story-106','Before finishing'),('project-story-112','The renewed timber floor')]),('A terrace from frame to finish','Once the decking is laid, the frame is hidden. These views show the two parts of the job we assess before pricing.',[('project-story-057','Supporting framework'),('project-story-058','Decking in place')])],
'Timber work, dimensions and finish','/projects/e17-kitchen/','See the E17 kitchen details'),
'tiling':('Tiling','Bathroom, floor and entrance tiling in North London. See real installation stages and request a fixed quote for fitting or supply and fit.','bathroom',
'For a hallway, bathroom or doorstep, both the tile size and the surface underneath affect the work. We agree the layout, preparation and edges before installation.',
[('Bathrooms','Tell us which surfaces need tiling and where fittings will stay. We check the base and agree any waterproofing needed before fixing tiles.'),('Entrances and steps','Send a wide view and a close-up of each threshold. We check levels, edge details and whether your chosen tiles are suitable outdoors.'),('Supply and fitting','Share the dimensions, pattern and product link. We can price fitting your tiles or include supply, adhesive, grout and trims.')],
[('Bathroom floor from strip-out to finishing','The exposed floor shows where access was needed. Follow the installation through to the finishing stage.',[('bathroom-stripout-progress-photo','Strip-out and floor access'),('red-bathroom-tiling-progress-photo','Floor tiling in progress'),('wc-refurbishment-progress-photo','Finishing stage')]),('A patterned entrance','The design meets the step edges. Compare the layout during installation with the finished pattern.',[('project-story-071','During installation'),('project-story-073','Completed entrance')])],
'Tile size, area and existing surface','/bathroom-refurbishments/','Explore bathroom refurbishments'),
'house-extensions':('House extensions','Planning a London house extension? See ATD construction photographs from groundworks to boarding and discuss a fixed quotation based on your drawings.','exterior',
'We start with your plans and a site visit. Tell us whether you need building work alone or a finished interior including carpentry, tiling and decorating.',
[('Drawings and scope','Send the proposed dimensions, drawings and structural details available. Tell us which approvals and design appointments are already in place.'),('Access and occupation','We check the route for materials, waste collection and protection of the existing home. Let us know if you plan to stay during the work.'),('Written quotation','We agree the specification, exclusions and responsibilities for approvals and inspections before committing to a price. We price changes for approval before extra work starts.')],
[('Inside an ATD extension project','These photographs show a single project under construction, from the first trench to the roof structure.',[('project-story-136','Groundworks'),('project-story-158','Blockwork'),('project-story-023','Roof structure and insulation')]),('From structure to lining','These later photographs record the roof covering, internal framing and boarding. The finished extension is not pictured.',[('project-story-026','Roof covering'),('project-story-028','Insulation and framing'),('project-story-043','Boarded interior')])],
'Proposed size, drawings and current stage','/full-refurbishments/','Explore full refurbishments')}
pages={'/'+k+'/':dict(label=v[0],title=v[0].title()+' in North London | Fixed Quotations',description=v[1],image_slug=v[2]) for k,v in services.items()}
def body(k,button):
 label,desc,img,intro,cards,stories,prompt,link,linktext=services[k]
 wa='https://wa.me/447557954457?text='+quote('Hello ATD, I would like a fixed quote for '+label.lower()+'.\nPostcode: \n'+prompt+': \nAccess and preferred dates: ')
 actions='<div class="hero-actions">'+button('Send photos on WhatsApp',wa)+button('Call 07557 954457','tel:+447557954457','outline')+'</div>'
 html='<section class="page-intro wrap"><p class="kicker">BASED IN HORNSEY · WORKING ACROSS LONDON</p><h1>'+label+' <em>in North London.</em></h1><p class="lead">'+escape(intro)+'</p>'+actions+'</section>'
 html+='<section class="section wrap local-services"><h2>Planning the work</h2><div class="local-service-grid">'+''.join('<article><h3>'+escape(t)+'</h3><p>'+escape(p)+'</p></article>' for t,p in cards)+'</div></section>'
 for t,p,photos in stories:
  html+='<section class="section wrap"><p class="kicker">ATD PROJECT PHOTOS</p><h2>'+escape(t)+'</h2><p class="lead">'+escape(p)+'</p><div class="case-photos">'+''.join(figure(slug,caption) for slug,caption in photos)+'</div></section>'
 return html+'<section class="section wrap">'+button(linktext,link,'outline')+'</section>'
def links():
 return '<nav aria-label="More building services" class="wrap atd-trades" style="display:flex;flex-wrap:wrap;gap:8px;padding-block:20px">'+''.join('<a style="display:flex;align-items:center;min-height:46px;padding:8px 14px;border:1px solid currentColor;border-radius:6px" href="'+u+'">'+m['label']+' ↗</a>' for u,m in list(pages.items())+[('/commercial-decorating/',dict(label='Commercial work'))])+'</nav>'
