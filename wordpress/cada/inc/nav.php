<?php
/** Header, menus, footer, enquiry drawer and search box. Menus are edited under Appearance > Menus. */
if ( ! defined( 'ABSPATH' ) ) { exit; }

function cada_logo_url() {
	$id = get_theme_mod( 'custom_logo' );
	$u = $id ? wp_get_attachment_image_url( $id, 'full' ) : '';
	return $u ? $u : CADA_URI . '/assets/cada-logo.svg';
}

/** Menu of a location as a tree: array( array( 'label','url','desc','page','children' ) ). */
function cada_menu( $location ) {
	$locs = get_nav_menu_locations();
	$items = isset( $locs[ $location ] ) ? wp_get_nav_menu_items( $locs[ $location ] ) : array();
	$tree = array(); $by = array();
	foreach ( (array) $items as $it ) {
		$node = array( 'label' => $it->title, 'url' => cada_link( $it->url ), 'desc' => trim( (string) $it->description ), 'children' => array() );
		$by[ $it->ID ] = $node;
		if ( $it->menu_item_parent && isset( $by[ $it->menu_item_parent ] ) ) { $by[ $it->menu_item_parent ]['children'][] = $it->ID; }
		else { $tree[] = $it->ID; }
	}
	$build = function ( $ids ) use ( &$by, &$build ) {
		$out = array();
		foreach ( $ids as $id ) { $n = $by[ $id ]; $n['children'] = $build( $n['children'] ); $out[] = $n; }
		return $out;
	};
	return $build( $tree );
}
function cada_menu_name( $location, $default ) {
	$locs = get_nav_menu_locations();
	$m = isset( $locs[ $location ] ) ? wp_get_nav_menu_object( $locs[ $location ] ) : null;
	return $m ? $m->name : $default;
}

/** Does a link point at the page being viewed? $exact: the link has no #anchor. */
function cada_is_current( $url, $exact = true ) {
	if ( ! is_singular( 'page' ) ) { return false; }
	$here = untrailingslashit( strtok( get_permalink( get_queried_object_id() ), '#' ) );
	$parts = explode( '#', $url, 2 );
	if ( $exact && isset( $parts[1] ) ) { return false; }
	return untrailingslashit( $parts[0] ) === $here;
}

function cada_header() {
	$home = is_front_page();
	$desk = array(); $mob = array();
	foreach ( cada_menu( 'primary' ) as $item ) {
		if ( $item['children'] ) {
			$cur = false; $links = array(); $ml = array();
			foreach ( $item['children'] as $c ) {
				if ( cada_is_current( $c['url'], false ) ) { $cur = true; }
				$on = cada_is_current( $c['url'] ) ? ' class="cur"' : '';
				$links[] = '     <a href="' . esc_url( $c['url'] ) . '"' . $on . '>' . esc_html( $c['label'] ) . ( $c['desc'] ? '<small>' . esc_html( $c['desc'] ) . '</small>' : '' ) . '</a>';
				$ml[] = '  <a href="' . esc_url( $c['url'] ) . '"' . $on . '>' . esc_html( $c['label'] ) . '</a>';
			}
			$desk[] = '   <div class="dd' . ( $cur ? ' cur' : '' ) . '"><button type="button" aria-expanded="false" aria-haspopup="true">' . esc_html( $item['label'] ) . "</button>\n    <div class=\"panel\">\n" . implode( "\n", $links ) . "\n    </div>\n   </div>";
			$mob[] = ' <details class="' . ( $cur ? 'cur' : '' ) . '"' . ( $cur ? ' open' : '' ) . '><summary>' . esc_html( $item['label'] ) . "</summary>\n" . implode( "\n", $ml ) . "\n </details>";
		} else {
			$on = cada_is_current( $item['url'] );
			$desk[] = '   <a href="' . esc_url( $item['url'] ) . '"' . ( $on ? ' class="cur"' : '' ) . '>' . esc_html( $item['label'] ) . '</a>';
			$mob[] = ' <a class="item' . ( $on ? ' on' : '' ) . '" href="' . esc_url( $item['url'] ) . '">' . esc_html( $item['label'] ) . '</a>';
		}
	}
	$track = esc_url( cada_page_url( 'track' ) ); $contact = esc_url( cada_page_url( 'contact' ) ); $root = esc_url( home_url( '/' ) );
	$announce = '';
	if ( cada_opt( 'announce_text' ) ) {
		$more = cada_opt( 'announce_link_text' ) ? ' <a href="' . esc_url( cada_link( cada_opt( 'announce_link_url' ) ) ) . '">' . esc_html( cada_opt( 'announce_link_text' ) ) . '</a>' : '';
		$announce = '<div class="announce"><div class="wrap"><p>' . esc_html( cada_opt( 'announce_text' ) ) . $more . '</p></div></div>';
	}
	echo '<a class="skip" href="#main">Skip to content</a>
' . $announce . '
<header class="top">
 <div class="wrap">
  <a class="brand" href="' . ( $home ? '#top' : $root ) . '"><img src="' . esc_url( cada_logo_url() ) . '" alt="CADA home"></a>
  <nav id="mainnav" aria-label="Main">
' . implode( "\n", $desk ) . '
  </nav>
  <div class="tools">
   <button class="tool" type="button" data-open-search aria-label="Search the site">' . cada_icon( 'search' ) . '</button>
   <a class="tool s-hide" href="' . $track . '" aria-label="Track your enquiries">' . cada_icon( 'list' ) . '<span class="trk-count" hidden>0</span></a>
   <a class="btn" href="' . $contact . '" data-enquire>Enquire now</a>
   <button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button>
  </div>
 </div>
</header>
<nav class="mnav" id="mnav" aria-label="Menu">
 <a class="item' . ( $home ? ' on' : '' ) . '" href="' . $root . '">Home</a>
' . implode( "\n", $mob ) . '
 <a class="item" href="' . $track . '">Track an enquiry</a>
 <a class="btn" href="' . $contact . '" data-enquire>Enquire now</a>
</nav>
';
}

