<?php
/**
 * Content types. Each type is described once in cada_types(); the admin screens, the fields and the saving
 * are all generated from that description, so adding a field means adding one line here.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }

/** Groups a card can belong to: key => where it shows on the site. New keys can be typed in the editor. */
function cada_card_sets() {
	return array(
		'quick' => 'Home: quick links under the hero', 'domains' => 'Home: four domains', 'connect' => 'Home: "Everything you need" chips',
		'ecosystem' => 'Home: ecosystem rows', 'help-routes' => 'Home: "Get help" buttons', 'pillars' => 'About: four pillars',
		'purpose' => 'About: purpose', 'governance' => 'About: board and advisers', 'why' => 'Business: why CADA', 'stages' => 'Business: seven stages',
		'sectors' => 'Business: sectors (also the form\'s sector list)', 'facilities' => 'Business: shared facilities', 'incentives' => 'Business: support and incentives',
		'space-summary' => 'Spaces: summary figures', 'zones' => 'Spaces: master plan zones', 'process' => 'Spaces: how to secure space',
		'connectivity' => 'Connectivity: links', 'utilities' => 'Connectivity: utilities', 'sustainability' => 'Sustainability: how', 'skills' => 'Talent: programmes',
		'events' => 'Community: events', 'community' => 'Community: commitments', 'thanks-next' => 'Thank-you page: what next',
	);
}
function cada_layouts() {
	return array(
		'section' => 'Standard section (heading + content)', 'hero' => 'Hero banner (large image, page heading)', 'media' => 'Image beside text',
		'cta' => 'Call-to-action band (dark, with buttons)', 'bare' => 'Content only (no heading, full control)',
		'domains' => 'Home: four domains', 'connect' => 'Home: "Everything you need"', 'ecosystem' => 'Home: ecosystem rotator', 'help' => 'Home: "Get help"',
	);
}
function cada_etypes() { return array( '' => 'Not set', 'invest' => 'Investment / leasing', 'alliance' => 'Alliance / partnership', 'general' => 'General' ); }

