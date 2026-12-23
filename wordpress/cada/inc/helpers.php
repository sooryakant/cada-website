<?php
if ( ! defined( 'ABSPATH' ) ) { exit; }

/** One site setting (CADA Site > Site settings). */
function cada_opt( $key, $default = '' ) {
	$o = get_option( 'cada_options', array() );
	return isset( $o[ $key ] ) ? $o[ $key ] : $default;
}

/** Address of a page by its slug, e.g. cada_page_url( 'contact' ). */
function cada_page_url( $slug ) {
	static $cache = array();
	if ( ! isset( $cache[ $slug ] ) ) {
		$p = get_page_by_path( $slug );
		$cache[ $slug ] = $p ? get_permalink( $p ) : home_url( '/' . $slug . '/' );
	}
	return $cache[ $slug ];
}

function cada_brochure_url() {
	$u = cada_opt( 'brochure_url' );
	return $u ? $u : CADA_URI . '/assets/cada-brochure.pdf';
}

/** Turn a stored link into a full address. "/about/#team" follows the site address; "#brochure" is the brochure file. */
function cada_link( $url ) {
	$url = trim( (string) $url );
	if ( '#brochure' === $url ) { return cada_brochure_url(); }
	if ( '' !== $url && '/' === $url[0] && ( strlen( $url ) < 2 || '/' !== $url[1] ) ) { return home_url( $url ); }
	return $url;
}

/** Same as cada_link(), applied to every link inside a block of HTML. */
function cada_urls( $html ) {
	$html = str_replace( 'href="#brochure"', 'href="' . esc_url( cada_brochure_url() ) . '"', $html );
	return preg_replace_callback( '~\b(href|action)="(/(?!/)[^"]*)"~', function ( $m ) {
		return $m[1] . '="' . esc_url( home_url( $m[2] ) ) . '"';
	}, $html );
}

/** Line icon by name (see inc/icons.php). */
function cada_icon( $name, $class = '' ) {
	static $icons = null;
	if ( null === $icons ) { $icons = require CADA_DIR . '/inc/icons.php'; }
	$p = isset( $icons[ $name ] ) ? $icons[ $name ] : '';
	return '<svg viewBox="0 0 24 24" class="' . esc_attr( $class ) . '" aria-hidden="true">' . $p . '</svg>';
}
function cada_icon_names() {
	$icons = require CADA_DIR . '/inc/icons.php';
	return array_keys( $icons );
}

/** Meta value of a content item. */
function cada_m( $post, $key ) {
	return get_post_meta( is_object( $post ) ? $post->ID : $post, '_cada_' . $key, true );
}

/** Image address of a content item ("Image" box in the editor). */
function cada_img( $post ) {
	$id = get_post_thumbnail_id( is_object( $post ) ? $post->ID : $post );
	return $id ? wp_get_attachment_image_url( $id, 'full' ) : '';
}

/** Published items of one content type, in their "Order" sequence. */
function cada_items( $type, $meta = array(), $limit = -1 ) {
	$mq = array();
	foreach ( $meta as $k => $v ) { $mq[] = array( 'key' => '_cada_' . $k, 'value' => $v ); }
	return get_posts( array(
		'post_type' => $type, 'post_status' => 'publish', 'numberposts' => $limit,
		'orderby' => array( 'menu_order' => 'ASC', 'ID' => 'ASC' ), 'meta_query' => $mq, 'suppress_filters' => true,
	) );
}

/** "key | Label" lines from a settings box, as an array. */
function cada_pairs( $text ) {
	$out = array();
	foreach ( preg_split( '/\r?\n/', (string) $text ) as $line ) {
		$parts = array_map( 'trim', explode( '|', $line ) );
		if ( '' !== $parts[0] ) { $out[ $parts[0] ] = isset( $parts[1] ) && '' !== $parts[1] ? $parts[1] : $parts[0]; }
	}
	return $out;
}

/** Search box entries: "Title | Description | Link | keywords | top" lines from Site settings. */
function cada_search_index() {
	$out = array();
	foreach ( preg_split( '/\r?\n/', (string) cada_opt( 'search_index' ) ) as $line ) {
		$p = array_map( 'trim', explode( '|', $line ) );
		if ( count( $p ) < 3 || '' === $p[0] ) { continue; }
		$e = array( 't' => $p[0], 'd' => $p[1], 'u' => cada_link( $p[2] ), 'k' => isset( $p[3] ) ? $p[3] : '' );
		if ( ! empty( $p[4] ) ) { $e['top'] = 1; }
		$out[] = $e;
	}
	return $out;
}

/** Number with thousands separators, as on the static site (40000 becomes 40,000). */
function cada_num( $n ) {
	return is_numeric( $n ) ? number_format( (float) $n, ( floor( (float) $n ) == (float) $n ) ? 0 : 1 ) : $n;
}
