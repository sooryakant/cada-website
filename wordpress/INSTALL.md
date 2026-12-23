# CADA on WordPress: install on Hostinger

What is in this folder:

| Path | What it is |
| --- | --- |
| `cada-theme.zip` | The installable theme. This is the only file you upload. |
| `cada/` | The theme source (same as the zip, minus the pictures, which are copied in from `/assets` when the zip is built). |
| `cada/data/content.json` | The starter content: every page, section, card, stat, leader, milestone, space, story, partner, FAQ, menu and setting of the static site. |
| `tools/export_content.py` | Regenerates the starter content, form markup, CSS and JS from `src/build.py`. |
| `tools/build_theme.sh` | Runs the exporter and rebuilds `cada-theme.zip`. |
| `EDITING.md` | Where each piece of content is edited in wp-admin. |

No plugins are needed. The static site in the repo root is untouched and stays the source of truth until the switch.

## 1. Install WordPress (about 5 minutes)

1. hPanel > **Websites** > **Add website** (or **Manage** the existing one) > choose **WordPress**.
2. Language: **English (United States)** or **English (UK)**. Create the admin email and a strong password. Skip every "pre-built site", "AI builder", template and plugin suggestion.
3. Domain: pick `cada-india.com`. If the domain still points at GitHub Pages, choose Hostinger's free **temporary domain** for now and connect the real one in step 6.
4. When it finishes, open **Admin Panel** (wp-admin).

## 2. Upload and activate the theme

1. wp-admin > **Appearance** > **Themes** > **Add New Theme** > **Upload Theme**.
2. Choose `cada-theme.zip` (about 10 MB) > **Install Now** > **Activate**.
   If the upload is refused for size: hPanel > **Advanced** > **PHP Configuration** > **PHP Options** > set `upload_max_filesize` and `post_max_size` to 64M, save, retry. (Or upload the zip with hPanel **File Manager** to `public_html/wp-content/themes/` and use **Extract**.)

## 3. Import the content (one click)

1. A blue notice appears at the top of wp-admin: **Import CADA starter content**. Click it. (It is also at **CADA Site > Guide**, at the bottom.)
2. Wait 10 to 30 seconds. You land on the Guide with "Starter content imported".

The import creates the 12 pages, 63 page sections, all lists, the three menus and the site settings, copies the pictures and the brochure into the Media Library, sets the Home page as the front page and sets permalinks to "Post name".

## 4. Check three settings

1. **Settings > Permalinks**: "Post name" should be selected. Click **Save Changes** once anyway (this writes the rewrite rules).
2. **CADA Site > Site settings**: confirm
   - Contact email: `info@cada-india.com`
   - Where enquiries are sent: the Google Apps Script address (already filled in; it is the same one the static site uses)
   - Map latitude / longitude: `10.1600` / `78.7870`
   - Brochure file: filled in automatically
3. **Settings > General**: Site Title "CADA". **Settings > Reading**: leave "Discourage search engines" ticked until the real domain is live, then untick it.

## 5. Tidy up what Hostinger pre-installs

- **Plugins**: keep **LiteSpeed Cache** (speed). Hostinger's own plugins are optional. Delete Hello Dolly, Akismet and any page builder or AI plugin: the theme does not use them.
- **Pages**: delete "Sample Page". **Posts**: delete "Hello world!".
- **Users**: add each editor with the role **Editor** (edits all content). Give **Administrator** only to whoever manages Site settings, menus and users.

## 6. Go live on www.cada-india.com

1. hPanel > **Domains**: connect `cada-india.com` to this website (if you started on a temporary domain: Websites > Manage > **Change domain**; Hostinger rewrites the addresses for you).
2. At the domain registrar, point the domain at Hostinger (nameservers, or the A record and `www` CNAME that hPanel shows). This is the moment the static GitHub Pages site stops being served.
3. hPanel > **Security > SSL**: install the free certificate, then turn on **Force HTTPS**.
4. wp-admin > **Settings > General**: both addresses should read `https://www.cada-india.com`.
5. Open the site and send one test enquiry from the Contact page. Confirm it appears in the CADA Enquiries Google Sheet and that the thank-you page shows a reference number.
6. LiteSpeed Cache > **Toolbox > Purge All** after any change that does not show up straight away.

Old addresses such as `/about.html` redirect to `/about/` automatically.

## Updating the theme later

When a developer changes code or design: edit the static source as today, run `bash wordpress/tools/build_theme.sh`, then upload the new `cada-theme.zip` (Appearance > Themes > Add New > Upload > **Replace current with uploaded**). Content edited in wp-admin is in the database and is not touched by a theme update. Do **not** press "Reset to the starter content" on a live site: it discards wp-admin edits.