function cada_types() {
	$etype = array( 'etype', 'Enquiry type opened by the button', 'select', cada_etypes() );
	return array(
		'cada_section' => array(
			'plural' => 'Page sections', 'singular' => 'Section', 'title' => 'Name of this section (for your reference only)', 'editor' => true, 'image' => 'Section image',
			'box' => 'Section settings',
			'fields' => array(
				array( 'page', 'Page', 'page', null, 'The page this section appears on.' ),
				array( 'layout', 'Layout', 'select', cada_layouts() ),
				array( 'eyebrow', 'Small label above the heading', 'text', null, '', 'section media' ),
				array( 'title', 'Heading', 'text', null, 'Shown on the site. Leave empty for no heading.', 'section media hero cta domains connect ecosystem help' ),
				array( 'lead', 'Intro text under the heading', 'textarea', null, '', 'section media hero cta connect ecosystem help' ),
				array( 'crumb', 'Breadcrumb label', 'text', null, 'Text after "Home /". Leave empty on the home page.', 'hero' ),
				array( 'alt', 'Image description (for screen readers)', 'text', null, '', 'hero media connect' ),
				array( 'flip', 'Put the image on the right', 'check', null, '', 'media' ),
				array( 'badge_big', 'Badge on the image: large text', 'text', null, '', 'media' ),
				array( 'badge_small', 'Badge on the image: small text', 'text', null, '', 'media' ),
				array( 'link_text', 'Button or link text', 'text', null, 'Section: shown beside the heading. Call-to-action: the main button.', 'section media cta' ),
				array( 'link_url', 'Button or link address', 'text', null, 'For example /about/#members. Leave empty on a call-to-action to open the enquiry form.', 'section media cta' ),
				array( 'link_style', 'Link style', 'select', array( '' => 'None', 'more' => 'Text link with arrow', 'btn' => 'Button', 'enquire-invest' => 'Button that opens the enquiry form (investment)', 'enquire-alliance' => 'Button that opens the enquiry form (alliance)', 'enquire-general' => 'Button that opens the enquiry form (general)' ), '', 'section media' ),
				array( 'etype', 'Enquiry type opened by the button', 'select', cada_etypes(), '', 'cta' ),
				array( 'brochure', 'Also show the "Download brochure" button', 'check', null, '', 'cta' ),
				array( 'anchor', 'Anchor name', 'text', null, 'Lets menus link straight to this section, e.g. "roadmap" gives /about/#roadmap. Letters and hyphens only.', 'section media domains connect ecosystem help' ),
				array( 'class', 'Style', 'select-free', array( '' => 'White background', 'alt' => 'Tinted background', 'alt spaces-intro' => 'Tinted background, spaces intro', 'page' => 'Inner page hero' ), 'Background of the section.', 'section media hero' ),
			),
			'columns' => array( 'page' => 'Page', 'layout' => 'Layout' ),
		),
		'cada_card' => array(
			'plural' => 'Cards', 'singular' => 'Card', 'title' => 'Card title', 'image' => 'Card image (only used by the image-based groups)',
			'box' => 'Card details',
			'fields' => array(
				array( 'set', 'Group', 'select-free', cada_card_sets(), 'Decides where the card appears. Cards in a group are shown in their "Order".' ),
				array( 'text', 'Text', 'textarea' ),
				array( 'icon', 'Icon', 'icon' ),
				array( 'tag', 'Small label', 'text', null, 'For example "Phase 1", an event date, a timing such as "Week 1", or the zone letter.' ),
				array( 'tagc', 'Label colour', 'select-free', array( '' => 'Default', 'green' => 'Green', 'amber' => 'Amber', 'red' => 'Red' ), 'Zones: a colour code such as #2D517F.' ),
				array( 'foot', 'Footer note', 'text', null, 'For example "Typical space: <b>Hangars</b>" or an event venue.' ),
				array( 'href', 'Link address', 'text', null, 'Makes the whole card a link. /find-space/ or #brochure (the brochure file).' ),
				array( 'go', 'Link text', 'text' ),
				$etype,
				array( 'feature', 'Highlight this card', 'check' ),
				array( 'alt', 'Image description (for screen readers)', 'text' ),
				array( 'imgpos', 'Image focus', 'text', null, 'Optional. Which part of the image to keep in view, e.g. "center top" or "center 78%".' ),
				array( 'cls', 'Extra style name', 'text', null, 'Leave as is unless a developer asks.' ),
			),
			'columns' => array( 'set' => 'Group' ),
		),
		'cada_stat' => array(
			'plural' => 'Stats', 'singular' => 'Stat', 'title' => 'Label (e.g. acres)', 'box' => 'Figure',
			'fields' => array(
				array( 'group', 'Shown in', 'select-free', array( 'home' => 'Home: the numbers', 'sustainability' => 'Sustainability targets', 'talent' => 'Talent at a glance' ) ),
				array( 'num', 'Number', 'text', null, 'Digits only, e.g. 40000. Commas are added automatically.' ),
				array( 'pre', 'Before the number', 'text', null, 'e.g. ₹' ),
				array( 'suf', 'After the number', 'text', null, 'e.g. %, + or " cr"' ),
				array( 'desc', 'Description', 'text' ),
			),
			'columns' => array( 'group' => 'Shown in', 'num' => 'Number' ),
		),
		'cada_leader' => array(
			'plural' => 'Leadership', 'singular' => 'Leader', 'title' => 'Name', 'image' => 'Photo', 'box' => 'Details',
			'fields' => array( array( 'role', 'Title', 'text' ), array( 'bio', 'Short bio', 'textarea', null, 'Kept for reference. The current design shows the name, title and photo only.' ) ),
			'columns' => array( 'role' => 'Title' ),
		),
		'cada_milestone' => array(
			'plural' => 'Roadmap', 'singular' => 'Milestone', 'title' => 'Milestone', 'box' => 'Details',
			'fields' => array( array( 'year', 'Year', 'text' ), array( 'text', 'Text', 'textarea' ), array( 'state', 'Status', 'select', array( '' => 'Upcoming', 'now' => 'In progress', 'done' => 'Done' ) ) ),
			'columns' => array( 'year' => 'Year', 'state' => 'Status' ),
		),
		'cada_space' => array(
			'plural' => 'Spaces', 'singular' => 'Space', 'title' => 'Name of the space', 'image' => 'Photo', 'box' => 'Listing details',
			'fields' => array(
				array( 'cat', 'Category', 'space-cat', null, 'Used by the filter buttons. Categories are listed in Site settings.' ),
				array( 'type', 'Type of space', 'text' ), array( 'zone', 'Zone', 'text' ), array( 'size', 'Size', 'text' ),
				array( 'price', 'Indicative rate', 'text' ), array( 'status', 'Status label on the photo', 'text' ),
			),
			'columns' => array( 'cat' => 'Category', 'size' => 'Size' ),
		),
		'cada_story' => array(
			'plural' => 'News and stories', 'singular' => 'Story', 'title' => 'Headline', 'image' => 'Picture', 'box' => 'Story details',
			'fields' => array(
				array( 'kind', 'Kind', 'select', array( 'news' => 'In the news', 'announce' => 'Announcement', 'stories' => 'Story', 'resources' => 'Resource' ) ),
				array( 'source', 'Source or label', 'text', null, 'e.g. "DT Next" or "Featured · 25 November 2026".' ),
				array( 'url', 'Link address', 'text', null, 'Full web address, a page such as /talent/, or #brochure.' ),
				array( 'external', 'Opens another website (new tab)', 'check' ),
				array( 'cta', 'Link text', 'text', null, 'e.g. "Read the report". The arrow is added automatically.' ),
				array( 'summary', 'Summary', 'textarea', null, 'Shown on the featured story only.' ),
				array( 'featured', 'Feature at the top of the News page', 'check', null, 'Tick on one story only.' ),
			),
			'columns' => array( 'kind' => 'Kind', 'source' => 'Source' ),
		),
		'cada_partner' => array(
			'plural' => 'Partners', 'singular' => 'Partner', 'title' => 'Name', 'image' => 'Logo', 'box' => 'Details',
			'fields' => array( array( 'cat', 'Category', 'partner-cat' ), array( 'label', 'Label under the logo', 'text' ) ),
			'columns' => array( 'cat' => 'Category', 'label' => 'Label' ),
		),
		'cada_faq' => array(
			'plural' => 'FAQs', 'singular' => 'Question', 'title' => 'Question', 'box' => 'Answer',
			'fields' => array( array( 'answer', 'Answer', 'textarea' ), array( 'group', 'Shown on', 'select-free', array( 'spaces' => 'Spaces and land page', 'contact' => 'Contact page' ) ) ),
			'columns' => array( 'group' => 'Shown on' ),
		),
	);
}

