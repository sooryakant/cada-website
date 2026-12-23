<?php
/**
 * One-click starter content. Reads data/content.json (generated from the static site) and creates the pages,
 * sections, lists, menus and settings, and copies the theme's pictures into the Media Library.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }

add_action( 'admin_notices', function () {
	if ( get_option( 'cada_imported' ) || ! current_user_can( 'manage_options' ) ) { return; }
	$screen = get_current_screen();
	if ( $screen && 'cada-site_page_cada-guide' === $screen->id ) { return; }
	echo '<div class="notice notice-info"><p><strong>CADA theme:</strong> the site content has not been loaded yet. <a class="button button-primary" style="margin-left:8px" href="' . esc_url( wp_nonce_url( admin_url( 'admin-post.php?action=cada_import' ), 'cada_import' ) ) . '">Import CADA starter content</a></p></div>';
} );

function cada_import_panel() {
	if ( ! current_user_can( 'manage_options' ) ) { return; }
	echo '<h2>Starter content</h2>';
	if ( isset( $_GET['cada_done'] ) ) { echo '<div class="notice notice-success inline"><p>Starter content imported. <a href="' . esc_url( home_url( '/' ) ) . '">View the site</a>.</p></div>'; }
	if ( get_option( 'cada_imported' ) ) {
		echo '<p>The starter content was imported on ' . esc_html( get_option( 'cada_imported' ) ) . '. Importing again is not needed.</p>';
		echo '<p><a class="button" onclick="return confirm(\'This deletes every CADA section, card, stat, leader, milestone, space, story, partner and FAQ, including your edits, and loads the original starter content again. Continue?\')" href="' . esc_url( wp_nonce_url( admin_url( 'admin-post.php?action=cada_import&reset=1' ), 'cada_import' ) ) . '">Reset to the starter content</a></p>';
	} else {
		echo '<p><a class="button button-primary" href="' . esc_url( wp_nonce_url( admin_url( 'admin-post.php?action=cada_import' ), 'cada_import' ) ) . '">Import CADA starter content</a></p>';
	}
}

add_action( 'admin_post_cada_import', function () {
	if ( ! current_user_can( 'manage_options' ) ) { wp_die( 'Not allowed.' ); }
	check_admin_referer( 'cada_import' );
	$result = cada_import( ! empty( $_GET['reset'] ) );
	if ( is_wp_error( $result ) ) { wp_die( esc_html( $result->get_error_message() ) ); }
	wp_safe_redirect( admin_url( 'admin.php?page=cada-guide&cada_done=1' ) );
	exit;
} );

if ( defined( 'WP_CLI' ) && WP_CLI ) {
	WP_CLI::add_command( 'cada import', function ( $args, $assoc ) {
		$r = cada_import( ! empty( $assoc['reset'] ) );
		if ( is_wp_error( $r ) ) { WP_CLI::error( $r->get_error_message() ); }
		WP_CLI::success( 'CADA starter content imported: ' . wp_json_encode( $r ) );
	} );
}

/** Copy one theme picture into the Media Library (once) and return its attachment ID. */
function cada_import_image( $file ) {
	static $done = array();
	if ( ! $file ) { return 0; }
	if ( isset( $done[ $file ] ) ) { return $done[ $file ]; }
	$existing = get_posts( array( 'post_type' => 'attachment', 'post_status' => 'inherit', 'meta_key' => '_cada_source', 'meta_value' => $file, 'numberposts' => 1, 'fields' => 'ids' ) );
	if ( $existing ) { return $done[ $file ] = (int) $existing[0]; }
	$path = CADA_DIR . '/assets/' . $file;
	if ( ! is_readable( $path ) ) { return $done[ $file ] = 0; }
	$up = wp_upload_bits( $file, null, file_get_contents( $path ) );
	if ( ! empty( $up['error'] ) ) { return $done[ $file ] = 0; }
	$type = wp_check_filetype( $up['file'] );
	$id = wp_insert_attachment( array( 'post_mime_type' => $type['type'], 'post_title' => preg_replace( '/\.[^.]+$/', '', $file ), 'post_status' => 'inherit' ), $up['file'] );
	if ( is_wp_error( $id ) || ! $id ) { return $done[ $file ] = 0; }
	wp_update_attachment_metadata( $id, wp_generate_attachment_metadata( $id, $up['file'] ) );
	update_post_meta( $id, '_cada_source', $file );
	return $done[ $file ] = (int) $id;
}

