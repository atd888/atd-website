from urllib.parse import quote
from project_pages import figure
ROUTE='/commercial-decorating/'
META=dict(title='Commercial Decorators & Landlord Refurbishments London',label='Commercial decorating',description='Request a fixed quote for commercial decorating, rental property repairs and refurbishment in London. Based in Hornsey, ATD prices labour only or full supply.',image_slug='living-room')
def commercial(button):
 brief='Hello ATD, please quote for a property in London.\\nPostcode: \\nRooms and work needed: \\nOccupied or vacant: \\nAccess and handover date: \\nMaterials supplied by: '
 wa='https://wa.me/447557954457?text='+quote(brief)
 return f"""<section class="page-intro wrap"><p class="kicker">HORNSEY N8 · ACROSS LONDON</p>
<h1>Commercial decorating<br><em>and landlord refurbishments.</em></h1>
<p class="lead">A flat between tenancies, an occupied communal hallway or a decorating package on a larger build? Send us the address, scope and handover date. We’ll confirm what needs a site visit and give you a fixed written price for the agreed work.</p>
<div class="hero-actions">{button('Request a fixed quote','/enquiry/booking.html')}{button('Send a brief on WhatsApp',wa,'secondary')}</div></section>
<section class="section wrap local-services"><h2>What should the quote cover?</h2><div class="local-service-grid">
<article><h3>Landlords &amp; letting agents</h3><p>Send the check-out list, photos and key collection details. Mark essential repairs separately from optional improvements so you can approve each part before the next tenancy.</p></article>
<article><h3>Property managers</h3><p>For entrances and communal areas, tell us which routes must stay open, when residents need access and whether doors, frames and skirtings are included.</p></article>
<article><h3>Main contractors</h3><p>Send the specification, drawings, programme and site requirements. We price labour-only packages or labour and materials together. Tell us who supplies the finishes and access equipment.</p></article></div></section>
<section class="section wrap"><p class="kicker">ATD PROJECT DETAILS</p><h2>Vinyl wallpaper in a corridor</h2><p class="lead">The wall covering continues along a narrow corridor, around projecting corners and up to door frames. These views show why we check the wall returns and the condition of the existing surface before pricing.</p><div class="case-photos">
{figure('vinyl-wallpaper-corridor-06','The corridor after hanging')}{figure('vinyl-wallpaper-corridor-03','The finish at a projecting corner')}</div></section>
<section class="section wrap"><h2>Entrance tiling, from layout to finish</h2><p class="lead">The geometric design had to meet the step and side edges. Compare the layout during installation with the completed entrance. For a similar job, send a wide view of the threshold and the tile dimensions.</p><div class="case-photos">
{figure('project-story-071','Setting out the entrance tiles')}{figure('project-story-073','The completed pattern beneath the steps')}</div></section>
<section class="section wrap"><h2>When the work goes beyond decorating</h2><p class="lead">We also quote for carpentry, tiling, <a href="/bathroom-refurbishments/">bathrooms</a>, <a href="/full-refurbishments/">full refurbishments</a> and extensions. For structural work, send available drawings and details of any approvals. We confirm responsibilities and exclusions before work starts.</p>
<p>See our <a href="/projects/e17-kitchen/">E17 kitchen work</a> and <a href="/projects/leyton-bathroom/">Leyton bathroom project</a>.</p>
{button('Discuss your project',wa)}</section>"""
