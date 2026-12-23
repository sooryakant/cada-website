# Editing the CADA site in WordPress

Everything below is done in wp-admin under **CADA Site** (left menu). Open the item, change it, press **Update**. The same guide is built into wp-admin at **CADA Site > Guide**.

## What is edited where

| To change | Go to |
| --- | --- |
| Headings, intro text, paragraphs, buttons and the main image of any part of a page | **Page sections**. Filter by page. Or view the page while logged in and click **Edit sections of this page** in the black toolbar. |
| Card lists: quick links, four domains, ecosystem rows, "Get help" buttons, pillars, purpose, why CADA, seven stages, sectors, shared facilities, incentives, space summary figures, master plan zones, process steps, connectivity links and distances, utilities, sustainability, skills programmes, events, community commitments, thank-you "what next" | **Cards**. Filter by group. |
| Headline numbers (home, sustainability, talent) | **Stats** |
| Leadership: name, title, photo | **Leadership** |
| Roadmap milestones and their status | **Roadmap** |
| Space listings: name, type, zone, size, rate, photo, category | **Spaces** |
| News, announcements, stories, the featured story | **News and stories** |
| Partner logos and labels | **Partners** |
| FAQs (Spaces page and Contact page) | **FAQs** |
| Contact email, footer address and text, announcement bar, map coordinates and zoom, brochure PDF, enquiry destination address, enquiry panel wording, filter categories, search entries | **Site settings** |
| Top menu and footer link columns (labels, order, the grey description text) | **Appearance > Menus** |
| Browser title, search description, "Next page" teaser and sequence; new pages | **Pages** |
| Logo | **Appearance > Customize > Site Identity** |
| Any picture | The **Image** box on the item, which opens the Media Library |

## How a page is put together

A page is a stack of **sections**. Each section has a layout (hero banner, standard section, image beside text, call-to-action band, and four home-page specials), a few fields (heading, intro, link, image) and a content area. Sections are ordered by their **Order** number.

Where a section shows a list, its content area holds a code in square brackets, for example `[cada_cards set="why" cols="c3"]`. Leave the code where it is and edit the list itself under Cards, Stats and so on. To add a card to that list, add a new card and choose the same group.

To add a new section: Page sections > Add new, pick the page and layout, fill in the fields, set the Order, publish. To add a new page: Pages > Add New, publish, add sections to it, then add it to a menu.

Links to your own pages are written as `/about/` or `/business/#testing`. `#brochure` always points to the current brochure file.

## What still needs a developer

- The design itself: colours, fonts, spacing, layouts (`cada/css/site.css`, generated from `src/`).
- The enquiry form's fields, labels and drop-down options (`cada/template-parts/enquiry-form.html`), except the **sector list**, which follows the Sectors cards, and the panel heading and intro, which are in Site settings.
- The thank-you and track-an-enquiry page wording and logic (`template-parts/thanks.html`, `track.html`, `js/site.js`).
- The master plan drawing (`template-parts/plan.svg`). The zone names and descriptions beside it are Cards.
- The icon set (`inc/icons.php`). Editors choose from the existing icons.
- A few fixed labels: "Enquire now", "Download brochure", "Track an enquiry", "Next", "Enquire about this space", "Size", "Indicative rate", the News filter names, "Pillar 01".
- New kinds of layout or new kinds of list.

Enquiry attachments are still recorded by file name only, exactly as on the static site.