/* ---------------------------------------------------------------- registration */
add_action( 'init', function () {
	foreach ( cada_types() as $type => $cfg ) {
		$s = $cfg['singular']; $p = $cfg['plural'];
		$supports = array( 'title', 'page-attributes' );
		if ( ! empty( $cfg['editor'] ) ) { $supports[] = 'editor'; $supports[] = 'revisions'; }
		if ( ! empty( $cfg['image'] ) ) { $supports[] = 'thumbnail'; }
		register_post_type( $type, array(
			'labels' => array(
				'name' => $p, 'singular_name' => $s, 'menu_name' => $p, 'all_items' => $p, 'add_new' => 'Add new', 'add_new_item' => 'Add ' . strtolower( $s ),
				'edit_item' => 'Edit ' . strtolower( $s ), 'new_item' => 'New ' . strtolower( $s ), 'search_items' => 'Search', 'not_found' => 'Nothing here yet.',
				'featured_image' => isset( $cfg['image'] ) ? $cfg['image'] : 'Image', 'set_featured_image' => 'Choose image', 'remove_featured_image' => 'Remove image', 'use_featured_image' => 'Use this image',
				'attributes' => 'Order',
			),
			'public' => false, 'show_ui' => true, 'show_in_menu' => 'cada', 'show_in_rest' => false, 'exclude_from_search' => true,
			'hierarchical' => false, 'supports' => $supports, 'has_archive' => false, 'rewrite' => false,
		) );
	}
} );