/** "Next" band at the foot of a page: the following page in "Order" sequence, looping back to the first. */
function cada_next_band() {
	if ( ! is_singular( 'page' ) ) { return ''; }
	$me = get_queried_object();
	if ( ! $me || (int) $me->menu_order < 1 ) { return ''; }
	$ring = array();
	foreach ( get_pages( array( 'sort_column' => 'menu_order,post_title' ) ) as $p ) { if ( $p->menu_order > 0 ) { $ring[] = $p; } }
	$n = count( $ring );
	foreach ( $ring as $i => $p ) {
		if ( $p->ID === $me->ID && $n > 1 ) {
			$nx = $ring[ ( $i + 1 ) % $n ];
			return '<section class="nextp"><div class="wrap"><a href="' . esc_url( get_permalink( $nx ) ) . '"><div><small>Next</small><b>' . esc_html( $nx->post_title ) . '</b><span>' . esc_html( get_post_meta( $nx->ID, '_cada_teaser', true ) ) . '</span></div><span class="arr">' . cada_icon( 'arrow' ) . '</span></a></div></section>';
		}
	}
	return '';
}

function cada_footer() {
	$cols = '';
	foreach ( array( 'footer-1' => 'Explore', 'footer-2' => 'More' ) as $loc => $default ) {
		$links = '';
		foreach ( cada_menu( $loc ) as $it ) { $links .= '<a href="' . esc_url( $it['url'] ) . '">' . esc_html( $it['label'] ) . '</a>'; }
		$cols .= "\n   <div><h4>" . esc_html( cada_menu_name( $loc, $default ) ) . '</h4>' . $links . '</div>';
	}
	$email = esc_html( cada_opt( 'email' ) );
	echo cada_next_band() . '
<footer>
 <div class="wrap">
  <div class="fgrid">
   <div>
    <img src="' . esc_url( cada_logo_url() ) . '" alt="CADA logo">
    <p style="font:600 19px/1.3 Archivo,sans-serif">' . wp_kses_post( cada_opt( 'footer_name' ) ) . '</p>
    <p class="fdesc">' . wp_kses_post( cada_opt( 'footer_desc' ) ) . '</p>
    <div class="bars4"><i style="background:#2D517F"></i><i style="background:#AA382E"></i><i style="background:#DEA239"></i><i style="background:#147A72"></i></div>
   </div>' . $cols . '
   <div class="fcontact"><h4>Get in touch</h4><p><a href="mailto:' . $email . '">' . $email . '</a></p><p>' . wp_kses_post( cada_opt( 'address' ) ) . '</p>
    <a class="btn light" href="' . esc_url( cada_brochure_url() ) . '" download>' . cada_icon( 'dl', 'ico' ) . ' Download brochure</a></div>
  </div>
  <div class="fine">
   <span>' . wp_kses_post( cada_opt( 'footer_copy' ) ) . '</span>
   <span>' . wp_kses_post( cada_opt( 'footer_note' ) ) . '</span>
  </div>
 </div>
</footer>
<div class="drawer" id="drawer" hidden role="dialog" aria-modal="true" aria-labelledby="drawer-title">
 <div class="scrim" data-close-drawer></div>
 <div class="sheet">
  <div class="dh"><div class="eyebrow">' . esc_html( cada_opt( 'drawer_eyebrow' ) ) . '</div><h2 id="drawer-title">' . esc_html( cada_opt( 'drawer_title' ) ) . '</h2><p>' . esc_html( cada_opt( 'drawer_intro' ) ) . '</p>
   <button class="x" type="button" data-close-drawer aria-label="Close">' . cada_icon( 'x' ) . '</button></div>
  <div class="db">
' . cada_enquiry_form( 'drawer-form' ) . '
  </div>
 </div>
</div>
<div class="search" id="search" hidden role="dialog" aria-modal="true" aria-label="Search">
 <div class="sbox"><div class="sin">' . cada_icon( 'search' ) . '<input type="search" placeholder="Search spaces, sectors, contacts…" aria-label="Search"><button class="sclose" type="button" data-close-search>Esc</button></div><div id="search-results"></div></div>
 <div style="position:fixed;inset:0;z-index:-1" data-close-search></div>
</div>
';
}
