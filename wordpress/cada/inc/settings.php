<?php
/** "CADA Site" admin menu: Site settings and the Guide. */
if ( ! defined( 'ABSPATH' ) ) { exit; }

function cada_setting_fields() {
	return array(
		'Contact' => array(
			array( 'email', 'Contact email', 'text', 'Shown in the footer, on the Contact page and wherever [cada_email] is used.' ),
			array( 'address', 'Address line in the footer', 'text' ),
		),
		'Enquiry form' => array(
			array( 'form_endpoint', 'Where enquiries are sent', 'text', 'The Google Apps Script web address that writes enquiries to the CADA Enquiries sheet. Leave it alone unless the sheet changes. If empty, enquiries are only saved in the visitor\'s browser.' ),
			array( 'drawer_eyebrow', 'Enquiry panel: small label', 'text' ),
			array( 'drawer_title', 'Enquiry panel: heading', 'text' ),
			array( 'drawer_intro', 'Enquiry panel: intro text', 'textarea' ),
		),
		'Map' => array(
			array( 'map_lat', 'Latitude', 'text', 'e.g. 10.1600' ),
			array( 'map_lng', 'Longitude', 'text', 'e.g. 78.7870' ),
			array( 'map_zoom', 'Zoom (1 far to 20 close)', 'text' ),
			array( 'map_type', 'Map type', 'select', '', array( 'h' => 'Satellite with labels', 'k' => 'Satellite', 'm' => 'Road map', 'p' => 'Terrain' ) ),
			array( 'map_title', 'Map description (for screen readers)', 'text' ),
		),
		'Announcement bar' => array(
			array( 'announce_text', 'Text', 'text', 'Leave empty to hide the bar.' ),
			array( 'announce_link_text', 'Link text', 'text' ),
			array( 'announce_link_url', 'Link address', 'text', 'e.g. /news/' ),
		),
		'Footer' => array(
			array( 'footer_name', 'Name under the logo', 'text', 'Use <br> for a line break.' ),
			array( 'footer_desc', 'Description', 'textarea' ),
			array( 'footer_copy', 'Copyright line', 'text' ),
			array( 'footer_note', 'Small print', 'text' ),
		),
		'Files and lists' => array(
			array( 'brochure_url', 'Brochure file', 'file', 'The PDF behind every "Download brochure" button.' ),
			array( 'space_cats', 'Space categories (filter buttons)', 'textarea', 'One per line: key | Label. The key is what you pick on each space.' ),
			array( 'partner_cats', 'Partner categories (filter buttons)', 'textarea', 'One per line: key | Label.' ),
			array( 'search_index', 'Search box entries', 'textarea-big', 'One per line: Title | Description | Link | keywords | top. Add "top" to show the entry before anything is typed.' ),
		),
	);
}

add_action( 'admin_menu', function () {
	add_menu_page( 'CADA Site', 'CADA Site', 'edit_pages', 'cada', '', 'dashicons-admin-site-alt3', 3 );
	add_submenu_page( 'cada', 'Site settings', 'Site settings', 'manage_options', 'cada-settings', 'cada_settings_page' );
	add_submenu_page( 'cada', 'Guide', 'Guide', 'edit_pages', 'cada-guide', 'cada_guide_page' );
}, 9 );

add_action( 'admin_init', function () {
	register_setting( 'cada', 'cada_options', array( 'type' => 'array', 'sanitize_callback' => 'cada_sanitize_options' ) );
} );
function cada_sanitize_options( $in ) {
	$out = get_option( 'cada_options', array() );
	foreach ( cada_setting_fields() as $fields ) {
		foreach ( $fields as $f ) {
			if ( ! isset( $in[ $f[0] ] ) ) { continue; }
			$v = trim( (string) $in[ $f[0] ] );
			if ( 'email' === $f[0] ) { $v = sanitize_email( $v ); }
			elseif ( in_array( $f[0], array( 'form_endpoint', 'brochure_url' ), true ) ) { $v = esc_url_raw( $v ); }
			elseif ( in_array( $f[2], array( 'textarea', 'textarea-big' ), true ) ) { $v = wp_kses_post( $v ); }
			else { $v = wp_kses_post( $v ); }
			$out[ $f[0] ] = $v;
		}
	}
	return $out;
}