add_filter( 'enter_title_here', function ( $text, $post ) {
	$t = cada_types();
	return isset( $t[ $post->post_type ] ) ? $t[ $post->post_type ]['title'] : $text;
}, 10, 2 );

/* ---------------------------------------------------------------- fields (meta boxes) */
add_action( 'add_meta_boxes', function () {
	foreach ( cada_types() as $type => $cfg ) {
		add_meta_box( 'cada_fields', $cfg['box'], 'cada_fields_box', $type, 'normal', 'high' );
	}
	add_meta_box( 'cada_page_seo', 'Search engine text and "Next page" teaser', 'cada_page_box', 'page', 'normal', 'default' );
	add_meta_box( 'cada_page_sections', 'Sections on this page', 'cada_page_sections_box', 'page', 'normal', 'high' );
} );

function cada_field_choices( $kind, $opts ) {
	if ( 'page' === $kind ) {
		$o = array( '' => 'Choose a page' );
		foreach ( get_pages( array( 'sort_column' => 'menu_order,post_title' ) ) as $pg ) { $o[ $pg->ID ] = $pg->post_title; }
		return $o;
	}
	if ( 'icon' === $kind ) { return array( '' => 'No icon' ) + array_combine( cada_icon_names(), cada_icon_names() ); }
	if ( 'space-cat' === $kind ) { return cada_pairs( cada_opt( 'space_cats' ) ); }
	if ( 'partner-cat' === $kind ) { return cada_pairs( cada_opt( 'partner_cats' ) ); }
	return (array) $opts;
}

function cada_fields_box( $post ) {
	$cfg = cada_types()[ $post->post_type ];
	wp_nonce_field( 'cada_save', 'cada_nonce' );
	echo '<table class="form-table cada-fields" role="presentation"><tbody>';
	foreach ( $cfg['fields'] as $f ) {
		list( $key, $label, $kind ) = $f;
		$opts = isset( $f[3] ) ? $f[3] : null; $help = isset( $f[4] ) ? $f[4] : ''; $only = isset( $f[5] ) ? $f[5] : '';
		$val = get_post_meta( $post->ID, '_cada_' . $key, true );
		if ( 'page' === $key && ! $val && isset( $_GET['cada_page'] ) ) { $val = absint( $_GET['cada_page'] ); }
		$id = 'cada_' . $key; $name = 'cada[' . $key . ']';
		echo '<tr' . ( $only ? ' data-layouts="' . esc_attr( $only ) . '"' : '' ) . '><th scope="row"><label for="' . esc_attr( $id ) . '">' . esc_html( $label ) . '</label></th><td>';
		switch ( $kind ) {
			case 'textarea':
				echo '<textarea class="large-text" rows="3" id="' . esc_attr( $id ) . '" name="' . esc_attr( $name ) . '">' . esc_textarea( $val ) . '</textarea>';
				break;
			case 'check':
				echo '<input type="hidden" name="' . esc_attr( $name ) . '" value="0"><label><input type="checkbox" id="' . esc_attr( $id ) . '" name="' . esc_attr( $name ) . '" value="1"' . checked( $val, '1', false ) . '> Yes</label>';
				break;
			case 'text':
				echo '<input type="text" class="large-text" id="' . esc_attr( $id ) . '" name="' . esc_attr( $name ) . '" value="' . esc_attr( $val ) . '">';
				break;
			default:
				$choices = cada_field_choices( $kind, $opts );
				$free = in_array( $kind, array( 'select-free', 'space-cat', 'partner-cat' ), true );
				if ( '' !== (string) $val && ! isset( $choices[ $val ] ) ) { $choices[ $val ] = $val; }
				echo '<select id="' . esc_attr( $id ) . '" name="' . esc_attr( $name ) . '">';
				foreach ( $choices as $k => $t ) { echo '<option value="' . esc_attr( $k ) . '"' . selected( (string) $val, (string) $k, false ) . '>' . esc_html( $t ) . '</option>'; }
				echo '</select>';
				if ( 'select-free' === $kind ) { echo ' <input type="text" name="cada_new[' . esc_attr( $key ) . ']" value="" placeholder="or type a new one" class="regular-text" style="max-width:220px">'; }
		}
		if ( $help ) { echo '<p class="description">' . esc_html( $help ) . '</p>'; }
		echo '</td></tr>';
	}
	echo '</tbody></table>';
	if ( 'cada_section' === $post->post_type ) {
		// Only show the settings that the chosen layout uses.
		echo "<script>(function(){var s=document.getElementById('cada_layout');if(!s)return;function f(){document.querySelectorAll('.cada-fields tr[data-layouts]').forEach(function(r){r.style.display=(' '+r.getAttribute('data-layouts')+' ').indexOf(' '+s.value+' ')<0?'none':''})}s.addEventListener('change',f);f()})();</script>";
		echo '<p class="description">The main content of the section goes in the editor above. Words in square brackets such as <code>[cada_cards set="why"]</code> pull in a list that is edited elsewhere under CADA Site; see CADA Site &gt; Guide.</p>';
	}
}