function cada_import_post( $type, $title, $meta, $order = 0, $content = '', $image = '' ) {
	$id = wp_insert_post( wp_slash( array( 'post_type' => $type, 'post_status' => 'publish', 'post_title' => $title, 'post_content' => $content, 'menu_order' => (int) $order ) ), true );
	if ( is_wp_error( $id ) ) { return 0; }
	foreach ( $meta as $k => $v ) { update_post_meta( $id, '_cada_' . $k, wp_slash( (string) $v ) ); }
	if ( $image ) { $att = cada_import_image( $image ); if ( $att ) { set_post_thumbnail( $id, $att ); } }
	return $id;
}

function cada_import( $reset = false ) {
	$json = json_decode( (string) file_get_contents( CADA_DIR . '/data/content.json' ), true );
	if ( ! is_array( $json ) ) { return new WP_Error( 'cada', 'data/content.json is missing or unreadable.' ); }
	if ( get_option( 'cada_imported' ) && ! $reset ) { return new WP_Error( 'cada', 'Starter content is already imported.' ); }
	require_once ABSPATH . 'wp-admin/includes/image.php';
	require_once ABSPATH . 'wp-admin/includes/file.php';
	require_once ABSPATH . 'wp-admin/includes/media.php';
	if ( function_exists( 'set_time_limit' ) ) { @set_time_limit( 300 ); }
	// Keep the import quick: store pictures as they are, without generating extra sizes.
	add_filter( 'intermediate_image_sizes_advanced', '__return_empty_array', 99 );
	add_filter( 'big_image_size_threshold', '__return_false', 99 );
	// Content is trusted (it ships with the theme), so keep its markup exactly.
	$had_kses = false !== has_filter( 'content_save_pre', 'wp_filter_post_kses' );
	kses_remove_filters();
	wp_defer_term_counting( true );

	if ( $reset ) {
		foreach ( array_keys( cada_types() ) as $type ) {
			foreach ( get_posts( array( 'post_type' => $type, 'post_status' => 'any', 'numberposts' => -1, 'fields' => 'ids' ) ) as $pid ) { wp_delete_post( $pid, true ); }
		}
	}

	/* settings */
	$opts = $json['options'];
	$bro = cada_import_image( 'cada-brochure.pdf' );
	$opts['brochure_url'] = $bro ? wp_get_attachment_url( $bro ) : '';
	update_option( 'cada_options', $opts );

	/* pages */
	$pages = array(); $front = 0;
	foreach ( $json['pages'] as $p ) {
		$existing = get_page_by_path( $p['slug'] );
		$args = array( 'post_type' => 'page', 'post_status' => 'publish', 'post_title' => $p['name'], 'post_name' => $p['slug'], 'menu_order' => (int) $p['order'] );
		if ( $existing ) { $args['ID'] = $existing->ID; $args['post_content'] = $existing->post_content; }
		$id = wp_insert_post( wp_slash( $args ) );
		update_post_meta( $id, '_cada_seo_title', wp_slash( $p['title'] ) );
		update_post_meta( $id, '_cada_seo_desc', wp_slash( $p['desc'] ) );
		update_post_meta( $id, '_cada_teaser', wp_slash( isset( $p['teaser'] ) ? $p['teaser'] : '' ) );
		$pages[ $p['slug'] ] = $id;
		if ( ! empty( $p['front'] ) ) { $front = $id; }
	}
	if ( $front ) { update_option( 'show_on_front', 'page' ); update_option( 'page_on_front', $front ); }

	/* sections */
	$count = array( 'pages' => count( $pages ), 'sections' => 0, 'items' => 0 );
	$page_names = wp_list_pluck( $json['pages'], 'name', 'slug' );
	foreach ( $json['sections'] as $s ) {
		$label = isset( $s['name'] ) ? $s['name'] : wp_strip_all_tags( html_entity_decode( ! empty( $s['title'] ) ? $s['title'] : ( ! empty( $s['id'] ) ? ucfirst( $s['id'] ) : 'Content block' ), ENT_QUOTES, 'UTF-8' ) );
		$map = array( 'id' => 'anchor', 'cls' => 'class' );
		$meta = array( 'page' => $pages[ $s['page'] ] );
		foreach ( $s as $k => $v ) {
			if ( in_array( $k, array( 'page', 'order', 'body', 'image', 'name' ), true ) ) { continue; }
			$meta[ isset( $map[ $k ] ) ? $map[ $k ] : $k ] = $v;
		}
		$body = isset( $s['body'] ) ? preg_replace_callback( '/\{\{asset:([^}]+)\}\}/', function ( $m ) { $a = cada_import_image( $m[1] ); return $a ? wp_get_attachment_url( $a ) : CADA_URI . '/assets/' . $m[1]; }, $s['body'] ) : '';
		cada_import_post( 'cada_section', $page_names[ $s['page'] ] . ': ' . $label, $meta, $s['order'], $body, isset( $s['image'] ) ? $s['image'] : '' );
		$count['sections']++;
	}

	/* lists: type => array( json key, title key ) */
	$lists = array(
		'cada_card' => array( 'cards', 'title' ), 'cada_stat' => array( 'stats', 'label' ), 'cada_leader' => array( 'leaders', 'name' ), 'cada_milestone' => array( 'milestones', 'title' ),
		'cada_space' => array( 'spaces', 'name' ), 'cada_partner' => array( 'partners', 'name' ), 'cada_story' => array( 'stories', 'title' ), 'cada_faq' => array( 'faqs', 'q' ),
	);
	foreach ( $lists as $type => $def ) {
		$i = 0;
		foreach ( $json[ $def[0] ] as $row ) {
			$i++;
			$meta = array();
			foreach ( $row as $k => $v ) {
				if ( in_array( $k, array( $def[1], 'order', 'image' ), true ) ) { continue; }
				$meta[ 'a' === $k && 'cada_faq' === $type ? 'answer' : $k ] = $v;
			}
			cada_import_post( $type, $row[ $def[1] ], $meta, isset( $row['order'] ) ? $row['order'] : $i * 10, '', isset( $row['image'] ) ? $row['image'] : '' );
			$count['items']++;
		}
	}

	/* menus */
	$names = array( 'primary' => 'Main menu', 'footer-1' => 'Explore', 'footer-2' => 'More' );
	$keys = array( 'primary' => 'primary', 'footer-1' => 'footer-explore', 'footer-2' => 'footer-more' );
	$locations = get_theme_mod( 'nav_menu_locations', array() );
	$add = function ( $menu_id, $item, $parent = 0 ) use ( $pages ) {
		$slug = trim( $item['url'], '/' );
		$args = array( 'menu-item-title' => $item['label'], 'menu-item-status' => 'publish', 'menu-item-parent-id' => $parent, 'menu-item-description' => isset( $item['desc'] ) ? $item['desc'] : '' );
		if ( '' !== $slug && isset( $pages[ $slug ] ) ) {
			$args += array( 'menu-item-type' => 'post_type', 'menu-item-object' => 'page', 'menu-item-object-id' => $pages[ $slug ] );
		} else {
			$args += array( 'menu-item-type' => 'custom', 'menu-item-url' => $item['url'] );
		}
		return wp_update_nav_menu_item( $menu_id, 0, wp_slash( $args ) );
	};
	foreach ( $names as $loc => $name ) {
		$old = wp_get_nav_menu_object( $name );
		if ( $old ) { wp_delete_nav_menu( $old->term_id ); }
		$menu_id = wp_create_nav_menu( $name );
		if ( is_wp_error( $menu_id ) ) { continue; }
		foreach ( $json['menus'][ $keys[ $loc ] ] as $item ) {
			$pid = $add( $menu_id, $item );
			if ( ! empty( $item['children'] ) && ! is_wp_error( $pid ) ) { foreach ( $item['children'] as $c ) { $add( $menu_id, $c, $pid ); } }
		}
		$locations[ $loc ] = $menu_id;
	}
	set_theme_mod( 'nav_menu_locations', $locations );

	/* site basics */
	if ( 'Just another WordPress site' === get_option( 'blogdescription' ) || '' === get_option( 'blogdescription' ) ) { update_option( 'blogdescription', 'Chettinad Aerospace Development Alliance' ); }
	global $wp_rewrite;
	$wp_rewrite->set_permalink_structure( '/%postname%/' );
	$wp_rewrite->flush_rules( true );

	wp_defer_term_counting( false );
	if ( $had_kses ) { kses_init_filters(); }
	remove_filter( 'intermediate_image_sizes_advanced', '__return_empty_array', 99 );
	remove_filter( 'big_image_size_threshold', '__return_false', 99 );
	update_option( 'cada_imported', current_time( 'Y-m-d H:i' ) );
	return $count;
}