function cada_settings_page() {
	wp_enqueue_media();
	echo '<div class="wrap"><h1>Site settings</h1>';
	if ( isset( $_GET['settings-updated'] ) ) { echo '<div class="notice notice-success is-dismissible"><p>Settings saved.</p></div>'; }
	echo '<p>Details used across the whole site. Change a value and press Save.</p><form method="post" action="options.php">';
	settings_fields( 'cada' );
	foreach ( cada_setting_fields() as $group => $fields ) {
		echo '<h2>' . esc_html( $group ) . '</h2><table class="form-table" role="presentation"><tbody>';
		foreach ( $fields as $f ) {
			$key = $f[0]; $val = cada_opt( $key ); $id = 'cada_opt_' . $key; $name = 'cada_options[' . $key . ']';
			echo '<tr><th scope="row"><label for="' . esc_attr( $id ) . '">' . esc_html( $f[1] ) . '</label></th><td>';
			if ( 'textarea' === $f[2] || 'textarea-big' === $f[2] ) {
				echo '<textarea class="large-text code" rows="' . ( 'textarea-big' === $f[2] ? 14 : 4 ) . '" id="' . esc_attr( $id ) . '" name="' . esc_attr( $name ) . '">' . esc_textarea( $val ) . '</textarea>';
			} elseif ( 'select' === $f[2] ) {
				echo '<select id="' . esc_attr( $id ) . '" name="' . esc_attr( $name ) . '">';
				foreach ( $f[4] as $k => $t ) { echo '<option value="' . esc_attr( $k ) . '"' . selected( $val, $k, false ) . '>' . esc_html( $t ) . '</option>'; }
				echo '</select>';
			} else {
				echo '<input type="text" class="large-text" id="' . esc_attr( $id ) . '" name="' . esc_attr( $name ) . '" value="' . esc_attr( $val ) . '">';
				if ( 'file' === $f[2] ) { echo '<p><button type="button" class="button cada-pick" data-target="' . esc_attr( $id ) . '">Choose or upload a file</button></p>'; }
			}
			if ( ! empty( $f[3] ) ) { echo '<p class="description">' . esc_html( $f[3] ) . '</p>'; }
			echo '</td></tr>';
		}
		echo '</tbody></table>';
	}
	submit_button();
	echo '</form></div>';
	echo "<script>document.querySelectorAll('.cada-pick').forEach(function(b){b.addEventListener('click',function(){var f=wp.media({title:'Choose a file',multiple:false});f.on('select',function(){document.getElementById(b.dataset.target).value=f.state().get('selection').first().toJSON().url});f.open()})});</script>";
}