function cada_clean( $value, $kind ) {
	$value = is_string( $value ) ? trim( wp_unslash( $value ) ) : '';
	if ( 'check' === $kind ) { return '1' === $value ? '1' : '0'; }
	return current_user_can( 'unfiltered_html' ) ? $value : wp_kses_post( $value );
}

add_action( 'save_post', function ( $post_id, $post ) {
	if ( ! isset( $_POST['cada_nonce'] ) || ! wp_verify_nonce( sanitize_key( $_POST['cada_nonce'] ), 'cada_save' ) ) { return; }
	if ( defined( 'DOING_AUTOSAVE' ) && DOING_AUTOSAVE ) { return; }
	if ( wp_is_post_revision( $post_id ) || ! current_user_can( 'edit_post', $post_id ) ) { return; }
	$types = cada_types();
	if ( isset( $types[ $post->post_type ] ) && isset( $_POST['cada'] ) && is_array( $_POST['cada'] ) ) {
		foreach ( $types[ $post->post_type ]['fields'] as $f ) {
			if ( ! array_key_exists( $f[0], $_POST['cada'] ) ) { continue; }
			$v = cada_clean( $_POST['cada'][ $f[0] ], $f[2] );
			if ( 'select-free' === $f[2] && ! empty( $_POST['cada_new'][ $f[0] ] ) ) { $v = cada_clean( $_POST['cada_new'][ $f[0] ], 'text' ); }
			update_post_meta( $post_id, '_cada_' . $f[0], wp_slash( $v ) );
		}
	}
	if ( 'page' === $post->post_type && isset( $_POST['cada_pg'] ) && is_array( $_POST['cada_pg'] ) ) {
		foreach ( array( 'seo_title', 'seo_desc', 'teaser' ) as $k ) {
			if ( isset( $_POST['cada_pg'][ $k ] ) ) { update_post_meta( $post_id, '_cada_' . $k, wp_slash( sanitize_text_field( wp_unslash( $_POST['cada_pg'][ $k ] ) ) ) ); }
		}
	}
}, 10, 2 );

