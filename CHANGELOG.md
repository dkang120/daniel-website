# Changelog

## 2027-01-01 — No footer on phones
- Every page on a phone ends with its own content; the menu still has every page, the email and LinkedIn (Daniel). Desktop keeps the footer.
- To undo: `git revert` this commit.

## 2027-01-01 — Recommendations: a different line from Leslie's letter
- "He understood our brand voice..." replaces "I recommend him without hesitation." It opens the same full letter (Daniel).
- To undo: `git revert` this commit.

## 2027-01-01 — Home on phones: no captions, no bottom line
- On phones the pictures show no captions, and "Bay Area" and "open to social media marketing roles" are gone (Daniel). The circle uses the freed space. Desktop keeps both.
- To undo: `git revert` this commit.

## 2027-01-01 — About: slightly smaller text on desktop
- About 18px on a laptop, was about 20px (Daniel). Phones keep 15px.
- To undo: `git revert` this commit.

## 2027-01-01 — Recommendations: peer quote bold again
- All three quotes and the kinds of work have the same slightly heavier black (Daniel).
- To undo: `git revert` this commit.

## 2027-01-01 — About: text closer to the photo
- On desktop the text is larger and wider, sits closer to the photo and ends level with it, with less space between paragraphs. The page always scrolls a little past the window. The phone layout is unchanged.
- To undo: `git revert` this commit.

## 2027-01-01 — Recommendations: peer quote in regular weight, even spacing kept
- The LinkedIn peer quote is no longer heavier; the two letters' quotes and the kinds of work still are (Daniel).
- The LinkedIn icon has the same gap as everything else again.
- To undo: `git revert` this commit.

## 2027-01-01 — Recommendations: LinkedIn icon back where it was
- The icon has its earlier, bigger gap above it again (Daniel). The list keeps its even spacing.
- To undo: `git revert` this commit.

## 2027-01-01 — Recommendations: quotes match the kinds of work
- The quotes have the same slightly heavier black as the kinds of work under them (Daniel).
- To undo: `git revert` this commit.

## 2027-01-01 — Recommendations: clearer kinds of work
- The kinds of work are slightly heavier, and the employers and signatures slightly lighter (4.5:1 or better against the page).
- To undo: `git revert` this commit.

## 2027-01-01 — Header: name only
- "Growth Marketing Intern at Mai Pilates" is off the top left of every page (Daniel). About still says it.
- To undo: `git revert` this commit.

## 2027-01-01 — Recommendations: even spacing
- Every quote, kind of work and the LinkedIn icon now has the same gap above it. Before, the gap was bigger between the two groups.
- To undo: `git revert` this commit.

## 2027-01-01 — Recommendations: "From a peer on LinkedIn"
- The last quote's signature now says where it came from (Daniel).
- To undo: `git revert` this commit.

## 2027-01-01 — About: one column, slightly taller than the window
- On desktop the text is one column beside the photo, and the page scrolls a little instead of being locked to the window. Same words and type sizes. The phone layout is unchanged.
- To undo: `git revert` this commit.

## 2027-01-01 — New menu order
- Menu and Home's links: work, recommendations, résumé, about, beyond, essays. The footer's pages follow the same order.
- To undo: `git revert` this commit.

## 2027-01-01 — Work thumbnails in full color
- The quiet filter is off the work page (Daniel). Home and Beyond keep it.
- To undo: `git revert` this commit.

## 2027-01-01 — Beyond is an open space
- Fifteen photos and the film float in a space bigger than the window. Drag, scroll or use the arrow keys to move through it; it wraps around. A tap brings a photo close, and the film plays with sound.
- Same type as Home. Photos, captions and sizes are the SEA list in tools/open/build.py; where each one sits is WIDE and TALL in js/open.js.
- With reduced motion nothing drifts. Without JavaScript the photos sit in rows.
- To undo: `git revert` this commit.

## 2027-01-01 — About: shorter, with a way to Beyond
- "i'm daniel!" is smaller, the text sits in two columns and the page fills the window; the photo runs the full height. Experience, skills, kind words and the travel photos are gone; a travel row at the bottom opens Beyond.
- Home's Uji and Nara pictures open Beyond.
- To undo: `git revert` this commit.

## 2027-01-01 — Three new squares on the work page
- Fitness 19: Daniel's December report card as a spreadsheet on red. Only Daniel's row is real; every coworker name and number is filler under a blur. 35, 25% and 48% match the case study; 8 WS booked is from the same report.
- AI Video Research: two of the videos from the case study, with comments per 1,000 views drawn to scale.
- Fieldnote: the three bottles from the current page, then the set and the label.
- The two drawn pictures come from tools/open/tiles/ (`node make.js`).
- To undo: `git revert` this commit.

## 2027-01-01 — Recommendations without a title, hiring square opens an email
- The recommendations page starts on the first quote (Daniel picked "no title"). The heading is still there for screen readers.
- The hiring square on the work page is now a link that opens an email to Daniel. The line "Copies my email" is gone.
- To undo: `git revert` this commit.

## 2027-01-01 — Dr. K's letter: one paragraph cut
- The paragraph on areas for growth is out (Daniel: "sure cut it"); "[…]" marks the place.
- To undo: `git revert` this commit.

## 2027-01-01 — Recommendations: the quotes open the letters
- Three lines instead of four: Leslie's second one is gone. Leslie's and Dr. K's lines are now links that open their full letters, so the two separate letter links are gone. Dr. K's letter is complete again. The last line is signed "From a peer".
- The list of jobs and dates is gone from that page; the kinds of work stay.
- Mai Mai is now Mai Pilates on every page (Daniel: "its mai pilates"). The résumé still says Mai Mai.
- To undo: `git revert` this commit.

## 2027-01-01 — About in Daniel's words, slower circle
- The text on About is Daniel's own new version, with spelling, punctuation and a little wording fixed. "Over 80% of the student population" (TMU Business Network) is Daniel's number, chosen over the résumé's "0 to 1,000+ members". The ModelLab paragraph is gone; ModelLab stays in the Experience list.
- About uses Home's type: the same big line, 15px text in gray with the important words in black.
- Every page: the header and footer sit 2% of the window from its edges (29px at 1440, measured on copyclare.com), at every width. They used to stop at a 1360px column on wide screens. The page column is now 1400px.
- **Recommendations** is a new page, second in the menu: one narrow centered column after getcoleman.com/cv (lines people wrote, where Daniel worked, kinds of work, LinkedIn) in Home's type. The lines are word for word, from the two letters and one from a friend on LinkedIn; the letters open under the lines. Dr. K's is marked "in part" because one paragraph is left out. Lists: RECS, SAID, WHERE and KINDS in tools/open/build.py. The old /recommendation/ address leads here. About keeps its two quotes and links here.
- Home: a lap of the circle takes 200 seconds (was 120; LAP in js/open.js).
- To undo: `git revert` this commit.