function cada_guide_page() {
	$u = function ( $type, $q = '' ) { return esc_url( admin_url( 'edit.php?post_type=' . $type . $q ) ); };
	echo '<div class="wrap" style="max-width:860px"><h1>How to edit the CADA site</h1>';
	echo '<p>Nothing here needs code. Find the thing you want to change in the table, open it, edit, and press <strong>Update</strong>. The change is live at once.</p>';
	echo '<table class="widefat striped"><thead><tr><th>To change</th><th>Go to</th></tr></thead><tbody>';
	$rows = array(
		array( 'Headings, paragraphs, buttons or the main image of any part of a page', '<a href="' . $u( 'cada_section' ) . '">CADA Site &gt; Page sections</a>. Filter by page at the top. Or open the page on the site and click "Edit sections of this page" in the black toolbar.' ),
		array( 'A list of cards (why CADA, sectors, facilities, events, quick links, zones, process steps and so on)', '<a href="' . $u( 'cada_card' ) . '">CADA Site &gt; Cards</a>. Filter by group.' ),
		array( 'The headline numbers', '<a href="' . $u( 'cada_stat' ) . '">CADA Site &gt; Stats</a>' ),
		array( 'Leadership names, titles and photos', '<a href="' . $u( 'cada_leader' ) . '">CADA Site &gt; Leadership</a>' ),
		array( 'Roadmap milestones', '<a href="' . $u( 'cada_milestone' ) . '">CADA Site &gt; Roadmap</a>' ),
		array( 'Spaces and land listings', '<a href="' . $u( 'cada_space' ) . '">CADA Site &gt; Spaces</a>' ),
		array( 'News, announcements, stories and the featured story', '<a href="' . $u( 'cada_story' ) . '">CADA Site &gt; News and stories</a>' ),
		array( 'Partner logos', '<a href="' . $u( 'cada_partner' ) . '">CADA Site &gt; Partners</a>' ),
		array( 'Frequently asked questions', '<a href="' . $u( 'cada_faq' ) . '">CADA Site &gt; FAQs</a>' ),
		array( 'Contact email, map position, announcement bar, footer text, brochure file, enquiry destination, search entries', '<a href="' . esc_url( admin_url( 'admin.php?page=cada-settings' ) ) . '">CADA Site &gt; Site settings</a>' ),
		array( 'The menus at the top and in the footer', '<a href="' . esc_url( admin_url( 'nav-menus.php' ) ) . '">Appearance &gt; Menus</a>. To edit the small grey text under a menu link, open Screen Options (top right) and tick "Description".' ),
		array( 'A page\'s browser title, search description, or its place in the "Next" sequence; adding a new page', '<a href="' . $u( 'page' ) . '">Pages</a>' ),
		array( 'The logo', 'Appearance &gt; Customize &gt; Site Identity' ),
	);
	foreach ( $rows as $r ) { echo '<tr><td>' . esc_html( $r[0] ) . '</td><td>' . wp_kses_post( $r[1] ) . '</td></tr>'; }
	echo '</tbody></table>';
	echo '<h2>Good to know</h2><ul style="list-style:disc;margin-left:1.4em">';
	echo '<li><strong>Order.</strong> Every item has an "Order" number. Lower numbers come first. Items are numbered 10, 20, 30 so there is room to slot a new one in between.</li>';
	echo '<li><strong>Images.</strong> Use the "Image" box on the right of an item and pick from the Media Library or upload a new picture. Keep photos under about 500 KB.</li>';
	echo '<li><strong>Square-bracket codes.</strong> In a section you may see something like <code>[cada_cards set="why"]</code>. That is where a list appears. Leave the code in place and edit the list itself under Cards, Stats, and so on.</li>';
	echo '<li><strong>Links.</strong> Write links to your own pages as <code>/about/</code> or <code>/business/#testing</code>. Use <code>#brochure</code> to link to the brochure file.</li>';
	echo '<li><strong>Adding a page.</strong> Pages &gt; Add New, give it a title, publish, then add sections to it from the "Sections on this page" box and add it to a menu.</li>';
	echo '<li><strong>Undo.</strong> Sections keep their history: open a section and use "Revisions" to go back to an earlier version.</li>';
	echo '<li><strong>Do not rename</strong> the web addresses (slugs) of the Contact, Track and Enquiry received pages. The enquiry form relies on them.</li>';
	echo '</ul>';
	echo '<h2>Square-bracket codes</h2><p><code>[cada_cards set="…" cols="c2|c3" hover="0" style="summary|process|event"]</code>, <code>[cada_stats group="home|sustainability|talent"]</code>, <code>[cada_leaders]</code>, <code>[cada_roadmap]</code>, <code>[cada_spaces]</code>, <code>[cada_plan]</code>, <code>[cada_partners limit="6" filters="0"]</code>, <code>[cada_stories kind="news" limit="3"]</code>, <code>[cada_news]</code>, <code>[cada_faq group="spaces|contact"]</code>, <code>[cada_map]</code>, <code>[cada_email link="1"]</code>, <code>[cada_enquiry_form id="contact-form"]</code>, <code>[cada_pillars]</code>, <code>[cada_quick]</code>, <code>[cada_icon name="arrow" class="ico"]</code>.</p>';
	cada_import_panel();
	echo '</div>';
}