/* ---------------------------------------------------------------- page screen */
function cada_page_box( $post ) {
	wp_nonce_field( 'cada_save', 'cada_nonce' );
	$rows = array(
		'seo_title' => array( 'Browser tab and search result title', 'e.g. About CADA | Chettinad Aerospace Development Alliance' ),
		'seo_desc'  => array( 'Search result description', 'One or two sentences.' ),
		'teaser'    => array( '"Next page" teaser', 'One line shown in the band at the bottom of the previous page.' ),
	);
	echo '<table class="form-table" role="presentation"><tbody>';
	foreach ( $rows as $k => $r ) {
		echo '<tr><th scope="row"><label for="cada_pg_' . esc_attr( $k ) . '">' . esc_html( $r[0] ) . '</label></th><td><input type="text" class="large-text" id="cada_pg_' . esc_attr( $k ) . '" name="cada_pg[' . esc_attr( $k ) . ']" value="' . esc_attr( get_post_meta( $post->ID, '_cada_' . $k, true ) ) . '"><p class="description">' . esc_html( $r[1] ) . '</p></td></tr>';
	}
	echo '</tbody></table><p class="description">The "Order" number of a page (Page panel &gt; Order) sets the sequence of the "Next" band. Pages with order 0 have no "Next" band.</p>';
}
function cada_page_sections_box( $post ) {
	$secs = cada_items( 'cada_section', array( 'page' => $post->ID ) );
	$layouts = cada_layouts();
	echo '<p>This page is built from the sections below, shown top to bottom. Click one to edit its text and image.</p><ol style="margin-left:1.4em">';
	foreach ( $secs as $s ) {
		$l = cada_m( $s, 'layout' );
		echo '<li><a href="' . esc_url( get_edit_post_link( $s->ID ) ) . '"><strong>' . esc_html( $s->post_title ) . '</strong></a> <span style="color:#646970">(' . esc_html( isset( $layouts[ $l ] ) ? $layouts[ $l ] : $l ) . ', order ' . (int) $s->menu_order . ')</span></li>';
	}
	echo '</ol>';
	if ( ! $secs ) { echo '<p><em>No sections yet.</em></p>'; }
	echo '<p><a class="button" href="' . esc_url( admin_url( 'post-new.php?post_type=cada_section&cada_page=' . $post->ID ) ) . '">Add a section to this page</a> <a class="button" href="' . esc_url( admin_url( 'edit.php?post_type=cada_section&cada_page=' . $post->ID ) ) . '">Manage sections</a></p>';
}