## 2027-01-01 — Home as a circle, work as a grid, menu in a panel
Daniel's notes on the one-strip Home, then: "make the layout of the page like coleman/s and have the homepage be designed like copy clare's with the gallery circling around center text". References: getcoleman.com and copyclare.com.
- **Home** (Clare): the line in the middle in black, the three results and the pages under it, and ten pictures circling them. One screen on desktop and phone. The path is a true oval, a lap is two minutes (LAP in js/open.js), and each picture drifts a few pixels off the line so they don't look like they run on a track. Nothing a visitor does moves it.
- **Pictures**: all in color under one quiet filter (--q in css/open.css). The one under the pointer gets its full color, grows a little, runs through its project's pictures, and shows its caption with "case study" or "see it" when it has a page. Captions sit on the outside of the circle, and the small gray lines step back while one shows. On phones the picture at the bottom does this. Order, captions and links are the RING list in tools/open/build.py.
- **Every page** (Coleman): name on the left with the current role beside it, a three-line menu on the right. The menu is a panel from the right edge: pages on top, contact small at the bottom. Escape or a click beside it closes it.
- **Work** (Coleman's portfolio): twelve squares, edge to edge, four across and two on a phone, each with its name and result. The last one is the billboard (still names the ?for= company and copies the email). The list is GRID in tools/open/build.py; the squares come from tools/open/squares.py.
- **About**: the picture is the Acne Studios fitting-room photo (was the Uji bridge).
- Black is #000 on every page that uses css/open.css (was #0f0f0f).
- The Uji picture no longer cuts to the bridge photo, because the caption names the temple.
- A keyboard holds the circle still on the focused picture. Reduced motion never starts it. Without the script the pictures sit in rows under the line.
- Gone: the strip on Home, the rows on Work, and their pictures (images/wk-*).
- Not tested in Safari.
- To undo: `git revert` this commit.

## 2027-01-01 — New Home (one strip) and a work page
Daniel's direction: Home is a polished gallery of at most two screens, and everything else has its own work page. He saw both as a mockup first ("great lets push it").
- **Home**: the line "social media marketer who can sell.", one drifting strip, and three results. One screen on desktop, about one and a quarter on a phone. The strip mixes results, campaign concepts and travel photos in black and white. The picture in the middle, or under the pointer, turns to color, shows its caption and cuts between its project's pictures. It drifts by itself, waits under the pointer, and can be dragged, swiped or scrolled sideways. Hovering a result brings that project over.
- **Work** (/work/, was a redirect to Home): one row per project, words on the left and its pictures on the right. The row being read is in color and its pictures drift slowly. Then the campaign concepts, the additional work list, and the billboard (still shows the company from ?for=).
- **Old links**: /#work, /#p-... and /#contact go to the same place on the work page. The spec pages' "Work" link goes there too.
- **Every page**: email and LinkedIn sit in the desktop menu at a smaller size. The page column is 1360 px wide (was 1280), so the menu lines up on every page.
- "who can close" is "who can sell" on Home, in the page data, in About's description and in the link preview picture (og-v7.jpg, drawn by tools/open/og.js).
- With reduced motion nothing drifts. Without the script both pages are plain sideways scrolls in color.
- Off Home: the two-line opening, the project blocks, the bio on phones and the billboard. Their styles and scripts are removed.
- Pictures: images/st-*.webp (strip) and images/wk-*.webp (work) are smaller copies of pictures already on the site. Order, captions and links are the STRIP and ROWS lists in tools/open/build.py.
- Not tested in Safari.
- To undo: `git revert` this commit.

## 2026-12-31 — Home: shorter, with two rows of pictures (option B)
Daniel picked option B of the Home trim ("B go"). Desktop Home is 3,127 px tall at 1440 wide (was 6,559): about three and a half screens instead of seven.
- **Home on desktop**: JC in Me leads at full width, with its name on the left, "155K+ organic views in 90 days" on the right at the same size, and the role under the name. The owner's quote stays. Fitness 19 (the red 35), TMU Business Network and ModelLab share one row of pictures, and [solidcore], Bloom Nutrition and Fieldnote share a second row. Each picture keeps its own shape and the row shares one height. Captions give the name, the result and the role.
- The three spec pictures still open once as they come on screen (brackets part, the pool fills, the light comes up). With reduced motion or no script they sit open.
- Off desktop Home: the bio, the travel photos, the sentence under each project, the "#1 in the club" tile and the second ModelLab ad. The case pages and About still have all of it.
- **Home on phones**: same layout. The bio is two sentences and the travel photos are gone.
- **About**: new last section, "Travel", with the line "I love seeing the world through other people's eyes." and the four travel photos (a row on desktop, a swipe on phones).
- Fieldnote's picture in the desktop row is the bottle close-up from the current brand (fn2-label.webp).
- js/open.js no longer moves the bio after the work or runs the photo click-through, since both are gone from Home.
- Not tested in Safari.
- To undo: `git revert` this commit.

## 2026-12-31 — Site: edits from the independent audit
Daniel: "make all changes", "push once done". The full list with reasons is section 17 of the audit report.
- **JC in Me**: role line names the work (strategy, filming, editing, captions, community, reporting). New sentences on the weekly series, the tools, replies and the monthly report. The chart note gives the dates (March to June 2026) and links the Insights screenshot, which also sits under the numbers. "+401%" says what it is measured against (about 31,000 views in the 90 days before). The closing quote is a different line from the owner's letter, so Home's quote isn't repeated. Reel captions add likes and comments and "made on a return visit". The two posts sit in frames. Clips have a play and pause button and wait for a tap when motion is reduced.
- **Home**: tab title is "Daniel Kang, social media marketer". The ModelLab tile shows the two ads. "13-week email series in Klaviyo". On desktop the bio links come after the work for keyboards and screen readers too, matching what is on screen. The quote highlight runs even when it is already on screen at load.
- **Every page**: the email button shows the address itself and still copies it. The GitHub link is out of the footer and the page data. Phone links in the bio and on About are 44 pixels tall. Sitemap dates are Dec 31.
- **About**: opens "social media marketer, closer, and matcha regular". JC in Me and TMU come before Fitness 19. Skills follow the résumé (Framer is out). The recruiting row says "calls to leads", never cold calls.
- **TMU**: third number is "1,300 members in the group today". The "1,300+ engagements" claim is gone: 1,300 is the member count. Daniel confirmed nine months and one or two events a week averaging 20. New link preview picture (og-tmu.jpg).
- **Fitness 19**: 48% is "chose a long-term membership over month-to-month, against 27% for the club". New link preview picture (og-f19.jpg). Both previews come from tools/open/og.js.
- **Email page and essays**: one-line summary on the email page, "104 million views between them", "updated Dec 31" on the tour essay, Beyond's heading is "beyond".
- **solidcore**: résumé link in the top bar. The lit box on the closing picture fades in. The station name is painted out of the subway scene. Scripts and a note are in tools/spec/solidcore.
- **Fieldnote**: résumé link in the top bar. Phone labels are 12 pixels. "Concept / Daniel Kang" shows on phones.
- **Bloom**: the first two phone pictures are 900 wide and about 90 and 105 KB, so the first one shows in about 1.6 s on a slow phone (was 3.6 s in the same test). The pink is a touch darker (#D41E4D) and the credits are full strength, so cream text is 4.6:1. The PDF deck keeps the first pink.
- tools/open/build.py now keeps the résumé number in step on the solidcore and Fieldnote pages.
- Not done: the Home billboard picture needed no change (it measures 1.1 to 1.2 image pixels per screen pixel; the audit's 0.33 was a wrong measurement). The Fieldnote opening picture stays, because no larger original exists.
- To undo: `git revert` this commit.

## 2026-12-31 — Résumé: rebuilt from the independent audit
- New one-page résumé with every audit edit applied and the facts Daniel confirmed: what Mai Mai and JC in Me are, 1,020 followers, 4 posts a week, monthly reports to the owner, "#1 of 8 sellers", "long-term plans", GPA 3.6, the ads line as 4.3% vs. 2.8%, and a second research line. The Klaviyo line and "Travel" are out.
- The recruiting line says "Called", not "Cold-called": those students had already asked the school for information.
- TMU: 1,300 is the LinkedIn group's member count today, not engagements. The engagements claim is gone; the line reads "0 to 1,000+ members in nine months (1,300 today)".
- Exported from a new Google Doc named "Daniel Kang Resume" (the Dec 28 doc is untouched and holds the previous version). tools/resume_links.py now links five results; the email page link is gone with its line. CV is ?v=23 (22 was opened before the deploy finished, so the old file got cached under it; after a merge, wait for a page to show the new number before opening the PDF link).
- To undo: `git revert` this commit. The previous résumé is still the Google Doc "Daniel Kang Resume - Website (Dec 28 2026)".

## 2026-12-31 — Fitness 19: share of the club's sales
- Résumé, Fitness 19 page and Home say about 1 in 4 of the club's new memberships in December were Daniel's. The résumé and the page add a 48% long-term commitment rate against 27% for the club. Both come from the report through Dec 30.
- "Top club" moves from its own stat into the "~1 in 4" caption.
- To undo: `git revert` this commit, and restore the earlier version in the Google Doc's version history.

## 2026-12-31 — JC in Me: shorter Reel captions
- Takes "Shared with ... other accounts" off both captions (Daniel).
- To undo: `git revert` this commit.

## 2026-12-31 — Résumé: rewritten for social media marketing
- Marketing and sales are separate sections, JC in Me sits above TMU, and results follow "did X, measured by Y, by doing Z". Objection handling, the Mai Mai benchmarks, the $4.99 subscription, the AI workflow line and the 2023 Dean's List are out. The 166-video study is in and links to its page.
- Exported from the Google Doc "Daniel Kang Resume - Website (Dec 28 2026)", links re-added with tools/resume_links.py.
- To undo: `git revert` this commit, and restore the earlier version in the Google Doc's version history.

## 2026-12-31 — Fitness 19: report card results
- Adds #1 in the club for introductory personal training sales, and that the club is its district's top club for memberships. The district ranking is the club's, not Daniel's.
- To undo: `git revert` this commit.

## 2026-12-31 — Résumé: Fitness 19 line
- "Closed 35 memberships in December 2026..." replaces the line with 225% of quota, so the résumé matches the site.
- To undo: `git revert` this commit, and change the line back in the Google Doc.

## 2026-12-31 — Fitness 19: December numbers
- 35 memberships sold in December, #1 in the club. The target of 8 and the 225% are gone everywhere: there is no monthly quota. The "since September" total is out.
- New link preview (og-v6.jpg) says "#1 in sales" instead of "225% of target".
- To undo: `git revert` this commit.

## 2026-12-31 — Résumé: two lines
- TMU says "LinkedIn group"; ModelLab says "built a 13-week Klaviyo email series". Exported from the Google Doc "Daniel Kang Resume - Website (Dec 28 2026)", links re-added with tools/resume_links.py.
- To undo: `git revert` this commit, and change the lines back in the Google Doc.

## 2026-12-31 — Audit edits
- Home says "Open to social media marketing roles." instead of "Graduating May 2027." The graduation date stays in the bio and on About.
- TMU: "members" is now "LinkedIn group members" wherever the 1,000+ shows. Mai Mai says "Planning a 6-month launch". Dr. K's line says where Daniel interned. Essay previews end on whole sentences.
- [solidcore] and Bloom say "Spec by Daniel Kang" at the top. Bloom's dead Flickr link is gone. Home's Bloom row opens the page, not the PDF.
- Home shows all three spec pictures at once (they used to open one at a time). Each plays its opening once.
- Clicking the billboard copies the email address.
- Fieldnote: upright tablets get the phone opening, and "Work" and the small grey text are easier to read.
- About and the site's link preview use the Uji photo (images/about-uji.webp, og-v5.jpg). TMU has its own preview (og-tmu.jpg, est. 2025). og-v5.jpg says 225%: re-export it when the final December number is in.
- JC in Me: two Reels play on the page (7-second silent clips) with their view counts, in place of two shop photos. The page no longer links to the shop's Instagram, and doesn't link to the Reels, at Daniel's request.
- To undo: `git revert` this commit.

## 2026-12-30 — Home: small billboard
- The billboard is now a small picture at the end of the page, as wide as the column, instead of filling the screen. The sign says only "hiring? say hi." because the small lines were too small to read at this size.
- To undo: `git revert` this commit.

## 2026-12-30 — Home: daytime billboard
- The "hiring? say hi." billboard at the end of Home is now in daylight, on a clear blue sky, and still. Photo by Pawel Czerwinski (Unsplash). Its own copy email and linkedin links are gone: the footer right under it starts with them.
- To undo: `git revert` this commit.

## 2026-12-30 — Footer order
- Footer links run contact first (copy email, résumé, linkedin, github), then pages (about, essays, beyond). Two rows on phones.
- To undo: `git revert` this commit.

## 2026-12-30 — Footer without the train, billboard stays lit
- The Last Train clip is out of every footer. About, essays and case pages end on one line of links, with "copy email". The film itself is still on Beyond.
- The billboard at the end of Home no longer flickers on when it comes into view. It is lit from the start and nothing moves.
- To undo: `git revert` this commit.

## 2026-12-30 — Footer: Last Train passes at the end of the page
- About, essays and case pages end on the platform from Last Train. The train passes once each time the footer comes into view (no sound; still with reduced motion). Links sit under it in one line on desktop, two on phones.
- Home (ends on the billboard) and Beyond (ends on the film itself) get the same links without the train. Spec pages still have no footer.
- media/train.mp4 and images/train.webp are cut from media/last-train.mp4: seconds 2.6 to 9.8, `crop=1080:640:0:860`.
- To undo: `git revert` this commit.

## 2026-12-30 — Home: billboard ending, campaign rows that open
- The page ends on a rooftop billboard ("hiring? say hi.") in place of the plain text (and the mirror photo on phones). Its lamps switch on when it comes into view. With an application link (`?for=company`) the sign says "hiring, company?" for that visit.
- [solidcore], Bloom and Fieldnote on Home open into a picture, each in its own way: brackets slide apart, pink water rises, a shadow lifts. One is always open, so the page height never changes. Hover or keyboard on desktop, scroll on phones. Reduced motion shows everything still.
- Pictures are cut by tools/open/plates.py. The rooftop photo is by Sam (Unsplash), same as the [solidcore] billboard.
- To undo: `git revert` this commit.

## 2026-12-30 — [solidcore]: Has class
- New campaign for the spec page, started over from a study of the brand: a rooftop billboard ("Your core has class at 6:15."), three Instagram ads, a station screen with a blue wall panel, three subway posters and a closing picture. Real free-licence photos relit to look like solidcore's studio; credits in tools/spec/solidcore/README.md.
- Home's [solidcore] picture is now a poster from it. The sc5 images stay in images/.
- To undo: `git revert` this commit.

## 2026-12-30 — [solidcore]: You go here
- New campaign for the spec page, built on two things solidcore owns: the brackets and the numbered lines on its mat. An opening with brackets painted on a wall behind real arms, four posters, a billboard, a subway floor and a bus stop. No explanations. The old copy, "Stronger for ___" posts, email, stair wrap and "What I kept from them" are off the page. The old sc2 images stay in images/.
- All photos are real, from Unsplash; credits and rebuild steps are in tools/spec/solidcore/README.md. The opening is CSS only and stays still with reduced motion.
- To undo: `git revert` the commits in this pull request.

## 2026-12-30 — Bloom: new campaign, deck and page
- work/bloom-spec and assets/Bloom-Spec-Daniel-Kang.pdf (8 slides) now show "Shirley You Jest", "Plus One" and "Three's Company": billboards, bus stop, Instagram posts, paid Stories and a one-screen plan. Built by tools/spec/bloom-olipop/ (3D product shots from Bloom's own can photos; street photos are CC BY 2.0, credited at the bottom of the page and the last slide).
- Home still opens the PDF. The page has its own stylesheet, css/bloom.css. The Pour Decisions deck and tools/spec/deck.py are in git history.
- To undo: `git revert` this commit.

## 2026-12-29 — "Next" on case pages is text only
- Desktop: the cropped picture strip under the next project is gone. "next" on the left, the project name and an arrow on the right, same as phone.
- On phones, "next" under an essay no longer touches a long title.
- To undo: `git revert` this commit.

## 2026-12-29 — Home on desktop: work first, one column
- Desktop Home is one centered 940px column: headline, three facts, then JC in Me, Fitness 19, TMU and ModelLab, each as name, result, one large picture. Bio and travel photos come after the work. No sideways scroll, and no photo beside "hiring? say hi."
- Phone keeps its layout. On both, the opening film is gone from Home (the full film is still on Beyond) and "making things that inspire them to grow!" is out of the bio.
- To undo: `git revert` this commit.

## 2026-12-29 — Résumé links and clean tracking
- Résumé PDF: five results link to their case pages (navy, like the other links there). Same words. PostHog shows those visits as `utm_source=resume`. After a new Google Doc export, run tools/resume_links.py.
- Open `hidanielkang.com/?me=1` once in each of your browsers to stop counting it; the tab title confirms. `?me=0` turns it back on. Private windows forget it. Automated test browsers are never counted.
- To undo: `git revert` this commit.

## 2026-12-28 — Recruiter upgrades
- Application links: add `?for=company` (lowercase, dashes) to any page. Skips the opening film and tags the visitor in PostHog as `applied_to`.
- Opening film on Home is a 4-second cut; the full 15 seconds is on Beyond. PostHog event `film_closed` records watched, skipped or stalled.
- New case page: ModelLab email. Mai Mai stays "in progress" with no page. Paid social leads with the test and what to fix; Home no longer headlines 4.3%.
- Résumé PDF: Meta ads line now matches the case page (3.2%, three ads, $15).
- To undo: `git revert` this commit.

## 2026-12-26 — Résumé PDF updated
- From the Google Doc "Daniel Kang Resume - Updated Dec 2026": dates match LinkedIn, four bullets reworded. To undo: `git revert` this commit.

## 2026-12-26 — Job dates match LinkedIn
- TMU Business Network Sep 2025 – May 2026, JC in Me Sep 2025 – Jun 2026, Student Recruitment Jan – Apr 2026. About lists current roles first. The TMU growth chart is labeled "start" instead of a month. To undo: `git revert` this commit.

## 2026-12-26 — Phone menu stays closed after Back
- Opening the phone menu, tapping the logo, then going Back left the menu stuck open and the page unable to scroll. The menu now closes whenever a page is left (js/open.js). To undo: `git revert` this commit.

## 2026-12-24 — Opening film on Home
- "Last Train" (15s) plays before Home on the first fresh visit of a browser session, with skip (or Esc) and a sound button. Sound is on by default; where the browser blocks that, it starts muted and the first click, tap or key turns it on. Then the opening line parts as before.
- Not shown for reduced motion, links to a section, or when coming back from another page here. If the video stalls or can't play, the site opens by itself. To undo: `git revert` this commit.

## 2026-12-24 — Seoul photo and marked quote
- Home gallery: the Seoul mirror photo is back in place of the Han River one. Leslie's quote on Home is larger, with the old black marker wiping across "completely true to who we are."
- Beyond on phones: the Uji bridge photo is hidden (still on desktop).
- The footer sits at the bottom of the screen on short pages (Essays, 404).
- Home, desktop only: Fitness 19 sits closer to the quote.
- About photo on desktop is larger and centered beside the bio. Desktop footer is one line, sized like the header; About, Essays and Résumé are only in the header there.

## 2026-12-24 — Desktop layouts restored
- Desktop Home, case pages and About go back to their earlier layouts at the current smaller sizing. Phone layouts, Essays and Beyond stay.
- About is centered as a whole page. Beyond on phones: the Uji and Nara photos are shifted so his head sits at the same height in both. To undo: `git revert -m 1` the merge "Merge restored desktop layouts".

## 2026-12-24 — Separate desktop and phone layouts
- Desktop: 1280px grid; projects two across; case pages put words beside pictures and numbers beside the proof; About fits about two screens; essays in three columns.
- Phone: one left edge, a menu button, swipe-with-dots picture sets, compact number rows, trimmed ads table. No picture is cut by the screen edge.
- Home shows all four travel photos; the closing is a still layout. To undo: `git revert -m 1` the merge "Merge desktop and phone layouts".

## 2026-12-24 — Quieter About, Essays, Beyond
- Smaller type and photos, content capped at 940px (`.qu` in css/open.css). To undo: `git revert -m 1` the merge "Merge quieter inner pages".

## 2026-12-24 — Calmer scale, new photos
- Content sits in a 1200px column, all type and spacing smaller. Opening uses the JC in Me lemon post and the ModelLab texts; gallery is Uji, Nara, Ramallah, Seoul; "hiring?" uses the Acne fitting-room photo. To undo: `git revert -m 1` the merge "Merge calmer scale".

## 2026-12-24 — Site redesign: opens and closes
- Home, About, Essays, Beyond, 404 and the five case pages rebuilt on one stylesheet (css/open.css) and one script (js/open.js). Pages are generated: edit tools/open/build.py, then run `python3 tools/open/build.py`.
- [solidcore], Fieldnote and Bloom are unchanged and still use css/site.css.
- To undo: `git revert -m 1` the merge "Merge site redesign". The previous site is also saved on branch `before-redesign`.

## 2026-12-23 — "hiring? say hi." on Home
- Replaces "so, let’s close."; "copy email" button under it. Additional work sits right under Fieldnote. To undo: `git revert` this commit.

## 2026-12-23 — "so, let’s close." on Home
- Big closing line above the Home footer, same type as the opener. To undo: `git revert -m 1` the merge "Merge so, let's close. footer".

## 2026-12-23 — Spec pages stand alone
- No site footer and no Next link on [solidcore], Fieldnote and Bloom. "← Work" at the top goes back. To undo: `git revert` this commit.

## 2026-12-23 — Megaphone tab icon
- Browser tab and phone home-screen icon are the megaphone (was the matcha bowl). To undo: `git revert` this commit.

## 2026-12-23 — Megaphone logo
- Lucide megaphone (1.5px line, no box) replaces the dk square in the header and footer. To undo: `git revert` this commit.

## 2026-12-23 — Header and footer in the opener font
- Header, footer and "click to open" use Heros, lowercase (were monospace). Hero and About say "i’m daniel!". To undo: `git revert` this commit.

## 2026-12-23 — New Bloom deck
- assets/Bloom-Spec-Daniel-Kang.pdf is now the 17-slide deck in the Pour Decisions design (built by tools/spec/deck.py). The old 24-slide deck is in git history. To undo: `git revert` this commit.

## 2026-12-23 — Bloom opens the PDF deck again
- Spec list links to the deck; work/bloom-spec stays up but only the Bloom essay links to it. To undo: `git revert` this commit.

## 2026-12-23 — Spec work under ModelLab, additional work is a dropdown
- Spec list sits right after ModelLab. Additional work is closed until clicked, and stays open when you come back from one of its pages. To undo: `git revert` this commit.

## 2026-12-23 — Bloom landing page
- Bloom in the spec list opens work/bloom-spec (was the PDF deck). The deck is linked at the bottom of that page. To undo: `git revert` this commit.

## 2026-12-23 — Fieldnote page rebuilt with new art
- work/fieldnote is a full brand page with live type and seven new photos (images/fn2-*). Old fn-* images stay in the repo. To undo: `git revert` this commit.

## 2026-12-23 — [solidcore] campaign page, whiter background
- work/solidcore is live and opens from the spec list. Every page background is #FCFCFB (was #F8F8F6). To undo: `git revert -m 1` this merge.

## 2026-12-23 — Fine print between spec work and footer
- Dense block of small type (timeline, skills, tools, essays, certifications, site details) so the work clearly ends before the footer. Desktop only, hidden under 1008px. To undo: `git revert` this commit.

## 2026-12-23 — Spec work as a type list
- Spec row is three big names, no pictures, nothing on hover. Cover peek waits 3.5s; more space under the statement. To undo: `git revert` this commit.

## 2026-12-23 — Home opens on a cover
- First screen is the header and "social media marketer who can close." only; click, swipe, scroll or a key parts it onto About (js/cover.js). Header name closes it again. Shown on fresh landings only.
- About replaces the charcoal hero: new bio, same stats, links and photos. Statement marked in black, spec row uneven (0/72/32).
- To undo: `git revert -m 1` the merge, or revert this commit and the draft commits before it.

## 2026-12-23 — Photo intro off Home
- Home opens straight on the hero. js/intro.js and images/intro/ stay in the repo, not loaded.
- To bring it back: `git revert` this commit.

## 2026-12-23 — Charcoal hero, paper page, shrine red accent
- Hero container is #181818. Every page sits on #F8F8F6 (was white). Accent #A8321C on numbers, counts, footer marker and link hovers.
- Uji photo: temple red brought back up, people untouched (tools/pop_uji.py). Statement has 112px above and below; ModelLab caption sits under each picture.
- To undo: `git revert` this commit.

## 2026-12-23 — Home refinements
- Interlude label removed, ModelLab caption runs below both pictures, spec row level again, caption hover no longer overlaps "view project".
- To undo: `git revert` this commit.

## 2026-12-23 — Home recomposed (css/home.css)
- Hero sits in a warm off-white container (#FAF9F7). Home column is 1200px, nav and footer on the same edges.
- Pairs alternate 60/40, 40/60, 60/40; ModelLab's second picture drops 40px. Titles moved under the pictures. Phones now show both pictures.
- Leslie's quote moved after JC in Me; one interlude line before ModelLab. Middle spec card sits 32px lower.
- To undo: `git revert` this commit.

## 2026-12-23 — Values page removed
- Footer link gone from every page, page out of the sitemap, js/flash.js deleted. /core-values/ now forwards to About.
- To undo: `git revert` this commit.

## 2026-12-23 — Spec thumbnails as one set
- [solidcore], Bloom, Fieldnote and Still Water now share one studio setup: muted backdrop from each brand, same light and shadows, clear space around the work.
- [solidcore] tile is a still of the three framed posters (was a 2s loop). Fieldnote is four bottles on plinths. Still Water shows the real pitch slides (was the group photo).
- Still Water text now matches the pitch deck and credits the co-presenter.
- To undo: `git revert` this commit.
## 2026-12-23 — [solidcore] poster concept added
- Less space above "additional work" and "spec and concept work" (72px, 56px on phones).
- Spec row on Home is now three across: [solidcore], Bloom, Fieldnote. The [solidcore] tile is a 2s loop (six frames, 1/3s each) and links to /work/spec/#solidcore, where the three posters show in full.
- To undo: `git revert` this commit.
## 2026-12-23 — Case studies rebuilt, one look per project
- New shared layout in css/case.css (`.cx`): outcome-led opening, one-line role/dates/scope, text at 720px, visuals up to 1000px, 56px between sections (was 96px), project-specific headings, metrics only where they mean something.
- JC in Me leads with creative, five posts instead of ten. TMU has a milestone chart and an acquisition/partnerships/activation story. ModelLab opens on the two ads and says no one signed up. Fitness 19 is target vs. actual. Video research has real charts and a method section. Fieldnote uses its own palette and type.
- Bloom has its own page at /work/bloom-spec/ (was a redirect to the PDF). /work/spec/ is now a short index. Home tiles for Bloom and Fieldnote link straight to their pages.
- Corrected: the 26.1 video has the highest comment rate among videos over 100K views, not of all 166.
- To undo: `git revert` this commit.
## 2026-12-23 — Mai Mai animation fix
- The clip could get stuck paused (two scripts played/reloaded it at the same moment). Looping tiles are now run by js/calm.js only.
- The zoom is stronger and faster (17% over 8s, was 4.5% over 10s) so it reads as moving.

## 2026-12-23 — Phone layout
- Every project on the home page is full width, one shape (832:480), with a one-line title above the picture.

## 2026-12-23 — Additional work thumbnails
- Fitness 19: front desk photo. AI Video Research: table on a soft cream background. Mai Mai: same animation, colors matched to Daniel's still.

## 2026-12-23 — TMU tile: framed flyer
- Left tile is now the framed flyer scene (images/tile-tmu-poster.webp) instead of the laptop. Right tile: small post removed, photo centered.
- To undo: `git revert` this commit. The laptop files are still in the repo.

## 2026-12-23 — TMU laptop text spacing
- Header text on the TMU laptop screen moved down, closer to the posts.

## 2026-12-23 — Bigger laptops
- JC in Me and TMU laptops scaled up 6.5% (css/rec.css, `.rec__stage`).

## 2026-12-23 — TMU and ModelLab tile layouts
- TMU: laptop content fills the screen; right tile is a framed print of three real events on the concrete, with two posts taking turns on the corner.
- ModelLab: site window fills ~87% of the tile; right tile is just the texts, large, with typing dots.

## 2026-12-23 — Home intro: Ramallah photo in
- Row 2, first photo: the Ramallah workshop (from Beyond) replaces the Jerusalem group selfie.

## 2026-12-23 — Art direction pass (branch art-direction)
- Each featured pair is now "the work" (left) and "the world" (right). JC in Me: ivory linen scene + lemons on linen. TMU: concrete kept + real mixer photo with two posts. ModelLab: sharper site, morning-table setting for the phone, no empty chat gaps.
- Fitness 19: real club, darker. Mai Mai: cream Pilates studio close-up (stock, swap for real product photos). Spec work: Bloom and Fieldnote tiles, Still Water stays a link.
- Backgrounds only: saturation, highlights, shadows, clarity and light grain, tuned per photo. Interfaces untouched.
- Desktop margin 30px, hero 465px at 1440, smaller project titles. Beyond stays a footer link only (header link and photo strip tried, then removed per Daniel).
- Unsplash photo ids: LdPzzJcrPLM (linen), HzswivUN-tI (lemons), aY5uOJ2o96g (Pilates).

## 2026-12-23 — Home intro reordered
- Same nine photos. The solo bridge photo is now in the middle and the centre column all has Daniel in it (was the Jerusalem group photo, which cropped him out).

## 2026-12-23 — ModelLab chat starts on arrival, hover labels on featured tiles
- The text buddy clip opens on the typing dots, starts when the tile is 60% on screen and rewinds once it is off screen.
- JC in Me, TMU and ModelLab tiles show a result label on hover, same as the small tiles.

## 2026-12-23 — Slower home intro
- Contact sheet runs about 3s plus a 0.8s opening (was 1.2s + 0.5s), so each photo and place name can be read. Skip button and once-per-visit rule unchanged.

## 2026-12-23 — Case studies rewritten résumé style
- Same layout. One line on the job, what I did, results. Problem lines, Background and What I learned are gone.

## 2026-12-23 — Featured and additional work
- Featured: JC in Me, TMU Business Network, ModelLab (site hero in a floating window + one phone cycling through three buddy chats with typing dots, styled like itseileenyang.com's Koino row; backdrop photo by NK Lee, Unsplash). Additional: Fitness 19, Mai Mai, AI Video Research. Each is labeled by discipline. Next links follow.

## 2026-12-23 — Audit fixes and upgrades
- Facts: TMU laptop clip says "LinkedIn group", not "Instagram"; TMU case page says the 1,000+ joined the LinkedIn group. JC laptop clip says "793 at start" (1,020 − 227), so it agrees with +29%.
- Home: hero stat stays #1 in club membership sales; "see the work / résumé / copy email" row is back; "In December" wording won't go stale.
- Work is 6 projects: JC in Me, TMU, ModelLab paid social (new), Fitness 19, Mai Mai, AI Video Research. Bloom, Fieldnote and Still Water sit on /work/spec/, linked under the grid.
- New case page /work/paid-social/ with real Meta Ads numbers (5 ads, $22.87, 88 link clicks). /work/modellab/ redirects to it.
- Every case page has a "problem" line above the numbers. Next links follow the new order. "Let’s work together" closes every page except Values.
- Nav: Contact replaces Values (Values stays in the footer). Menu links to the same page close the menu first.
- Phones: white bar behind the header and case-page top row, case picture stays in the margins, footer email no longer runs into résumé, footer links are taller.
- Case labels are darker (2.5:1 to over 4.5:1). Tile videos wait for the first scroll, so the desktop home page loads about 1.5 MB instead of 3.8 MB.
- About: AI tools row in Skills, link to the paid social case.

## 2026-12-20 — Essay voice rewrite; Greg LaVecchia essay
- Views and tour essays rewritten in a plainer, more professional voice; same facts and numbers. Views drops its headers and its last sentence; tour headers now name topics.
- New essay /writing/greg-lavecchias-second-audience/ (Dec 16, 2026): how Greg LaVecchia markets himself to entrepreneurs while Bloom speaks to women. Replaces the Bloom spec essay; sources listed at the end. Old URL redirects to it. Ends with a line pointing to the Bloom spec.
- Essays list, sitemap, tour next-link and spec page link updated.

## 2026-12-20 · Footer name
- Footer name now matches the header: dk square plus DANIEL KANG in mono caps.

## 2026-12-20 · Header name
- Top-left name is now a small dk square plus DANIEL KANG in the menu's mono caps, on every page. Bowl mark removed from the header (tab icon unchanged).

## 2026-12-20 — Values: standard footer, peeking into the first screen
- Values landing (title, card, controls) fills the first screen; the same footer as every other page follows, with its top line and name showing at the bottom. Card slightly smaller on desktop.

## 2026-12-20 — Sales copy, essay dates, nav order
- Sales essay adds "the tour is discovery" and "closing is part of the service"; Fitness 19 How I sell, its intro and the About line match.
- Essay dates: Nov 12, Dec 2, Dec 18, 2026 (newest first).
- Nav order everywhere (header, phone menu, footer): work, about, values, essays, résumé. Values page header now has the essays link.

## 2026-12-20 — Footer credit
- Plain grey line next to the copyright: "inspired by people with great taste" (no link). Stacks under the copyright on phones.

## 2026-12-20 — Writing is now essays; essay text in normal capitals
- Nav, phone menu, footer, page heading, page title and essay back links say "essays" (URL stays /writing/).
- Essay body text now uses normal sentence case like Eileen's; titles and subheads stay lowercase.
- Writing, essay and 404 pages get 20px side margins on phones.

## 2026-12-20 — GitHub link
- Added github ↗ (github.com/dkang120) under contact in every footer, in the phone menu, and in the home page's structured data.

## 2026-12-20 — Landing photo: light centred on Daniel
- The soft light now centres on Daniel; his friend dims slightly and the sky and edges a little more. Still no blur, landing photo only.

## 2026-12-20 — Footer marker fix
- On a page with its own footer link (like spec work), only that link gets the square, not "work" too.

## 2026-12-20 — Removed unused files
- Deleted 47 files nothing on the site loads: old tile art (bg-*, poster-*, feed-jc-*, tpl-jc-*, old thumbs, hero-3), fn2.png, og-v3.jpg, js/cursor.js, js/made.js, css/made.css and two unused Fieldnote loops. All are still in git history.

## 2026-12-20 — One stylesheet for every page
- Every page now loads a single minified `css/site.css` instead of 5 to 7 separate CSS files (home: 49 KB → 34 KB gzipped, one request).
- `css/site.css` is built from the source files (style, mobile, desktop, ey, premium, rec, os) by `tools/build_css.py`, which `tools/bust.py` runs first. Edit the source CSS files, never site.css, then run `python3 tools/bust.py`.

## 2026-12-20 — Landing photo: soft light on Daniel
- After the intro, the Uji landing photo's background slowly dims and loses a little color while Daniel stays bright (no blur). Landing photo only; off for reduced motion.

## 2026-12-20 · Audit fixes 4: new pages, case polish, footer, share images
- New pages: /writing/ with three notes (Bloom's creator engine, what 166 videos taught about comments, the tour is the pitch), /work/fitness-19/ (case page, replaces the redirect), /work/spec/ (Bloom spec with slides), and a site-styled 404.html.
- "writing" added to the header, menu and footer on every page. Work count [08] → [09].
- More work: Fitness 19 tile links to its case page; Still Water is a dark card with "$20K"; Fieldnote added as 09.
- Case pages: "résumé ↗" fixed top right; JC and TMU meta gain a "With" field; results show as bordered cards.
- Footer: shows the email address with a copy mark; a square marks the page you're on. "spec work" goes to /work/spec/.
- Share previews: own images for JC, TMU, Fitness 19, Video Research, Fieldnote and spec work.
- Beyond: photos after the first two load lazily, all have width/height.
- Home: "Growth Marketing Intern"; richer Person data for search. Sitemap lists the new pages with lastmod.

## 2026-12-20 · Audit fixes 3: shorter intro, header bar, bowl mark, results on rows
- Intro contact sheet now runs ~1.2s plus a 0.5s opening (was ~2.9s) and waits at most 0.9s for its photos (was 2s), so there is no long blank frame.
- Desktop header gets a soft white bar once you scroll past 120px, so its text no longer sits on top of page text (blend look stays at the top).
- Bowl mark before "daniel kang" in the header on every page.
- Work rows end with the result instead of a category: 155K+ organic views, 1,000+ members, 6-channel launch plan; Fitness 19 "#1 in club sales", AI Video Research "166 videos analyzed", Still Water "$20K pitch".

## 2026-12-20 · Audit fixes 2: lighter photos and videos
- Hero 900px photos re-cut from the larger originals: 698 KB → 591 KB for the set, same look.
- More-work tiles (ModelLab, Fitness 19, Bloom, AI Video Research) get 800px and 1100px versions, so phones and the 3-across grid load 12–52 KB files instead of 45–76 KB.
- JC and TMU tile videos re-cut at 30 fps: 1.9 MB → 1.0 MB, same frame quality (?v bumped in js/rec.js).

## 2026-12-20 · Audit fixes 1: work links, lighter tiles, hero size
- "my Fitness 19 club", the #1 stat, About's "fitness 19" and the old /work/fitness-19, /work/modellab, /work/still-water-camps links now land on the visible tiles (their ids moved onto the more-work grid).
- Removed the hidden old work rows and "more work" dropdown (and js/more.js).
- JC in Me and TMU tiles: the old pictures under the video scenes no longer load (~500 KB less); each tile holds its scene poster, which the video layer reuses. Scene photos load lazily.
- Hero photo size hint matches its real width on laptops (58vw), so non-retina laptops get the 900px file.

## 2026-12-19 · About: first screen is the description with the photo

- About page on laptops: the description and the photo fill the first screen (1440×900 and 1280×800 checked); experience, skills and kind words follow below as before. Phone unchanged. Rules in css/os.css under html.ab1.

## 2026-12-19 · Values fits one screen

- Values page: header, heading, card, controls and footer fit one screen with no scrolling. The card sizes to the window height (1440×900 and 1280×800 checked) and on phone. The footer on this page is slimmer, with each column on one line on desktop. New file css/os.css, loaded only on pages with class "os" on <html>.

## 2026-12-19 · Hero: #1 sales leads the results; Fitness 19 logo sits higher

- Home hero results: the Fitness 19 line moves from third to first and reads "#1 in club membership sales" (was "188% of sales target"). It doesn't count up like the other two.
- More work: the Fitness 19 tile image drops the "#1 in club membership sales" line, and the logo sits 80px higher, just above center. The hover label is unchanged.

## 2026-12-19 — Tab icon: new file names so browsers drop the old matcha icon
- Browsers keep favicons in their own cache, which a hard refresh does not clear, so the bowl icon now lives at new paths: images/bowl-icon.svg, bowl-icon-64.png, bowl-touch-180.png (?v=5). Added root /favicon.ico (16/32/48 bowl) and /apple-touch-icon.png, which browsers request on their own. Old favicon files left in place (already the bowl).

## 2026-12-20 · Motion audit
- Removed: flip-board photo caption, hover doodles, "good afternoon" greeting, matcha cursor bowl, away-tab title, hidden JC/TMU tile timers.
- Photo caption is plain and sits at the photo's right edge, under the arrows box.
- "in progress" label leaves at once when the pointer leaves Mai Mai.
- Added: tap feedback on tiles (phones), fade-in for small work tiles, quote and closing, "copied ✓" in place on copy email, arrow nudges on hover, rolling photo counter, underlines that draw in.

## 2026-12-20 · More work: Fitness 19 tile
- Fitness 19 tile is now the club photo with the white Fitness 19 logo and the "#1 in club membership sales · Dec 2026" line, with the sign on the glass removed.

## 2026-12-20 · Values order
- "live boldly" moved from card 01 to card 12; the rest move up one.

## 2026-12-20 · Values page: centered, index-card size
- Flash card is index-card shaped (5:3, 640px wide) and the heading and card sit in one centered column on desktop.
- Space under the header matches the space above the footer on desktop and phone.

## 2026-12-20 · More work: Bloom and AI tiles
- Bloom tile now shows slide 11 of the spec deck (the TikTok slideshow with five drink cards), zoomed out so nothing is cut off, on light grey like ModelLab.
- AI Video Research tile zoomed out about 4% so the whole table fits, with the extra space matching its dark background.

## 2026-12-19 — Short tab titles
- Tab titles shortened (Daniel's pick): home is "Daniel Kang"; pages read "Values — Daniel Kang", "About — Daniel Kang", "JC in Me — Daniel Kang" and so on, with an em dash. Video research page is "Video Research — Daniel Kang". Share-preview titles (og:title) unchanged.

## 2026-12-19 — Browser tab icon: black-and-white bowl
- Tab icon is now the plain bowl silhouette with steam (option D, Daniel's pick): black on light tabs, white on dark tabs (favicon.svg media query). favicon-64.png and apple-touch-icon.png redrawn to match. Icon links bumped to ?v=4. Tab titles unchanged.

## 2026-12-19 · Home intro: contact sheet
- Nine photos fill a 3×3 sheet with the place name ticking along under "daniel kang", the others fade, and the Uji frame moves to the centre and opens into the hero photo. About 2.9s (was 3.6s).
- Same rules as before: once per session, fresh landings only, skip button, off for reduced motion, skipped on slow connections. `?intro=1` forces it for checking.

## 2026-12-19 — Values page: flashcards (replaces the deck)
- core-values: one wide black card with the full value, progress bar, ← 1 / 12 → and shuffle under it. Click, arrows or swipe move between cards with a slide. No flip and no one-word front (per Daniel). html class cv-f; js/flash.js; premium.css "Values page: flashcards" block.
- Removed the deck (js/deck.js and its CSS).

## 2026-12-19 — Values page: the deck
- core-values: page rebuilt around one card stack (html class cv-d, new section .cvx). Left: title, big 01 / 12 counter, 12 jump bars, prev / next / shuffle, hint. Right: the deck. Phone stacks title, deck, controls.
- js/deck.js: click/tap or swipe sends the top card off to the back, arrow keys and buttons work, shuffle fans the top cards. Without JS the old card grid shows.
- premium.css: "Values page: the deck" block.

## 2026-12-19 — Work tiles start early
- js/calm.js: JC, TMU and ModelLab tile clips now load a screen ahead and start a quarter screen before they appear, so they're already playing when you reach them (no freeze). Mai Mai videos keep the hold-while-scrolling rule. Tested: desktop 49 fps, phone 54 fps in a GPU-less test browser; tiles already playing on arrival.

## 2026-12-19 — Softer Work tile hover

- On hover, only the two picture boxes grow 1.5% (0.5s quint); the caption line and project number stay still, so the number no longer reaches the page edge on desktop.

## 2026-12-19 — Smoothness pass

- Work videos on the home page play once most of a tile is on screen and hold still while the page is moving, then resume about 0.14s after it stops (js/calm.js). Scroll test: 40 to 60 fps on desktop, 54 to 60 at phone width.
- While the home intro plays, the first row's videos load in the background so they start at once (skipped when Data Saver is on).
- Heros regular and DK Mono 400 are preloaded on the 8 main pages, so text shows in the right font on first paint with no shift.
- Intro photos re-cut at 840x1050 from the higher-res originals (were 640x800); intro.js ?v=2.
- Speculation rules prerender a page after a short hover on its link (Chrome/Edge). PostHog waits until a prerendered page is actually shown, so pageviews stay accurate.

## 2026-12-19 — Scroll matched to itseileenyang.com
- Checked every smooth-scroll setting against her live code. Glide (lerp .09) and wheel speed (.95) already matched.
- Changed to match: smooth scroll now runs at every window width, not only 1008px and up (touch scrolling on phones stays native, as on hers); in-page links glide with the same scroll (anchors on, and the site's own scroll-to calls use the same glide instead of a fixed 1.1s ease); nested scroll areas opt out by selector instead of allowNestedScroll, as she does. Off with reduced motion, as before.

## 2026-12-19 · Values page: card grid
- Core values now sit in light grey cards (#efefef, 12px radius), three across on desktop and stacked on phone, number top-left and value at 21px. Label reads CORE VALUES [12]. Picked from 4 mockups (branch preview-values).
- Footer: faint line moved above "Let's work together"; none below it.

## 2026-12-19 · Premium round 2 (all 8, approved)
- Home hero is compact with the gallery kept beside the text, so the work starts on the first screen.
- Work tiles sit on flat light grey cards; labels show number, name and role only.
- Projects 04–08 are a small 3-across grid (real images for Fitness 19, Bloom, AI Video Research; text tiles for ModelLab and Still Water).
- Leslie Bess quote above the footer; footer opens with "Let's work together." (30px). Quote and closing spacing tightened the same day.
- Softer, slightly slower page crossfade; JC feed shown inside a phone outline with its real stats.
- All rules live in css/premium.css under classes r1–r8 on the home page's <html>; ?r=1,4 shows only those ideas.

## 2026-12-19 — Premium pass (ideas 2–8, approved)
- Header: no white bar, hairline or tagline; small uppercase nav that floats over the page and tucks on scroll.
- Hero: button row removed; the three stats sit as quiet lines (number + mono label).
- No accent colour: hovers are black; project labels slide to "VIEW PROJECT →".
- Small mono labels in capitals site-wide; hero copy and body text unchanged.
- Tighter type: 22px leads −0.6px, body −0.16px, page titles −1.6px.
- Case pages: no site header, "← Work / name" top left, one centred column, Role · When · Where row.
- Thin scroll line on the right edge; project cards grow 1.5% on hover.
- All in css/premium.css + js/premium.js, scoped to html.pv2–pv8 so any idea can be switched off. Preview branch: preview-premium.

## 2026-12-19 — "values", not "value"
- Header, phone menu and footer label now read values.

## 2026-12-19 — Value in the header, Beyond in the footer
- Header and phone menu: Beyond is replaced by Value (the Core Values page), same spot. Footer "pages" follows the header (work, about, value).
- Footer "files": core values is replaced by beyond. The Beyond page itself stays.

## 2026-12-19 — more work on one row
- Bloom Nutrition, AI Video Research and Still Water Camps sit side by side in three equal sections on desktop. Same type, hairlines and hover; each section stacks name, line, then year and category.
- Phones keep the stacked rows, since three across won't fit.

## 2026-12-17 — TMU prints take turns in front
- The three Instagram posts on TMU's right tile trade places in one quick glide (.75s) about every 3.5 seconds. Pauses off screen, stays still with reduced motion.

## 2026-12-16 (17) — New home intro: one print, a day in photos
- Replaces the photocard drop. One still print, nine photos from morning to night, about 3.6s, then Uji opens into the hero photo.
- Still once per visit, skippable (button, Esc, Enter), off for reduced motion and slow connections.

## 2026-12-16 (16) — JC in Me tile shows the post template and the feed
- Left: three of Daniel's real posts move through one template with thin guides; photo fades, headline rises. Text is live, photos are his posts with the text lifted off.
- Right: the feed as a grid, with the post on the left lit up. Both run off one timer, pause off screen, and stay still with reduced motion.

## 2026-12-16 (15) — About: Experience follows the LinkedIn order
- Mai Mai, ModelLab, TMU Business Network, Fitness 19, JC in Me, The Master’s University. Skills order is back to what it was.

## 2026-12-16 (14) — Deeper case studies for JC in Me and TMU Business Network
- Each page opens with a resume-style summary (role, dates, three results), then Background, Process, Growth, posts, What I learned, and the owner quote on JC in Me.
- One straight image replaces the tilted photo pile. TMU posts come from Daniel's Canva.

## 2026-12-16 (13) — Bloom opens the deck, Still Water is text only
- more work order: Bloom Nutrition, AI Video Research, Still Water Camps.
- Bloom Nutrition (Work row and footer "spec work") opens the slide deck PDF in a new tab. The old page address forwards to the PDF.
- Still Water Camps stays listed in more work but no longer opens a case page. The old address forwards to the row.
- Old pages and slide images are in git history before this commit.

## 2026-12-16 (12) — Smoother "in progress", Eileen's scroll feel
- "In progress" on Mai Mai replaces the arrow instead of floating beside it as a box. It springs in and keeps up while scrolling.
- Scroll glide matches itseileenyang.com (lerp .09, wheel .95). Every block on Home, About, Beyond and Core Values fades up as it arrives (20px, .9s).

## 2026-12-16 (11) — ModelLab and Fitness 19 are text only
- Both rows keep their text and layout with no thumbnails. ModelLab still opens its site.

## 2026-12-16 (10) — No text cursor on page text
- Clicking text no longer shows a blinking cursor (seen when the browser's caret browsing is on), and the pointer stays an arrow over text. Text can still be selected.

## 2026-12-16 (9) — TMU photocards, tighter Work spacing
- TMU's right tile is three of Daniel's own Instagram posts (from his Canva) as photocard prints, like the intro. They fan out a little on hover.
- Less space between projects, and ModelLab sits closer to TMU Business Network.

## 2026-12-16 (8) — Dates on every project
- Work rows show real date ranges, matching About and the resume. "Case study", "in progress" and "visit site" stay.
- Fitness 19's line now names December, since its date slot shows the full job dates.

## 2026-12-16 (7) — Hero copy
- Intro: "Now I’m also the" is now "I’m currently the Growth Intern at Mai Mai and building ModelLab".
- Hero stats no longer show the company name under each number; the links are unchanged.

## 2026-12-16 (6) — More work sits right below Fitness 19
- Removed the gap above the more work dropdown; it shares one hairline with the Fitness 19 row.

## 2026-12-16 (5) — Slim rows match the case study captions
- ModelLab and Fitness 19 use the same type as the rest of the Work section: 22px names, 12px mono for everything else (19/11px on phones). The oversized results are gone.
- Roles added in brackets: founder (ModelLab), sales (Fitness 19).

## 2026-12-16 (4) — ModelLab and Fitness 19 are slim result rows
- The three case studies keep the big two-tile rows. ModelLab and Fitness 19 sit under them as hairline rows: name, result, status, small thumbnail.
- Fitness 19's logo tile is replaced by bars: 15 memberships a month against a target of 8 (first 2 months). They grow once on scroll. The top bar is Fitness 19 red (#BC2738, from fitness19.com).

## 2026-12-16 (3) — Work: three case studies, two that speak for themselves
- Order: Mai Mai (in progress), JC in Me, TMU Business Network, ModelLab, Fitness 19. All five keep the full-size tiles.
- ModelLab opens the live site in a new tab ("visit site" label). Fitness 19 isn't a link; its numbers are on the tile.
- /work/modellab/ and /work/fitness-19/ now redirect to their tiles. The old case pages are in git before this commit.
- JC in Me tile darkened to match TMU and ModelLab: muted blur (images/bg3-jc-*), and the card is eight posts edge to edge (thumb-jc-posts.webp) instead of a grid on white.

## 2026-12-16 (2) — Mai Mai, skills list, résumé wording
- Mai Mai (Growth Marketing Intern) is project 01 on Home, first in About's experience, and in both intros. No case page yet: the tile isn't a link, and an "in progress" label follows the mouse or shows on tap (after itseileenyang.com). js/progress.js, PostHog event in_progress_click.
- Tiles are two 6-second black-and-white loops made in Figma ("Mai Mai motion tile"): a reformer and a ring with a ball (media/mm-*.mp4, posters images/mm-*.webp). They play only on screen and stay still with reduced motion.
- Project count 8; more work is 06–08.
- About: new Skills section (replaces the credentials line); /skills/ now lands on it.
- ModelLab's homepage and About lines no longer quote ad numbers; student recruitment line leads with sales.

## 2026-12-16 — Résumé PDF updated
- New PDF from the Google Doc: Mai Mai (Growth Marketing Intern) added, Still Water Ministries removed. Résumé links bumped to v=13.

## 2026-12-15 (7) — AI Video Research is about what gets comments; Core Values text smaller
- Case rewritten around comments per 1,000 views, with three short rows and a new thumbnail (vr-table.webp). The old thumbnail had garbled characters. Homepage line updated.
- Core Values text 16/22, same as the case pages (was 22, 19 on mobile).

## 2026-12-15 (6) — Core Values page, Fitness 19 leads with membership sales
- Core Values is a page again (was a redirect to About), restyled on hairlines, linked in the footer under spec work.
- Fitness 19 case, homepage card and About now lead with #1 in club membership sales (December), up from #2 in November.

## 2026-12-15 (5) — About page matches the rest of the site
- Intro: numbers that repeated the Experience table removed. Line height 22, same as Home.
- Experience: @lats removed; order is TMU, Fitness 19, ModelLab, JC in Me, Student Recruitment. Text 16 (was 14).
- Kind words: hairlines instead of grey boxes; quotes 22 (19 on mobile). Mobile labels 11 (were 10).

## 2026-12-15 (4) — Lighter case pages
- Every case is now a one-line intro, role + dates on one line, three stats, then short "The problem" / "What I did" rows. Situation / Obstacle / Action / Result sections removed.
- Kept: Leslie's quote (JC in Me), "How I made it" (ModelLab, closed), small-sample notes (ModelLab, AI Video Research), "Targets (not results)" (Bloom).
- ModelLab stats are now the ad test numbers. Fieldnote's phone mockup is replaced by an "Open the deck" button.

## 2026-12-15 (3) — Case pages share the homepage type scale
- Case titles 48, section titles 22, body 16/22, stats 32, labels DK Mono 12 (mobile 32/19/16/26/11). Section titles were 12px mono, smaller than the text under them.
- Removed leftovers from the older layout: lines running through the section numbers, the grey Result box, and italic text with a black bar.
- Results are bullets on every case. Stat rows use the homepage's three equal columns.

## 2026-12-15 (2) — Site matches the new one-page résumé
- Résumé PDF replaced with the Dec 15 one-pager (v12). It no longer lists a GPA; the degree and Dean's List now follow the transcript.
- Opener: bio leads with #2 to #1 in membership sales; proof row is now 155K+ organic views / 1,000+ members in 9 months / 188% of sales target (was 60% of tours closed). Same numbers in the photocard intro, page description and share image (og-v4).
- Header tagline: "grows audiences, closes sales — san ramon, ca".
- About: degree is B.A. in Interdisciplinary Studies (Business Marketing and Biology); Fitness 19, TMU and JC in Me lines updated.
- Cases: Fitness 19 (#1 in December 2026, up from #2 in November), TMU (student-professional network, 0 to 1,000+ in 9 months), JC in Me (views marked organic, full dates, Santa Clarita).
- The #1 ranking is for December 2026: recheck it after the month closes.

## 2026-12-15 — One through-line: show up, then close
- Home bio: "I get people to show up, then I close them."
- About rewritten in lowercase ("hey, i'm daniel"), in Daniel's own wording instead of itseileenyang.com/about's.
- Work: 7 projects. More work is now AI Video Research, Bloom, Still Water Camps. Fieldnote is off the list; its page stays live, unnumbered. Counters and Next links updated.
- ModelLab case matches the live site: library + text buddy only, new "What I cut" row, v4 (Dec 10) in the versions strip, and new screenshots, blurs and share image. Dropped the "50+ SEO landing pages" stat (most of those pages were retired Dec 10).

## 2026-12-11 (6) — Work thumbnails: own-imagery blur, labels on top, Fitness 19 logo
- Featured work backgrounds are now a heavy blur of each project's own imagery (JC storefront + lemon, Fitness 19's promo footage, TMU event rooms, ModelLab's site), one shared blur/grade/grain so the four read as a set (images/bg2-*).
- Label row (no. · title · year · category) moved above the tiles, Eileen's order.
- Fitness 19: wide tile is just the white Fitness 19 logo centred on the blur (no photo, no card); narrow keeps the 60% card.

## 2026-12-11 (5) — Header A + "more work" dropdown
- Header (all pages, desktop): name left, mono tagline centred ("social media + sales — san ramon, ca"), work/about/beyond/résumé in one row, thin underline on the current page (draws in on hover), hairline under the header, always white. Mobile keeps name + menu, with the same hairline.
- Jumping to #work lands with the "selected work" opener right under the header (spacing moved outside the section).
- "more work" is now a dropdown: the opener row is the toggle (05–08 + thin +/−), list slides open. Open state is remembered for the session so Back from a case page lands in the same spot; links into 05–08 open it automatically. js/more.js, PostHog event more_work_toggle.

## 2026-12-11 (4) — Cursor, Eileen-style About, homepage chapters + type system
- Cursor: normal arrow is back everywhere; the matcha bowl is a smaller (22px) buddy trailing beside it. No square, no "view case" label, no hidden cursor.
- About intro rebuilt on itseileenyang.com/about: lowercase "hi! i'm daniel" with tight tracking, five story paragraphs with links into the work, personal line (matcha runs, lifting, driving range, house music in FL Studio, English/Korean, NASM), closing line + ":)". Experience table and kind words stay below.
- Work order: JC in Me, Fitness 19, TMU Business Network, ModelLab, then Bloom, Still Water, Video Research, Fieldnote (case-page counters and Next links updated).
- Homepage chapters: hero fills the first screen on desktop; "selected work [08]" and "more work 05–08" openers (hairline + mono label + count) with generous space above.
- Type system on the homepage: Heros for display/lead/body, DK Mono for every label, DK Narrow only for the name. Desktop 48/22/16/32/12, mobile 40/19/16/26/11. Featured and index project titles now match (22px Heros) and line up on the same column. Footer name now regular weight like the header; split-flap letters use DK Mono.

## 2026-12-11 (3) — Selfie into the intro, golf photo on About
- Acne Studios selfie taken off Beyond (back to 6); it's now a mid-stack polaroid in the photocard intro (after Nara), no longer the first card.
- About photo is the driving-range golf silhouette (about-portrait.webp), caption "Driving range".

## 2026-12-11 (2) — Professional first impression, personality as a reward
- Home hero always opens on Uji (the Seoul fitting-room selfie is out of the hero gallery, now 5 photos). About photo is now the Uji Bridge shot; the Acne Studios selfie moved to Beyond as 07.
- Doodles 20% smaller; on desktop they and the "good afternoon" note appear only when you hover the photo. Touch keeps them, greeting smaller.
- Home bio in normal capitalization (name + tagline stay lowercase; mono labels unchanged). ModelLab line on home + About: "3.1% CTR on early Meta tests" (spend figure stays on the case page).
- About: "Hi, I'm Daniel." and "Want to talk? Email me at…" (no ":)").
- Mobile header name now uses the same narrow face as desktop and the footer.

## 2026-12-11 — Speed pass + cursor square removed
- PostHog now loads after the page finishes loading (idle callback), and surveys are off (unused), so ~560KB of analytics JS no longer competes with the first paint.
- Fonts subset to Latin + the symbols the site uses: Geist Mono 400/500 50KB → 25KB each, Heros regular/bold 29KB → 21KB each.
- Oversized images recompressed under ~200KB: hero-2/6 2000 (366/391KB → 193KB), case-sw-photo 414 → 192KB, hero-1-900 276 → 189KB, case-tmu-3 204 → 188KB. hero-1-2000 (Nara) 867 → 230KB (very grainy photo, can't hit 200KB without visible damage). srcset widths updated to match.
- Matcha cursor: the 12px square on the pointer is gone; the bowl now sits right on the pointer.

## 2026-12-09 — "How I made it" (ModelLab, preview)
- ModelLab case page: new row 05 "How I made it", closed by default under Current result. Inside: three real earlier versions of the site (screenshots rebuilt from the modellab repo history: Nov 12, Nov 17, Dec 1) in a swipe strip, then "the call" (email signup vs. text the buddy, tap one, both verdicts show) with the buddy's real welcome texts typing in.
- Built from the page's own parts (star__sec row, mono labels, gray 12px tiles, Beyond-style captions, rose marker, --q easing). Files: css/made.css, js/made.js, images/made-modellab-1…3.webp. PostHog events: made_open, made_pick.
- Version stamps refreshed on the other pages (ey.css and return.js URLs were stale).

## 2026-12-04 (2) — Mobile galleries, decks, back-to-where-you-were
- JC in Me (mobile): the post carousel now uses a 4:5 frame, so each post shows whole instead of losing ~40% to a 4:3 crop; arrows sit under the photo.
- Bloom: the case image is now the actual 24-slide deck (images/bloom-deck-1…24.webp, rendered from the PDF) in a swipeable carousel, replacing the single cover image.
- Fieldnote (mobile): deck slides show the full 16:9 slide (no crop); arrows sit under the slide. Same for every slide-deck gallery.
- Back navigation: leaving the homepage for a case study and coming back (browser Back, swipe back, or the case page's "Work" link) returns to the exact scroll spot instead of the top. js/return.js on every page.

## 2026-12-04 — Matcha cursor
- New desktop cursor modeled on itseileenyang.com's (same layers and spring values, measured from her build): 12px white square on the pointer (difference blend) with a 30px pixel-art matcha bowl trailing on a spring.
- Over a project the bowl swaps to a heart version, grows 1.1x, and a mono "View case" label replaces the square (replaces the old boxed "View case →" tag). Shrinks on click; normal text cursor over selectable text.
- Desktop mouse only; off on touch and with reduced motion. Files: js/cursor.js, images/cursor/, styles at the end of css/ey.css.

## 2026-12-03 (5) — Cleanup: Eileen's page set, home-page style everywhere
- Pages now match her structure: Home (with the work rows), About, Beyond, plus the five case studies. Experience, Skills, Recommendation, Core Values, Contact, the Work index and the desk preview became redirects (old links still land on the right spot: About #experience / #kind-words / #contact, or Home #work). Sitemap updated.
- About rebuilt like hers: label, "Hi! I'm Daniel", four short paragraphs, portrait; then an experience list, credentials and two recommendation quotes.
- Beyond rebuilt as 3-up 4:5 tiles with the project caption line.
- Case pages: text column left, sticky media tile right (the home hero's layout); mono labels, hairline sections, rose bullets.
- Header: clock removed, nav moved to the right (Work · About | Beyond · Résumé ↗). Footer: no next-page card; email, résumé, spec work (Bloom PDF) and LinkedIn.
- Removed: Ask Daniel widget, side-project tab (Bloom now lives in the footer as "spec work ↗"), desk files.
- Copy that was lowercase is now set in capitals.

## 2026-12-03 (4) — Site-wide restyle on Eileen Yang's measured style system
- Backup of the previous site: branch `backup/pre-eileen-2026-12-03`.
- New css/ey.css (loaded last on every page): her palette (#0f0f0f / #4c4c4c / #6f6f7a / #f0f0f2 / #efefef), 1498px container with 20px gutters, 48px/-1.4px display, 16/20 body, 12px uppercase mono labels (+.02em), 12px tile radius, 24/96px rhythm, one easing curve.
- Kept Daniel's: TeX Gyre Heros (instead of Neue Haas), Geist Mono for labels (instead of Martian Mono, self-hosted, OFL), rose accent markers, his layouts, proof numbers, photocard intro and photo gallery.
- Header on every page: blend-inverting 5-column grid (wordmark · work/about · experience/beyond · résumé/contact · live San Ramon clock), letter-roll + 9px square marker, tucks on scroll; mobile gets a two-line burger.
- Footer on every page: next-page link, hairline, brand + clock, mono link lists, copy-to-clipboard email.
- Home: bio-first hero (name, one-paragraph story with linked projects, 155K+ / 1,000+ / 60%) beside the photo gallery tile, then the same two-tile project rows as Work. Old hero overlay, mobile intro and Selected work grid removed.
- Project captions now mono: number, name, result, [ category ].
- Mobile snap scrolling turned off site-wide.

## 2026-12-03 (3) — The desk (preview at /desk/, not linked yet)
- New page desk/ (noindex, not in nav or sitemap): the site as one workspace. The open notebook in the middle carries the first-10-seconds job: name, "Social media marketer who can close.", school, location, and the three proof numbers (155K+, 1,000+, 60%) with See the work / Résumé / Get in touch.
- Ten objects, each holding real content: laptop (ModelLab, live screen loop), phone (JC in Me Insights), membership card (Fitness 19), event badge (TMU), folder (Fieldnote + Bloom spec), résumé page (the real PDF), polaroids (photos), journal (core values), envelope (recommendation letters), business card (contact). Taped labels name each one, so nothing depends on hover.
- Clicking an object (or a proof number) opens a side sheet with the role, numbers, a preview and the full case study link; "Also on the desk" links related objects. Deep links: /desk/#modellab etc. Esc or the backdrop returns to the desk.
- Opened objects get a rose dot and a counter tracks how much of the desk you've seen (kept in this browser, "tidy up" resets). The matcha is just a matcha.
- Phones get the notebook first, then the objects as a two-column grid with a bottom sheet.
- PostHog events: desk_object_open, desk_link_click, desk_matcha.

## 2026-12-03 (2) — Work leads with the work
- Work: the 5-row project index and the zigzag cards are gone. Each project is now two tiles side by side (wide + narrow, 832:543, 24px apart, 96px between projects) with one caption line under them: number, name, key result, category. Phones show the wide tile only.
- One visual language for every tile: screen recordings and screenshots sit on the tile as "screens" (hairline + soft shadow, the same treatment as the case-page shots); photos run full-bleed. The dark laptop frame and black phone bezels are removed.
- Tiles: ModelLab desktop + phone loops; TMU mixer + workshop photos; JC in Me posts + the 90-day Insights summary; Fitness 19 front desk + a 60% stat tile; Fieldnote storefront desktop + phone loops. New loops are real recordings of the live sites (media/, 220–280KB).
- Hover: tiles ease up 2.5%, a rose marker appears by the number, the name nudges right, and a "View case →" label follows the cursor (desktop). Projects below the fold rise in once as they arrive.
- Home Selected work uses the same tiles (ModelLab as a screen on the tile, TMU mixer photo full-bleed).
- Fieldnote case: storefront phone uses the same screen style.

## 2026-12-03 — Motion layer, video mockups, Fieldnote case on the shared template
- Letter-roll hover on header and footer links (desktop): each letter slides up and swaps in, 22ms apart. Current page keeps its underline.
- Header tucks away after a short scroll down and comes back on any scroll up (desktop). Home still recolours over the hero photos as before.
- Lenis smooth wheel scrolling on desktop (self-hosted js/vendor/lenis.min.js, MIT). It pauses while the intro, menu, résumé preview or any dialog is open, and the site's own scrollIntoView calls (Work index, screen rail) run through it. Phones keep native scrolling. Off with reduced motion. Reverses the 11-27 "native scrolling" note; to undo, remove the two script tags.
- Screen-recording loops: ModelLab (laptop frame) on the Work feature card and home Selected work; the Fieldnote storefront in a phone over the deck on the Work card and the case page. Loops are real recordings of the live sites (media/, 150–370KB), load only when on screen, pause off screen, and keep the still poster with reduced motion or Save-Data.
- Fieldnote case page rebuilt on the same STAR template as ModelLab, TMU, JC in Me and Fitness 19: deck slides in the card stack (7 slides, 16:9), meta row, "What exists now" stats, Challenge / Brand / Storefront / Outcome, then Next: ModelLab. The live-site iframe is replaced by the phone loop. Old "duo" layout no longer used on this page.
- Copy-email on desktop already existed (11-27); unchanged.

## 2026-12-01 — Side project hanger: Bloom spec deck
- New "Side project" tab on the right edge of every page (above Ask Daniel). It slides in after a bit of scrolling (or 4s), never during the homepage intro, with one gentle peek per session.
- Clicking it opens a small card: deck cover, "Side project · Spec work", a one-line description marked "Not client work", and a link to the PDF (assets/Bloom-Spec-Daniel-Kang.pdf, 24 slides). Esc, the × or a click outside closes it; it and Ask Daniel close each other.
- Phones: the tab tucks away while scrolling down and returns on scroll up, like Ask Daniel. Hidden in print; no motion with reduced motion.
- PostHog events: `side_project_open`, `side_project_pdf_click`.
- Deliberately not on Work or Experience.

## 2026-12-01 — Audit fixes: numbers, Fitness 19 case, intro headline
- TMU Business Network: 650+ → 1,000+ members everywhere (home, Work, case, Experience, Ask Daniel); dropped the 54% / 1,200-student framing and the "in 3 months" timeframe; case now says growth came mainly from direct student invites and lists 1–2 events a week.
- JC in Me: follower growth now +29% (matches the 90-day Instagram screenshot) instead of +51%.
- ModelLab: removed the per-ad CPCs ($0.19 / $0.30) that didn't reconcile with $14.52 / 45 clicks; Work and home cards now read "3.1% CTR on 2 small Meta tests ($14.52)"; Experience uses 4.4% vs 2.7% instead of "66% higher".
- New Fitness 19 case page (work/fitness-19/) in the same STAR layout with a 3-photo gallery (club photos from fit19.com + results card); added to Work (04, Fieldnote now 05), home Selected work (replaces Fieldnote), Experience, Ask Daniel, sitemap; home 60% proof links to it.
- Home hero: supporting line rewritten to the three real proof points; added "Bay Area · Remote, hybrid or in-person · Graduating May 2027".
- Photocard intro: headline + proof card shows while the prints land.
- Work intro copy replaces "strategy meets execution".
- Fitness 19 (follow-up): single front-desk photo; stats lead with 15 memberships a month; STAR rewritten around overcoming objections; district line removed from case and Experience.
- Résumé PDF re-exported from the updated Google Doc (TMU 1,000+, JC +29%, ModelLab CPCs removed); links bumped to ?v=11.

## 2026-12-01 — Summer '16 photocard intro
- Home: a ~3.5s intro on first landing. Eleven real photos slam down as physical prints (polaroids with handwritten captions, orange date stamps, tape, film grain), getting faster, then the last print lands centre and opens into the hero. It always ends on the photo the hero opens on (Uji before noon, the Seoul fitting room after).
- Plays once per session, only on a fresh landing (not when arriving from another page on the site, not with a #link). Skip button plus Esc/Enter/Space; off for reduced motion; skipped automatically if the prints take over 1.8s to load. Skips are logged to PostHog as `home_intro_skipped`.
- New lightweight card images in images/intro/ (about 260KB total). The hero's one-time slide nudge now waits until the intro is done.

## 2026-12-01 — ModelLab ad results
- ModelLab card, Experience entry and case study now show the real Meta hook-test results (3.1% CTR vs 1.9% benchmark; red-day hook +66% CTR vs Black Friday), replacing "acquisition test in progress".
- Skills: added Stripe and UTM Tracking to match the résumé.

## 2026-11-27 (audit implementation)
- Preserved the pre-audit site on `backup/pre-audit-2026-11-27`; all work is isolated on `codex/audit-improvements-2026-11-27`.
- Added a dedicated ModelLab case study with verified live-product facts, clear free/optional Pro pricing, the acquisition funnel and an explicit “test in progress” label instead of unproven campaign results.
- Added site-wide skip links, strengthened the desktop hero’s type contrast and made Ask Daniel hide while scrolling down on mobile so it no longer covers case-study content.
- Replaced the vague TMU “countless testimonies” line with the verified Big Four matching result; labeled Fieldnote as a concept / pre-launch validation project.

## 2026-11-27 (18) — Smoother transitions, Now removed
- Now block removed from the homepage.
- View transitions: old page fades out in .18s while the new one fades in right behind it; project images glide .55s with a quick mid-swap (no doubled image); header excluded from animation; pages arriving through a transition skip the scroll-reveal fade (hook in <head>).

## 2026-11-27 (17) — Copy email, Now, résumé preview
- Desktop: clicking any email link copies it and shows a "Email copied ✓" toast (mobile still opens the mail app).
- Home: dated "Now" block (building ModelLab, Fitness 19, FL Studio, roles wanted).
- Desktop: Résumé links open an in-page PDF preview with Download / Email me; Esc or click outside closes; cmd-click still opens the file.
- Next-card copy: "Four projects, results first".

## 2026-11-27 (16)
- Tab title nudge now reads "saving you a seat 🍵" (ties to the matcha doodle).

## 2026-11-27 (15) — Tab title nudge
- After OFF+BRAND (itsoffbrand.com): 2s after the tab loses focus the title reads "I miss you 😢" (theirs: "We miss you 😢"); it resets on focus.

## 2026-11-27 (14) — Smooth page changes + stat counters
- View Transitions: pages cross-fade, header stays put, and TMU / JC in Me / Fieldnote images grow from the Work and Home thumbnails into the case page (and back). Unsupported browsers load normally; off for reduced motion.
- Hero stats count up once per visit the first time they show (real numbers stay in the HTML and aria-label).
- Work: arriving mid-page (back button) shows the projects right away.

## 2026-11-27 (13) — Work index
- Removed the "scroll for the receipts" note. Work (desktop) first screen is now an interactive project index: hover a name and its image floats beside the cursor while the other rows dim; click glides to the full project. Projects below still reveal on first scroll.

## 2026-11-27 (12) — Scroll cues
- Side screen dots (rail) hidden on every page.
- Work (desktop): projects stay hidden until the first scroll again, then reveal in sequence; a handwritten "scroll for the receipts ↓" nudge sits at the bottom and fades once you scroll.

## 2026-11-27 (11) — About reverted
- About v4 type scale and stretched photo reverted to the previous version; headline "I notice what makes people show up." reduced to 40px desktop / 32px mobile.

## 2026-11-27 (10) — About scale + reveal fix
- About: one type scale (12 caps labels · 15 gray body · 22 statements · 40–56 display); photo stretches to the text column so its top meets "About / 01" and its caption sits on the credentials line.
- Reveal-on-scroll now also fires for sections taller than the screen (Work was hidden on load after the editorial layout).

## 2026-11-27 (9) — Work option B + Beyond title
- Work (desktop): editorial layout — 56px intro, one project per row with a 44px title, result line and image alternating sides between thin rules. Mobile keeps the stacked cards; the result now sits on its own line.
- Beyond (desktop): title + framing line centered over the gallery (the reveal animation had been shifting it).

## 2026-11-27 (8) — About alignment
- Desktop: text column bottom-aligned with the photo, so the credentials line sits on the same line as "Seoul, South Korea."

## 2026-11-27 (7) — Fieldnote desktop
- Centered editorial intro (44px title) and full-width centered challenge / approach / outcome row above the two cards.

## 2026-11-27 (6) — Hero fix
- Desktop: the intro box (tagline, metrics, buttons) had dropped below the photo because the new Selected work strip sat inside <main>; the strip now sits after <main>. Metric context lines hidden in the hero (the strip below carries them).

## 2026-11-27 (5) — Final touches
- Beyond (mobile): framing line gets 24px side padding.
- About: editorial scale — 52px display headline (40 mobile), 26px pull line, 19px Perspective/Process statements, 14px gray body; duplicate sub-labels hidden visually.
- Work: card text cut to three sizes (11px label, 15px title, 13px line), no bolds, no separate metric line or "Read case study" link.
- Home (mobile): more space between the intro line, the school line and the buttons.

## 2026-11-27 (4) — Second audit round
- The Close removed: case page, images, Work card, Experience/Ask Daniel/hero links and sitemap entry. 60% now links to Experience → Fitness 19.
- Nav: Work, About | Beyond, Résumé, Contact (button). Experience moved to the mobile menu's secondary list and the footer; Next chain unchanged.
- Home: "Selected work" strip after the hero (fills the empty screen), school line made small, mobile hero drops the metric context lines.
- Work: intro line, new labels (Product & Paid Social / Community & Growth / Content & Acquisition / Brand & Digital), big metric line, "Read case study →" on each card, 3-up row under ModelLab.
- About v3: "About / 01 — I notice what makes people show up.", Perspective / Process as two large anchors, outside work folded into the accent line, credentials as one line.
- Experience: subtitle, impact line in the overview table, shorter descriptions, "Present" instead of "Now".
- Contact: "Let's connect", placeholders, marketing/sales options, field-level errors, email fallback line, full-width button on mobile.
- Handwritten Caveat notes ("the proof ↓", "start here ↓") carry the hero doodles into the inner pages.

## 2026-11-27 (3) — Menu order
- "Next →" end cards and footer links now follow the menu: Home → Work → About → Experience → Beyond → Connect. Skills and Recommendation sit muted in the footer.

## 2026-11-27 (2) — Full audit list
- Font: self-hosted TeX Gyre Heros (free Helvetica clone, closest to The Row's paid Basic Commercial), so every device matches what Macs showed. Caveat stays for handwritten notes only.
- No beige anywhere: Beyond's warm wall and gallery-light gradient removed (plain white; frames and placards kept).
- Nav: header and mobile menu now match (Work, About, Experience, Beyond, Connect); Résumé is a utility link; Connect is a small outlined button.
- Accent: dusty rose #8E5F64 (from the Acne Studios fitting-room hanger), used only for labels, numbers, arrows and focus rings.
- Home: "Marketing · Growth · Sales" label; each metric links to its case; one real h1; mobile intro no longer repeats the headline and metrics; hero photo captions no longer read twice by screen readers (alts rewritten); departures board moved left so Ask Daniel doesn't cover it.
- About v2 (v1 on branch `about-backup-2026-11-27`): Seoul fitting-room crop, what I think about / how I operate / outside work, a line tying travel to how I market, credentials row.
- Work: numbered cards (01–05), bigger crops; Fieldnote case gets challenge / approach / outcome; The Close is No. 04.
- Experience: bold impact line per role, left rule per role (rose on hover), stronger group headers, buttons to Skills and Recommendations.
- Beyond: one framing line under the title.
- Next cards say where you're going; Ask Daniel is square and flat with a rose dot.
- Mobile: 44px tap targets, global reduced-motion fallback; no horizontal overflow and zero layout shift on all 12 pages.

## 2026-11-27 — Audit pass: nav, Work, About
- Header nav cut from 7 links to 5: Work, About, Experience | Beyond, Connect. Skills and Recommendation stay in the mobile menu and footer.
- Work: ModelLab back as a featured full-width card (links out to the live site), thumbnail = live homepage screenshot (`images/thumb-modellab-site.webp`). Every card summary now leads with its result in bold.
- About (desktop): text and portrait now share one screen instead of two; "a marketer who knows how to close" is a pull line; credentials moved from a paragraph to a quiet row.
- Backup of the previous version: branch `pre-audit-2026-11-27`.

## 2026-11-26 — Résumé + skills: video research pipeline
- Résumé PDF replaced with the latest Google Doc export (v=10 everywhere): new "AI Video Research Pipeline (Personal Project)" entry.
- Skills: added Supabase and Gemini API (Software) and Short-Form Video Analysis (Skills).
- Ask Daniel: tools answer lists Supabase and the Gemini API.

## 2026-11-25 — Beyond: culture and community
- New order: Ramallah (new), Jerusalem, Uji, Osaka (Wabicha), Palo Alto, Nara; Han River removed.
- Placards get a one-line caption (`.gal__line`); Uji and Nara keep their original titles.
- Desktop wall now shows 3 frames per row (`--w` sizes frames to the narrower of width or height); frames top-aligned; BEYOND title centred over the middle frame.

## 2026-11-25 — Résumé refresh
- Résumé PDF replaced with the latest Google Doc export (v=9 everywhere).
- Experience: new TMU Business Network, JC in Me and recruitment copy.
- Skills: trimmed Software/Skills lists, added Google Ads Search Certificate, languages marked native/fluent.
- About: Google Ads Search certificate added.
- Home proof row: 3.5% engagement → 155K+ views in 90 days.
- Work + JC in Me case: 90-day results (155K+ views, +400%; 1,000+ followers, +51%; 69% non-follower views), new Instagram insights slide first in the gallery.
- Ask Daniel: social and tools answers updated.

## 2026-11-21 (late)
- Hero always opens on Uji (12am–12pm) or Acne Studios Seoul (12pm–12am), moved to slide 1.
- Home intro rebuilt in the site language: caption-style 13px white type + shadow, 20px title, square .btn (inverted for photos), soft vignette instead of a card.

## 2026-11-21 — Hero doodles: more breathing room
- Doodles sit on a wider, taller arc around Daniel's head (less cramped).
- SF café: loose, uneven scatter instead of a neat arc (`data-scatter`: fixed angle/distance/size/tilt offsets).
- Seoul fitting room: doodles keep clear of the phone (`data-avoid`).

## 2026-11-21 — Header jumping between pages
- Cause: pages and CSS are cached for 10 minutes on GitHub Pages, and hand-set `?v=` tags collided (`h2` pointed at two different stylesheets), so pages could load mismatched header CSS/markup.
- Fix: `tools/bust.py` sets every CSS/JS `?v=` to a hash of the file. Run it after any CSS/JS edit.

## 2026-11-21 — Fieldnote page
- Website card moved to the left; its thumbnail now shows the whole desktop screen (live site scaled to fit, 1440×900).
- Deck card back to the original 2×2 slide thumbnail, linking to the PDF.

## 2026-11-21 — Unslop pass (Charles Liu's skill)

- About (desktop): the long text is now left-aligned in a 560px column instead of centred (a deliberate deviation from The Row's centred editorial template, for readability).
- Work: Fieldnote thumbnail background recoloured from #f4f0ed to the card's #f8f6f5, so it no longer reads as a box inside the card.
- Cache tags bumped: style.css v=f2, thumb-fieldnote v=3.

## 2026-11-20 — Beyond as an art gallery; Nara off the opener rotation

- Hero openers: morning Uji, afternoon Seoul fitting room, evening and night SF café (never Jerusalem or Nara).
- Beyond (desktop): art-gallery wall. Every print is the same size, two per screen, each in a thin black frame with a white mat on a warm wall (#f3f0ec) under a soft gallery light, with a white museum placard below ("No. 01", italic title, place, coordinates) and a centred "BEYOND" room title. Removed "Six snapshots from outside work."

## 2026-11-20 — Hero: life doodles replace "hi, it's me!"

- Removed the "hi, it's me!" note and arrow.
- Five hand-drawn doodles of Daniel's life (iced matcha, soft serve, paper plane, dumbbell, golf flag), drawn as tapered marker strokes, pop in one by one around his head on whichever photo opens, then bob gently. Spots are chosen from candidates around the head that are fully on screen, clear of the face and off the body (`data-me` = face centre + radius).
- Legibility (color-analysis pass): white strokes with a tight dark casing and a soft shade; every doodle passes on all four openers at 1440/1280 desktop and 393/360 mobile (min Lc 54, median 84).
- Beyond unchanged.

## 2026-11-20 — Hero arrow placement + legibility, arrow chip, Beyond sizes

- "hi, it's me!": arrow tip lands beside Daniel with a small gap (Uji target derived from the original layout), same note spacing as the original; Seoul arrow comes from the left. Openers unchanged (Uji / Nara / SF café / Seoul).
- Legibility (color-analysis pass): dark casing and a soft shade behind the white arrow and note; they switch to ink with a white halo when the photo underneath is light. All four openers pass on desktop and mobile (arrows Lc 51–98, notes Lc 58–104).
- Desktop hero hint is now a small white arrow chip (ink arrow, gentle nudge) instead of handwritten text.
- Beyond (desktop): the smaller photo is ~84% of the large one; both 4:5, offset and alternating.

## 2026-11-20 — Hero openers, desktop hint, Beyond spreads, Experience polish

- Hero: "hi, it's me!" now lands on whichever photo opens and points at Daniel (face positions stored as `data-me`; placed by measuring the rendered photo, mirrored or stacked when space is tight). Openers: morning Uji, afternoon Nara, evening SF café, night Seoul fitting room. Jerusalem is never the opener.
- Desktop hero: progress bars removed; handwritten "psst… there's more →" appears after ~2s and leaves on first click.
- Beyond (desktop): editorial spreads with one large and one offset small photo per screen, alternating sides, 01–06 index numbers, small-caps city and coordinates, big "Beyond" title.
- Experience: smaller content type on mobile; "keep going ↓" nudge on desktop and mobile (fades in ~2s after landing, here and on About; fixed to the viewport bottom).

## 2026-11-20 — Desktop hero progress bars

- Desktop only: Stories-style progress bars under the header (one per photo; seen = solid, current fills in), layered above the header fade so they stay bright on dark photos. Mobile keeps its dots.

## 2026-11-20 — About: "keep going" nudge

- Handwritten "keep going ↓" (Caveat, soft grey, bobbing arrow) at the bottom of About's first screen on mobile and desktop; fades after the first scroll.

## 2026-11-20 — Departures board, time-of-day hero, desktop screen-by-screen

- Hero caption is now a split-flap departures board ("✈ NARA, JAPAN") that flips letter by letter on every slide change (desktop + mobile).
- Hero opens on the photo that fits the visitor's local time (morning Uji, afternoon Nara, evening Jerusalem, night San Francisco), with a handwritten "good evening ✦"-style greeting.
- Desktop (`css/desktop.css` + `js/desktop.js`, ≥1008px): screen-by-screen snapping, with one wheel notch or trackpad flick per screen; reveal animations; "Next: <page> →" end card above the footer; Experience sidebar pinned, plus category labels, bolder roles and hairlines; Work shows all four cards on one screen; Beyond one row per screen; Core Values, Recommendation and Connect one screen each; hero is a full 100vh. Verified at 1440×900, 1280×720 and 1920×1080.
- About: removed "which is how I ended up selling gym memberships".

## 2026-11-20 — Mobile polish + faster hero

- Hero photos slide faster on mobile and desktop (900ms → 560ms, crisper ease).
- Experience (mobile): "Experience" title pinned under the header while the three groups move beneath it; bolder role titles, smaller grey meta, hairlines between roles.
- Core Values (mobile): title pinned; only the values slide in (from the left, staggered).
- Recommendation (mobile): quotes 19 → 17px, names and links 14px.
- Screen dots on the right slightly smaller.

## 2026-11-20 — Experience categories stand out

- Category labels (Marketing & Social, Sales, Other) are now uppercase, letter-spaced ink labels: with a short rule on the desktop table, and a hairline running to the edge on mobile. Was italic grey.

## 2026-11-20 — Mobile rebuild (screen-by-screen)

Desktop is pixel-identical (verified at 1440 and 1100 on all 11 pages). All mobile work lives in `css/mobile.css` + `js/mobile.js`, loaded only at ≤1007px; mobile-only markup uses `.m-only` (hidden on desktop).

**Audit fixes**
- Fixed dead "Read the case" links on Experience (`/work/close/` → `/work/the-close/`, `/work/tmu/` → `/work/tmu-business-network/`).
- Sticky header on mobile; on Home it turns solid once you pass the photo.
- Tap targets 44–48px (menu button, drawer rows, footer links, buttons, accordions, breadcrumbs, form fields).
- Form text 16px (no iOS zoom), dropdown chevron, full-width button, labels aligned.
- Footer → end-card screen: "Next: <page>" link + compact 2-column links.
- Page titles on About, Work, Experience, Beyond, Core Values, Recommendation, Connect.
- Experience: duplicate table hidden; roles grouped (Marketing and social / Sales / Other).
- Home: intro screen ("A marketer who can close.") with See my work / Résumé / Get in touch.
- About text left-aligned; body text 15px on mobile.
- Swipe indicators: hero dots + one-time "Swipe for more photos" hint; dots + "1 / 8 · swipe" on case photo stacks.
- Recommendation: both quotes on one screen, letters open as a full-screen sheet.

**Screen-by-screen**
- Mandatory scroll snapping: every swipe moves exactly one screen (`[data-scr]`), sized to the phone (svh). Verified to fit exactly at 390×844, 375×667, 430×932 and 360×740.
- Each screen is self-contained: Beyond = one photo + caption + "n / 6"; Work = two cards per screen; case studies = photo + headline, then details + Next; Core Values = six per screen; Experience = one group per screen.
- Content eases in as each screen arrives; screen dots on the right (tap to jump); Beyond photos tap to advance; accordions open one at a time with a smooth height animation (start collapsed if they would overflow the screen).

*Deviations from therow.com mobile:* sticky header, snapping, larger type/targets, end-card footer, page titles, home intro, indicators.

## 2026-11-20 — ModelLab case page removed

- Deleted `work/modellab/` and its images (`case-modellab.webp`, `case-modellab-og.jpg`); removed from the sitemap.
- Experience → ModelLab link now opens modellab.hidanielkang.com in a new tab ("Visit ModelLab"). The Work card and TMU "Next" button already link out.

## 2026-11-20 — Color pass (Charles Liu color-analysis skill)

Measured all 12 pages at 1440×900 and 390×844, plus all 6 hero slides (APCA Lc).
- Neutrals merged into one warm family, tinted to the #f8f6f5 tile (H 49°, C 0.005): text #1D1B19 (was #1c1b1b/#212121/#000), grey text #6D6967 (was #6a6a6a, Lc 77), rules #DAD6D5 (was #ddd/#d6d6d6). 7 greys → 4. *Deviates slightly from the measured therow.com values.*
- Form field lines #d8d7d5 → #C8C5C3 (Lc 21 → 31, field-edge floor 30).
- Experience group labels: opacity .6 → var(--light) (Lc 71.5 → 77).
- Home header: dark fade on dark slides .32 → .55 and 110 → 140px (white nav over bright sky Lc 42 → 58–83); new white fade (.4) on light slides so the 11px logo reaches Lc 74–83. *Not in the therow reference.*
- Hero captions: tighter shadow plus a soft eased shade in the bottom-right corner. Worst case Lc 26–65 → 75–106 across all slides and sizes. *Not in the therow reference.*

## 2026-11-20 — ModelLab refresh

- New ModelLab thumbnail: current purple app icon + Open Sauce wordmark (`images/thumb-modellab.webp`, cache-busted `?v=2`). Geometry matches the measured original: wordmark at the same letter positions (x 494–706, y 367–404, ±1px), icon 64×64 at x 397 in the old mark's width, centered on the tile midline.
- ModelLab links now point to modellab.hidanielkang.com (Work card, TMU "Next" button, case page).
- Case page copy updated: text buddy as the core (Claude on Twilio), dropped email gate, $4.99/mo Pro plan on Stripe, updated stack.
- Experience entry for ModelLab updated to match.

## 2026-11-13 — Work page update

### Work page
- Added thumbnails for all four projects (`images/thumb-*.webp`, 1106×772, tile `#f8f6f5`, 20px radius, 553:386 ratio, measured against the reference tiles).
  - **TMU Business Network:** 2×3 logo grid (Deloitte, KPMG, EY, Thrivent, Elegant Writing, Fractional Controller).
  - **ModelLab:** logo centered in the tile.
  - **The Close:** mock sales dashboard (conversion, audience, calls, states, role table; chart labeled "Illustrative trend").
  - **Fieldnote:** 2×2 mosaic of the brand concept deck slides.
- Fieldnote card now opens the deck PDF (`files/Fieldnote-Brand-Concept.pdf`) in a new tab.
- Card labels: "The Close · Sales" and "Fieldnote · Brand Concept".
- Work order: TMU, ModelLab, The Close, Fieldnote.
- Added alt text for every thumbnail.

### TMU Business Network case page
- Replaced the AI-generated image with four real event photos (`images/case-tmu-1..4.webp`).
- New photo-stack gallery: tilted cards, click or swipe sends the top photo to the back; touch drag follows the finger; arrow keys work; left arrow brings the last photo back.
- Gallery code: `gallery()` in `tools/build.py`, `.cs` styles in `css/style.css`, stack logic in `js/main.js`.

### The Close case page
- Content rewritten to the new sales framework: new lede, challenge and summary line.
- Approach section renamed "How I run a call" with four phases: Open (~10%), Discover (~80%), Close (~10%), Follow up.
- Removed the "7 P's" mention from the takeaway.

### Case study "Next" buttons
- Now follow the Work order: TMU, ModelLab, The Close, Fieldnote, back to TMU.
- ModelLab and Fieldnote open externally (live site, PDF) in a new tab.

### TMU thumbnail
- Row spacing tightened (96px to 78px).

### Mobile menu
- Added "Core Values" to the menu list (after the first four pages).
- Added an info block under the list: Location (Bay Area, California) and Email (mailto link).
- Secondary links (elsewhere) spacing reduced from 60px to 40px; info block sits 60px below the main list, rows 20px apart, labels in the light grey.

### Fieldnote brand concept deck
- Rebuilt to measured reference specs (type sizes, hairlines, margins, swatches).
- All photography remade in an editorial style with the new frosted bottle (text printed on the glass, black cylinder cap).

### Code
- `tools/build.py`: `WORK_ORDER`, `WORK_CAT`, `EXTERNAL`, `THUMB_ALT`; thumbnails rendered via `<img>`.
- `css/style.css`: `.card__img` sizing and cover fit; Work grid is 2-up (single column under 640px, 24px gap, max width 1130px); card meta gap 7px; drawer info styles.
- All pages regenerated.

### The Close case page: sales carousel
- Replaced the AI hero image with an 8-slide hand-drawn carousel ("How I run a sales call"), shown as the same click/swipe photo stack as the TMU case page, in a portrait 4:5 variant.
- Slides follow Shelby Sapp's public call framework in my own words: cover, 10/80/10 shape, four Discover questions, presenting in their words, the close, objections, "not yet", after the call.
- New portrait gallery style (`.cs--p`), slide images `case-close-1..8.webp`, updated image alt text.
- `tools/cases.json` was re-saved with 2-space indent, so its diff is noisy.

## Known caveats
- Deloitte, KPMG and EY marks are typeset approximations, not official artwork.
- Elegant Writing and Fractional Controller marks are placeholder wordmarks.

### ModelLab thumbnail
- `images/thumb-modellab.webp` now shows the redesigned ModelLab logo (curve mark + lowercase wordmark), same 1106x772 canvas, background and text height (37px) as before. Other thumbnails untouched.

- 2026-11-16: Fieldnote brand concept deck: recentered slide 1 bottle photos; slides 3 and 4 bottles moved down with the added headroom filled in brand clay tones (slide 3 cap completed).
- 2026-11-16: Fieldnote card thumbnail (`images/thumb-fieldnote.webp`) regenerated from the updated deck slides, same 2×2 layout.
- 2026-11-16: Résumé PDF replaced with the new version (`assets/Daniel-Kang-Resume.pdf`, link cache-buster ?v=2).

## 2026-11-21 — TMU story page, Fieldnote split page, Skills page

### TMU Business Network case page
- Rebuilt in The Close's format: a 7-slide portrait carousel (`images/case-tmu-soar-1..7.webp`, generated by `tools/tmu_slides.py`): cover, starting line, S, O, A, R, takeaway funnel.
- Accordions removed: challenge, SOAR (S/O/A one-liners + R stats), "How we did it" (the 4 plan points, 2×2) are all visible at once. Fits one screen at 1280×800 and up.
- "Why it matters" moved onto slide 7; Channels row dropped from meta (covered by the plan).

### Work page
- TMU thumbnail is now the networking-mixer photo (`thumb-tmu.webp`, cover fit).
- Fieldnote card opens the new `work/fieldnote/` page instead of the PDF.

### Fieldnote page (`work/fieldnote/`)
- Two panes side by side: the brand deck (PDF rendered to `images/fieldnote-deck-1..7.webp`, scrollable, with an Open PDF link) and the live site (iframe of dkang120.github.io/fieldnote).
- Mobile: same two panes, swipe sideways between them.
- The Close's "Next" button now goes here.

### Skills page (`skills/`)
- New page after Experience in the header, drawer and footer on every page. Lists Software, Skills, Certifications and Languages from the résumé.

### Code
- Asset versions bumped to `?v=g1`. `tools/build.py` NAV updated, but build.py is still behind the hand-edited HTML, so don't run it.
- 2026-11-21 (later): TMU case page goes back to the original 4-photo gallery (SOAR slides removed; `tools/tmu_slides.py` kept if they're wanted again). SOAR, plan, results and a one-line "Why it matters" stay in the text column, which still fits one screen down to 1440×720. Asset versions bumped to `?v=g2`.
- 2026-11-21: Résumé PDF replaced with the latest Google Doc export (skills moved up top; High Ticket Sales → Conversion Optimization). Skills page updated to match. Résumé links now ?v=3.
- 2026-11-21: TMU story block changed from SOAR to Challenge → Opportunity → Results (standalone challenge section folded in).
- 2026-11-21: Desktop scrolling fixed: removed the wheel-hijack handler (it locked input for 750ms per gesture and swallowed trackpad momentum) and removed scroll snapping (each wheel notch was snapping back to the section top). Scroll is now native both ways; rail dots and reveal animations still work. desktop.css/js ?v=g3.
- 2026-11-21: Desktop header split around the centred logo: About, Work, Experience, Skills on the left; Beyond, Recommendation, Connect on the right (`.nav--right`). Mobile unchanged.
- 2026-11-21: TMU page trimmed: shorter lede, Where = university only, one-line Challenge/Opportunity, shorter stat labels, 'How' items cut to a few words each, 'Why it matters' removed. More spacing between sections; photo stack enlarged (gallery up to 46vw / 640px tall).
- 2026-11-21: TMU page rewritten as a story: bigger title (24px), 2-sentence intro, then Situation / Obstacle / Action / Result as bullet lists (`.star`). Meta, C/O/R block and How grid removed.
- 2026-11-21: TMU Situation/Obstacle/Action/Result bullets rewritten to Daniel's wording.
- 2026-11-21: TMU story redesigned as a connected timeline: numbered nodes on a line (draws down on reveal), stage labels with taglines (Where it started / What stood in the way / What we did / Three months later), and a highlighted Result panel with big stats and the testimony as a pull-quote. Title 26px.
- 2026-11-21: Reverted the TMU story visuals/walkthrough (too hard to read); back to the timeline version. Asset versions ?v=h3.
- 2026-11-21: Header right side reordered: Recommendation, Beyond, Connect.
- 2026-11-21: Mobile menu and footer reordered to match the header: Recommendation before Beyond (Core Values stays after Beyond in the menu).
- 2026-11-21: Home hero doodles now sit evenly on a ring around Daniel's head (5 icons, 72° apart, one at 12 o'clock; ring shrinks to stay on screen) instead of a 2/3 split.
- 2026-11-21: TMU work thumbnail is now a framed print: mixer photo zoomed out (62% width) with a white mat border and soft shadow on the tile background.
- 2026-11-21: Hero doodles back to the original arc placement (2 left, 3 right); the even ring was reverted. TMU framed-print thumbnail stays.
- 2026-11-21: Hero doodles paired by row: plane level with soft serve, matcha level with golf; dumbbell centered above the head (moves up, or between plane and soft serve, if it would overlap).
- 2026-11-21: Hero doodles placed on a halo: one ~210° arc over Daniel's head (ear level → over the top → ear level), evenly spaced left to right: golf, plane, matcha, soft serve, dumbbell. Oval sized from the head (rx 2.25R, ry fits under the header).
- 2026-11-21: Uji opener: halo icons 25% bigger and arc 15% wider (data-halo="1.25" on that slide) so they read against the temple roof. Seoul and SF openers unchanged.

## 2026-11-21 — Fixes from the independent screening review (social-first positioning)
- Home (desktop): positioning card over the opening photo — "Social media marketer who can close.", one-line intro, See my work / Résumé buttons. Mobile intro copy updated to match.
- The Close: Results moved first and open by default (\`acc--keep\`, never auto-collapsed); "14K audience sold into" replaced with "188% of monthly membership target".
- Experience: removed the unsourced "(industry average ~38%)".
- TMU: intro now states Daniel's own role ("As Director of Marketing, I led outreach and our channels.").
- Work: one-line summary under every card. Fieldnote page: title + 2-sentence intro on what it is and what Daniel did.
- 2026-11-21: Résumé PDF re-exported from the updated Google Doc (social-first: headline, Marketing & Social / Sales sections, closer role added, hidanielkang.com link, Meta Ads and the ~38% claim removed, YBTJ fixed; still one page). Links ?v=4.
- 2026-11-21: Résumé redesigned for readability (two pages allowed): full bullet detail restored, 10.5pt body, 12pt section headings with matching 1pt rules, 115% line spacing, space between entries, entries kept together across the page break, HubSpot / en-dash fixes. Links ?v=5.
- 2026-11-21: Résumé: added Fieldnote (Brand Concept) as first Volunteering & Projects entry; typography/spacing matched to Daniel's reference PDF (24/12/10pt TNR, 100% line spacing, 11.5pt pitch, 1.5pt rule under Education and 0.75pt under other headings, heading gaps 25.3–27.6pt). Links ?v=6.

## 2026-11-21 — Fixes from the second screening review
- Work: The Close thumbnail is now the real cover slide as a framed print (was a mock dashboard with an "Illustrative trend" chart).
- Home: proof row (650+ members in 3 months · 3.5% engagement rate · 60% tour-to-member) on the desktop card and mobile intro; phones now open with headline + proof + See my work over the photo (\`.hero-m\`, soft dark fade).
- Experience: Student Recruitment moved to Sales; @lats line matches the résumé (no 14K claim); Fitness 19 numbers framed as "first 2 months"; ModelLab description aligned with the résumé; HK Animal Hospital 120-hour veterinary internship added under freelance.
- Skills: Meta Ads removed; "Korean" to match the résumé. Fieldnote page links fieldnotela.com.
- 2026-11-21: Résumé: Fitness 19 metrics framed as first 2 months; 'Cold-called'. Links ?v=7.
- 2026-11-21: New JC in Me case study (work/jc-in-me/): 10 posts from Daniel's tenure (Apr 2026 branded series + 3 Reels covers, pulled from the public account) in a portrait photo stack; Situation/Obstacle/Action/Result with 30-day results and Leslie Bess's quote; links to the account. Card leads the Work page (framed-prints thumbnail); Experience JC in Me entry links to it; sitemap updated.
- 2026-11-21: Work trimmed to 4 cards: TMU, JC in Me, The Close, Fieldnote (ModelLab removed; still on Experience and the résumé). Next-buttons follow that order.
- 2026-11-21: Colour audit (charles-color-analysis, APCA): mobile hero scrim .40→.55 and proof labels solid white 12px (worst backdrop L 0.65→0.56; labels Lc ~-45→-88); swipe hint bg .42→.55; 11px grey labels (proof, star tags, skills headings, desktop eyebrow) → 12px; Result-panel labels #5F5B59 (Lc 72→78).
- 2026-11-22: Résumé PDF replaced with the latest Google Doc export (Meta Ads Manager added to Software; Paid Social A/B Testing added to Skills; new ModelLab bullet on the Meta Ads A/B test). Skills page and Experience ModelLab entry updated to match. Résumé links now ?v=8.
- 2026-12-23: Home hero photos share one film grade (`tools/grade_hero.py`, always starts from the ungraded originals in commit faa34d5); intro Uji frame matched. Page background stays white.
- 2026-12-23: Contact taken out of the header and menu on every page (the contact section above the footer stays). Fixed the Uji focus copy: the grade had flattened its transparency, turning the friend into a black silhouette.
- 2026-12-23: "Let’s work together" shrunk from a section to one slim row above the footer, every page.
- 2026-12-23: Spec work page removed (old links redirect to Work) and taken out of the footer, breadcrumbs and sitemap. [solidcore] tile no longer clicks; Bloom and Fieldnote still open their pages. Still Water Camps stays as plain text. "Let’s work together" is now a line under San Ramon in the footer, same type.
- 2026-12-23: Still Water Camps line removed from Home (spec count now 3); "let’s work together" removed from the footer.