/* ---------------------------------------------------------------- list screens: columns, filters, order */
function cada_column_label( $type, $key, $val ) {
	if ( 'cada_section' === $type && 'page' === $key ) { return $val ? get_the_title( (int) $val ) : ''; }
	foreach ( cada_types()[ $type ]['fields'] as $f ) {
		if ( $f[0] === $key ) {
			$choices = cada_field_choices( $f[2], isset( $f[3] ) ? $f[3] : null );
			return isset( $choices[ $val ] ) && in_array( $f[2], array( 'select', 'select-free', 'space-cat', 'partner-cat' ), true ) ? $choices[ $val ] : $val;
		}
	}
	return $val;
}
add_action( 'admin_init', function () {
	foreach ( cada_types() as $type => $cfg ) {
		add_filter( "manage_{$type}_posts_columns", function ( $cols ) use ( $cfg ) {
			$new = array();
			foreach ( $cols as $k => $v ) {
				if ( 'date' === $k ) { continue; }
				$new[ $k ] = $v;
				if ( 'title' === $k ) { foreach ( $cfg['columns'] as $ck => $cl ) { $new[ 'cada_' . $ck ] = $cl; } $new['cada_order'] = 'Order'; }
			}
			return $new;
		} );
		add_action( "manage_{$type}_posts_custom_column", function ( $col, $post_id ) use ( $type ) {
			if ( 'cada_order' === $col ) { echo (int) get_post_field( 'menu_order', $post_id ); return; }
			if ( 0 === strpos( $col, 'cada_' ) ) { $k = substr( $col, 5 ); echo esc_html( wp_strip_all_tags( cada_column_label( $type, $k, get_post_meta( $post_id, '_cada_' . $k, true ) ) ) ); }
		}, 10, 2 );
	}
} );
/** The field a list screen can be filtered by. */
function cada_filter_field( $type ) {
	$map = array( 'cada_section' => 'page', 'cada_card' => 'set', 'cada_stat' => 'group', 'cada_faq' => 'group', 'cada_story' => 'kind', 'cada_space' => 'cat', 'cada_partner' => 'cat' );
	return isset( $map[ $type ] ) ? $map[ $type ] : '';
}
add_action( 'restrict_manage_posts', function ( $type ) {
	$key = cada_filter_field( $type );
	if ( ! $key ) { return; }
	foreach ( cada_types()[ $type ]['fields'] as $f ) {
		if ( $f[0] !== $key ) { continue; }
		$choices = cada_field_choices( $f[2], isset( $f[3] ) ? $f[3] : null );
		unset( $choices[''] );
		$cur = isset( $_GET[ 'cada_' . $key ] ) ? sanitize_text_field( wp_unslash( $_GET[ 'cada_' . $key ] ) ) : '';
		echo '<select name="cada_' . esc_attr( $key ) . '"><option value="">All: ' . esc_html( strtolower( $f[1] ) ) . '</option>';
		foreach ( $choices as $k => $t ) { echo '<option value="' . esc_attr( $k ) . '"' . selected( $cur, (string) $k, false ) . '>' . esc_html( $t ) . '</option>'; }
		echo '</select>';
	}
} );
add_action( 'pre_get_posts', function ( $q ) {
	if ( ! is_admin() || ! $q->is_main_query() ) { return; }
	$type = $q->get( 'post_type' );
	if ( ! is_string( $type ) || ! isset( cada_types()[ $type ] ) ) { return; }
	if ( ! $q->get( 'orderby' ) ) { $q->set( 'orderby', array( 'menu_order' => 'ASC', 'ID' => 'ASC' ) ); }
	$key = cada_filter_field( $type );
	if ( $key && ! empty( $_GET[ 'cada_' . $key ] ) ) {
		$q->set( 'meta_query', array( array( 'key' => '_cada_' . $key, 'value' => sanitize_text_field( wp_unslash( $_GET[ 'cada_' . $key ] ) ) ) ) );
	}
	if ( ! $q->get( 'posts_per_page' ) || $q->get( 'posts_per_page' ) < 100 ) { $q->set( 'posts_per_page', 100 ); }
} );
add_filter( 'edit_posts_per_page', function ( $n, $type ) { return isset( cada_types()[ $type ] ) ? 100 : $n; }, 10, 2 );

/* ---------------------------------------------------------------- section editor: keep the markup exactly as written */
add_filter( 'tiny_mce_before_init', function ( $init ) {
	$screen = function_exists( 'get_current_screen' ) ? get_current_screen() : null;
	if ( $screen && 'cada_section' === $screen->post_type ) {
		$init['wpautop'] = false;
		$init['verify_html'] = false;
		$init['forced_root_block'] = false;
		$init['indent'] = false;
		$init['extended_valid_elements'] = 'a[*],div[*],span[*],p[*],button[*],section[*],hr[*],b[*],i[*],small[*],ul[*],ol[*],li[*],h1[*],h2[*],h3[*],h4[*],img[*],iframe[*]';
		$init['valid_children'] = '+a[div|span|small|h3|p|b|img],+p[a|b|span|small|br]';
	}
	return $init;
} );

/* "Edit sections" shortcut in the black toolbar when viewing a page. */
add_action( 'admin_bar_menu', function ( $bar ) {
	if ( is_admin() || ! is_singular( 'page' ) || ! current_user_can( 'edit_pages' ) ) { return; }
	$bar->add_node( array( 'id' => 'cada-sections', 'title' => 'Edit sections of this page', 'href' => admin_url( 'edit.php?post_type=cada_section&cada_page=' . get_queried_object_id() ) ) );
}, 90 );
