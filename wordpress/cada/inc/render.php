<?php
/**
 * Turns stored content into the site's HTML. The markup matches the static site (src/build.py) so the same
 * stylesheet and script apply. Layouts are cada_layout_<name>(); lists are shortcodes.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }

/** Body of a section: shortcodes expanded, links resolved, no automatic paragraphs. */
function cada_body( $html ) {
	return cada_urls( do_shortcode( (string) $html ) );
}

/** All sections of a page, top to bottom. */
function cada_render_page( $page_id ) {
	$out = '';
	foreach ( cada_items( 'cada_section', array( 'page' => $page_id ) ) as $s ) {
		$fn = 'cada_layout_' . str_replace( '-', '_', (string) cada_m( $s, 'layout' ) );
		if ( ! function_exists( $fn ) ) { $fn = 'cada_layout_section'; }
		$out .= $fn( $s ) . "\n";
	}
	return $out;
}

function cada_attr_id( $s ) {
	$id = cada_m( $s, 'anchor' );
	return $id ? ' id="' . esc_attr( $id ) . '"' : '';
}

/* ---------------------------------------------------------------- layouts */
function cada_layout_bare( $s ) { return cada_body( $s->post_content ); }

function cada_layout_hero( $s ) {
	$crumb = cada_m( $s, 'crumb' );
	$crumbs = $crumb ? '<div class="crumbs"><a href="' . esc_url( home_url( '/' ) ) . '">Home</a><span>/</span>' . $crumb . '</div>' : '';
	$body = cada_body( $s->post_content );
	return '<section class="hero ' . esc_attr( cada_m( $s, 'class' ) ) . '" id="top">
 <img class="bg" src="' . esc_url( cada_img( $s ) ) . '" alt="' . esc_attr( cada_m( $s, 'alt' ) ) . '">
 <div class="wrap">
  ' . $crumbs . '
  <h1>' . cada_m( $s, 'title' ) . '</h1>
  <p>' . cada_m( $s, 'lead' ) . '</p>' . $body . '
 </div>
</section>';
}

function cada_head_link( $s ) {
	$text = cada_m( $s, 'link_text' ); $style = cada_m( $s, 'link_style' );
	if ( ! $text || ! $style ) { return ''; }
	if ( 0 === strpos( $style, 'enquire-' ) ) {
		return '<a class="btn" href="' . esc_url( cada_page_url( 'contact' ) ) . '" data-enquire data-type="' . esc_attr( substr( $style, 8 ) ) . '">' . $text . '</a>';
	}
	return '<a class="' . ( 'btn' === $style ? 'btn' : 'more' ) . '" href="' . esc_url( cada_link( cada_m( $s, 'link_url' ) ) ) . '">' . $text . '</a>';
}

function cada_sec_wrap( $s, $body ) {
	$title = cada_m( $s, 'title' ); $eyebrow = cada_m( $s, 'eyebrow' ); $lead = cada_m( $s, 'lead' );
	$hd = '';
	if ( $title ) {
		$hd = '<div class="sec-head"><div>' . ( $eyebrow ? '<div class="eyebrow reveal">' . $eyebrow . '</div>' : '' ) . '<h2 class="reveal">' . $title . '</h2>' . ( $lead ? '<p class="lead reveal">' . $lead . '</p>' : '' ) . '</div>' . cada_head_link( $s ) . '</div>';
	}
	return '<section class="sec ' . esc_attr( cada_m( $s, 'class' ) ) . '"' . cada_attr_id( $s ) . ">\n <div class=\"wrap\">\n  " . $hd . "\n" . $body . "\n </div>\n</section>";
}

function cada_layout_section( $s ) { return cada_sec_wrap( $s, cada_body( $s->post_content ) ); }

function cada_layout_media( $s ) {
	$big = cada_m( $s, 'badge_big' ); $small = cada_m( $s, 'badge_small' );
	$badge = ( $big || $small ) ? '<div class="badge"><b>' . $big . '</b><span>' . $small . '</span></div>' : '';
	$body = '<div class="media' . ( '1' === cada_m( $s, 'flip' ) ? ' flip' : '' ) . '"><div class="mimg reveal"><img src="' . esc_url( cada_img( $s ) ) . '" alt="' . esc_attr( cada_m( $s, 'alt' ) ) . '" loading="lazy">' . $badge . '</div><div class="reveal">' . cada_body( $s->post_content ) . '</div></div>';
	return cada_sec_wrap( $s, $body );
}

function cada_layout_cta( $s ) {
	$label = cada_m( $s, 'link_text' ); $label = $label ? $label : 'Enquire now';
	$url = cada_m( $s, 'link_url' ); $type = cada_m( $s, 'etype' );
	$btn = $url
		? '<a class="btn light" href="' . esc_url( cada_link( $url ) ) . '">' . $label . '</a>'
		: '<a class="btn light" href="' . esc_url( cada_page_url( 'contact' ) ) . '" data-enquire' . ( $type ? ' data-type="' . esc_attr( $type ) . '"' : '' ) . '>' . $label . '</a>';
	$second = '1' === cada_m( $s, 'brochure' ) ? '<a class="btn line-light" href="' . esc_url( cada_brochure_url() ) . '" download>' . cada_icon( 'dl', 'ico' ) . ' Download brochure</a>' : '';
	return '<section class="cta2"><div class="wrap"><h2 class="reveal">' . cada_m( $s, 'title' ) . '</h2><p class="reveal">' . cada_m( $s, 'lead' ) . '</p><div class="btns">' . $btn . $second . '</div></div></section>';
}

function cada_layout_domains( $s ) {
	$tiles = ''; $i = 0;
	foreach ( cada_items( 'cada_card', array( 'set' => 'domains' ) ) as $c ) {
		$i++;
		$pos = cada_m( $c, 'imgpos' ); $cls = cada_m( $c, 'cls' );
		$tiles .= '
   <div class="d ' . ( $cls ? esc_attr( $cls ) . ' ' : '' ) . 'reveal">
    <img class="scene" src="' . esc_url( cada_img( $c ) ) . '" alt="' . esc_attr( cada_m( $c, 'alt' ) ) . '"' . ( $pos ? ' style="object-position:' . esc_attr( $pos ) . '"' : '' ) . ' loading="lazy">
    <div class="num">' . sprintf( '%02d', $i ) . '</div>
    <h3>' . $c->post_title . '</h3><p>' . cada_m( $c, 'text' ) . '</p><span class="line"></span>
   </div>';
	}
	return '<section class="domains"' . cada_attr_id( $s ) . '>
 <div class="wrap">
  <h2 class="reveal">' . cada_m( $s, 'title' ) . '</h2>
  <div class="dgrid">' . $tiles . '
  </div>
  ' . cada_body( $s->post_content ) . '
 </div>
</section>';
}

function cada_layout_connect( $s ) {
	$chips = ''; $names = array();
	foreach ( cada_items( 'cada_card', array( 'set' => 'connect' ) ) as $c ) {
		$chips .= '<div class="c2-chip"><span class="ci2">' . cada_icon( cada_m( $c, 'icon' ) ) . '</span><b>' . $c->post_title . '</b></div>';
		$names[] = $names ? strtolower( $c->post_title ) : $c->post_title;
	}
	$last = array_pop( $names );
	$aria = ( $names ? implode( ', ', $names ) . ' and ' : '' ) . $last . ' converging at CADA';
	return '<section class="sec connect2"' . cada_attr_id( $s ) . '>
<img class="c2-bg" src="' . esc_url( cada_img( $s ) ) . '" alt="' . esc_attr( cada_m( $s, 'alt' ) ) . '">
<div class="wrap">
<div class="c2-head reveal"><h2>' . cada_m( $s, 'title' ) . '</h2><p>' . cada_m( $s, 'lead' ) . '</p></div>
<div class="c2-viz reveal" role="img" aria-label="' . esc_attr( $aria ) . '">
<svg class="c2-lines" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="M12.5 67 C 12.5 50 50 50 50 41"/><path d="M37.5 67 C 37.5 52 50 48 50 41"/><path d="M62.5 67 C 62.5 52 50 48 50 41"/><path d="M87.5 67 C 87.5 50 50 50 50 41"/></svg>
<div class="c2-hub"><img src="' . esc_url( cada_logo_url() ) . '" alt="CADA"></div>
<div class="c2-row">' . $chips . '</div>
</div>
<div class="c2-cap reveal">
<p class="c2-bridge">One airfield to test, train, trial and certify.</p>
<div class="c2-caprow">
<div class="c2-capcard"><span class="ci2">' . cada_icon( 'bolt' ) . '</span><b>Test</b><span class="capd">Ground and flight testing on a dedicated airstrip.</span></div>
<div class="c2-capcard"><span class="ci2">' . cada_icon( 'people' ) . '</span><b>Train</b><span class="capd">Train pilots and operators.</span></div>
<div class="c2-capcard"><span class="ci2">' . cada_icon( 'plane' ) . '</span><b>Trial</b><span class="capd">Run live flight trials before you scale up.</span></div>
<div class="c2-capcard"><span class="ci2">' . cada_icon( 'check' ) . '</span><b>Certify</b><span class="capd">A clear path to certification, with partners on hand.</span></div>
</div>
</div>
<div class="c2-foot reveal">' . cada_body( $s->post_content ) . '</div>
</div></section>';
}

function cada_layout_ecosystem( $s ) {
	$imgs = ''; $rows = ''; $i = 0; $first = '';
	foreach ( cada_items( 'cada_card', array( 'set' => 'ecosystem' ) ) as $c ) {
		$imgs .= "\n    " . '<img src="' . esc_url( cada_img( $c ) ) . '" alt=""' . ( 0 === $i ? ' class="on"' : ' loading="lazy"' ) . '>';
		$rows .= "\n    " . '<li><button class="row' . ( 0 === $i ? ' on' : '' ) . '" data-i="' . $i . '" type="button"><span class="rn">' . sprintf( '%02d', $i + 1 ) . '</span><span class="rb"><span class="rt">' . $c->post_title . '</span><span class="rd">' . cada_m( $c, 'text' ) . '</span></span><span class="bar"></span></button></li>';
		if ( 0 === $i ) { $first = $c->post_title; }
		$i++;
	}
	return '<section class="bridge"' . cada_attr_id( $s ) . '>
 <div class="wrap">
  <div class="bridge-head">
   <h2 class="reveal">' . cada_m( $s, 'title' ) . '</h2>
   <p class="reveal">' . cada_m( $s, 'lead' ) . '</p>
  </div>
  <div class="bridge-grid">
   <div class="frame reveal" aria-hidden="true">' . $imgs . '
    <div class="tag"><span id="tagnum">01</span><span id="tagtxt">' . $first . '</span></div>
   </div>
   <ol class="rows">' . $rows . '
   </ol>
  </div>
 </div>
</section>';
}

function cada_layout_help( $s ) {
	$routes = '';
	foreach ( cada_items( 'cada_card', array( 'set' => 'help-routes' ) ) as $c ) {
		$routes .= "\n    " . '<button class="route" type="button" data-type="' . esc_attr( cada_m( $c, 'etype' ) ) . '">' . $c->post_title . '</button>';
	}
	return '<section class="contact"' . cada_attr_id( $s ) . '>
 <div class="wrap cgrid">
  <div>
   <h2 class="reveal">' . cada_m( $s, 'title' ) . '</h2>
   <p class="reveal" style="max-width:440px">' . cada_m( $s, 'lead' ) . '</p>
   <div class="routes reveal">' . $routes . '
   </div>
  </div>
  <div class="inline-form reveal">' . cada_body( $s->post_content ) . '</div>
 </div>
</section>';
}

/* ---------------------------------------------------------------- shortcodes */
add_shortcode( 'cada_icon', function ( $a ) {
	$a = shortcode_atts( array( 'name' => '', 'class' => '' ), $a );
	return cada_icon( $a['name'], $a['class'] );
} );
add_shortcode( 'cada_email', function ( $a ) {
	$a = shortcode_atts( array( 'link' => '0' ), $a );
	$e = esc_html( cada_opt( 'email' ) );
	return '1' === $a['link'] ? '<a href="mailto:' . $e . '">' . $e . '</a>' : $e;
} );
add_shortcode( 'cada_map', 'cada_map' );
function cada_map() {
	$src = 'https://www.google.com/maps?q=' . rawurlencode( cada_opt( 'map_lat' ) ) . ',' . rawurlencode( cada_opt( 'map_lng' ) ) . '&z=' . rawurlencode( cada_opt( 'map_zoom', '15' ) ) . '&t=' . rawurlencode( cada_opt( 'map_type', 'h' ) ) . '&output=embed';
	return '<iframe class="gmap" title="' . esc_attr( cada_opt( 'map_title' ) ) . '" src="' . esc_attr( $src ) . '" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>';
}

function cada_card_foot( $c ) {
	$tag = cada_m( $c, 'tag' ); $foot = cada_m( $c, 'foot' ); $go = cada_m( $c, 'go' );
	if ( ! $tag && ! $foot && ! $go ) { return ''; }
	return '<div class="foot">' . ( $tag ? '<span class="tg ' . esc_attr( cada_m( $c, 'tagc' ) ) . '">' . $tag . '</span>' : '' ) . ( $foot ? '<span>' . $foot . '</span>' : '' ) . ( $go ? '<span class="go">' . $go . '</span>' : '' ) . '</div>';
}

add_shortcode( 'cada_cards', function ( $a ) {
	$a = shortcode_atts( array( 'set' => '', 'cols' => '', 'hover' => '1', 'style' => '' ), $a );
	$items = cada_items( 'cada_card', array( 'set' => $a['set'] ) );
	$contact = esc_url( cada_page_url( 'contact' ) );
	$out = '';
	switch ( $a['style'] ) {
		case 'summary':
			foreach ( $items as $c ) { $out .= '<div class="card reveal" style="padding:22px 24px"><b style="font:700 28px Archivo,sans-serif;color:var(--navy)">' . $c->post_title . '</b><p style="margin-top:4px">' . cada_m( $c, 'text' ) . '</p></div>'; }
			return '<div class="cards" style="margin-bottom:0">' . $out . '</div>';
		case 'process':
			foreach ( $items as $c ) { $out .= '<li class="reveal"><h3>' . $c->post_title . '</h3><p>' . cada_m( $c, 'text' ) . '</p><small>' . cada_m( $c, 'tag' ) . '</small></li>'; }
			return '<ol class="process">' . $out . '</ol>';
		case 'event':
			foreach ( $items as $c ) {
				$type = cada_m( $c, 'etype' );
				$out .= '<div class="card reveal"><span class="tg">' . cada_m( $c, 'tag' ) . '</span><h3 style="margin-top:16px">' . $c->post_title . '</h3><p>' . cada_m( $c, 'text' ) . '</p><div class="foot"><span>' . cada_m( $c, 'foot' ) . '</span><a class="go" href="' . $contact . '" data-enquire data-type="' . esc_attr( $type ? $type : 'general' ) . '">' . cada_m( $c, 'go' ) . '</a></div></div>';
			}
			return '<div class="cards ' . esc_attr( $a['cols'] ) . '">' . $out . '</div>';
	}
	foreach ( $items as $c ) {
		$href = cada_m( $c, 'href' ); $tag = $href ? 'a' : 'div'; $icon = cada_m( $c, 'icon' );
		$cls = trim( ( '1' === cada_m( $c, 'feature' ) ? 'feature ' : '' ) . cada_m( $c, 'cls' ) );
		
		$out .= '<' . $tag . ' class="card reveal ' . esc_attr( $cls ) . ( '0' !== $a['hover'] && ! $href ? ' hov' : '' ) . '"' . ( $href ? ' href="' . esc_url( cada_link( $href ) ) . '"' : '' ) . '>'
			. ( $icon ? '<span class="ci">' . cada_icon( $icon ) . '</span>' : '' ) . '<h3>' . $c->post_title . '</h3><p>' . cada_m( $c, 'text' ) . '</p>' . cada_card_foot( $c ) . '</' . $tag . '>';
	}
	return '<div class="cards ' . esc_attr( $a['cols'] ) . '">' . $out . '</div>';
} );

add_shortcode( 'cada_quick', function () {
	$out = ''; $i = 0;
	foreach ( cada_items( 'cada_card', array( 'set' => 'quick' ) ) as $c ) {
		$i++;
		$out .= "\n " . '<a class="q q' . $i . '" href="' . esc_url( cada_link( cada_m( $c, 'href' ) ) ) . '"><span class="qi">' . cada_icon( cada_m( $c, 'icon' ) ) . '</span><span class="qt"><b>' . $c->post_title . '</b><span>' . cada_m( $c, 'text' ) . '</span></span><span class="qa">' . cada_icon( 'arrow' ) . '</span></a>';
	}
	return '<section class="quick" aria-label="Quick links"><div class="wrap"><div class="grid">' . $out . "\n</div></div></section>";
} );

add_shortcode( 'cada_pillars', function () {
	$out = ''; $i = 0;
	foreach ( cada_items( 'cada_card', array( 'set' => 'pillars' ) ) as $c ) {
		$i++;
		$out .= "\n " . '<div class="p4 c' . $i . ' reveal"><small>Pillar ' . sprintf( '%02d', $i ) . '</small><h3>' . $c->post_title . '</h3><p>' . cada_m( $c, 'text' ) . '</p><a href="' . esc_url( cada_link( cada_m( $c, 'href' ) ) ) . '">' . cada_m( $c, 'go' ) . '</a></div>';
	}
	return '<div class="pillars4">' . $out . "\n</div>";
} );

add_shortcode( 'cada_stats', function ( $a ) {
	$a = shortcode_atts( array( 'group' => 'home', 'class' => '' ), $a );
	$out = '';
	foreach ( cada_items( 'cada_stat', array( 'group' => $a['group'] ) ) as $st ) {
		$n = cada_m( $st, 'num' ); $pre = cada_m( $st, 'pre' ); $suf = cada_m( $st, 'suf' );
		$out .= '<div class="stat5"><b data-count="' . esc_attr( $n ) . '" data-pre="' . esc_attr( $pre ) . '" data-suf="' . esc_attr( $suf ) . '">' . $pre . cada_num( $n ) . $suf . '</b><i>' . $st->post_title . '</i><span>' . cada_m( $st, 'desc' ) . '</span></div>';
	}
	return '<div class="stats5 ' . ( $a['class'] ? esc_attr( $a['class'] ) . ' ' : '' ) . 'reveal">' . $out . '</div>';
} );

add_shortcode( 'cada_leaders', function () {
	$ph = '<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="22" r="12" fill="#8b857a"/><path d="M8 62c0-14 11-24 24-24s24 10 24 24" fill="#8b857a"/></svg>';
	$out = '';
	foreach ( cada_items( 'cada_leader' ) as $l ) {
		$img = cada_img( $l ); $role = cada_m( $l, 'role' );
		$out .= '<div class="leader reveal"><div class="ph' . ( $img ? ' has' : '' ) . '">' . ( $img ? '<img src="' . esc_url( $img ) . '" alt="' . esc_attr( $l->post_title . ', ' . $role ) . '" loading="lazy">' : $ph ) . '</div><h3>' . $l->post_title . '</h3><span class="role">' . $role . '</span></div>';
	}
	return '<div class="leaders">' . $out . '</div>';
} );

add_shortcode( 'cada_roadmap', function () {
	$out = '';
	foreach ( cada_items( 'cada_milestone' ) as $m ) {
		$st = cada_m( $m, 'state' );
		$tag = 'done' === $st ? '<span class="tg green">Done</span>' : ( 'now' === $st ? '<span class="tg amber">In progress</span>' : '' );
		$out .= '<div class="rm ' . esc_attr( $st ) . ' reveal"><b>' . cada_m( $m, 'year' ) . '</b><h3>' . $m->post_title . '</h3><p>' . cada_m( $m, 'text' ) . '</p>' . $tag . '</div>';
	}
	return '<div class="road">' . $out . '</div>';
} );

/** Row of filter buttons, as used for spaces, partners and news. */
function cada_chips( $target, $cats, $label ) {
	$out = '';
	foreach ( array( 'all' => $cats['all'] ) + $cats as $k => $t ) {
		$out .= '<button type="button" data-f="' . esc_attr( $k ) . '" class="' . ( 'all' === $k ? 'on' : '' ) . '" aria-pressed="' . ( 'all' === $k ? 'true' : 'false' ) . '">' . esc_html( $t ) . '</button>';
	}
	return '<div class="chips-f" data-filter-group="' . esc_attr( $target ) . '" role="group" aria-label="' . esc_attr( $label ) . '">' . $out . '</div>';
}

add_shortcode( 'cada_spaces', function () {
	$out = ''; $contact = esc_url( cada_page_url( 'contact' ) );
	foreach ( cada_items( 'cada_space' ) as $sp ) {
		$type = cada_m( $sp, 'type' ); $status = cada_m( $sp, 'status' );
		$out .= '<article class="lst reveal" data-cat="' . esc_attr( cada_m( $sp, 'cat' ) ) . '"><div class="li"><img src="' . esc_url( cada_img( $sp ) ) . '" alt="' . esc_attr( $type . ', ' . $sp->post_title ) . '" loading="lazy">' . ( $status ? '<span class="tg dev">' . $status . '</span>' : '' ) . '</div><div class="lb"><small>' . $type . '</small><h3>' . $sp->post_title . '</h3><p class="loc">' . cada_icon( 'pin', 'ico' ) . ' ' . cada_m( $sp, 'zone' ) . '</p><dl><div><dt>Size</dt><dd>' . cada_m( $sp, 'size' ) . '</dd></div><div><dt>Indicative rate</dt><dd>' . cada_m( $sp, 'price' ) . '</dd></div></dl><a class="btn" href="' . $contact . '" data-enquire data-type="invest" data-space="' . esc_attr( $sp->post_title ) . '">Enquire about this space</a></div></article>';
	}
	$cats = array( 'all' => 'All spaces' ) + cada_pairs( cada_opt( 'space_cats' ) );
	return '<div class="listbar">' . cada_chips( '#list-grid', $cats, 'Filter spaces' ) . '<span data-filter-count aria-live="polite"></span></div><div class="listings" id="list-grid">' . $out . '</div>';
} );

add_shortcode( 'cada_plan_svg', function () { return file_get_contents( CADA_DIR . '/template-parts/plan.svg' ); } );
add_shortcode( 'cada_plan', function () {
	$zones = '';
	foreach ( cada_items( 'cada_card', array( 'set' => 'zones' ) ) as $z ) {
		$letter = cada_m( $z, 'tag' );
		$zones .= '<li data-z="' . esc_attr( $letter ) . '" tabindex="0"><i style="background:' . esc_attr( cada_m( $z, 'tagc' ) ) . '"></i><div><b>Zone ' . $letter . ' · ' . $z->post_title . '</b><span>' . cada_m( $z, 'text' ) . '</span></div></li>';
	}
	return '<div class="plan"><div class="map reveal" id="planmap">' . file_get_contents( CADA_DIR . '/template-parts/plan.svg' ) . '</div><ul class="zones">' . $zones . '</ul></div>';
} );

add_shortcode( 'cada_partners', function ( $a ) {
	$a = shortcode_atts( array( 'limit' => '12', 'filters' => '1' ), $a );
	$out = '';
	foreach ( cada_items( 'cada_partner', array(), (int) $a['limit'] ) as $p ) {
		$out .= '<div class="mem real reveal" data-cat="' . esc_attr( cada_m( $p, 'cat' ) ) . '"><span class="lg"><img src="' . esc_url( cada_img( $p ) ) . '" alt="' . esc_attr( $p->post_title ) . ' logo"></span><small>' . cada_m( $p, 'label' ) . '</small></div>';
	}
	$chips = '0' !== $a['filters'] ? cada_chips( '#members-grid', array( 'all' => 'All' ) + cada_pairs( cada_opt( 'partner_cats' ) ), 'Filter members' ) : '';
	return $chips . '<div class="members" id="members-grid">' . $out . '</div>';
} );

function cada_story_card( $st ) {
	$ext = '1' === cada_m( $st, 'external' );
	return '<a class="story reveal" data-cat="' . esc_attr( cada_m( $st, 'kind' ) ) . '" href="' . esc_url( cada_link( cada_m( $st, 'url' ) ) ) . '"' . ( $ext ? ' target="_blank" rel="noopener"' : '' ) . '><div class="si"><img src="' . esc_url( cada_img( $st ) ) . '" alt="" loading="lazy"></div><div class="sb"><small>' . cada_m( $st, 'source' ) . '</small><h3>' . $st->post_title . '</h3><span class="go">' . cada_m( $st, 'cta' ) . ' →</span></div></a>';
}
add_shortcode( 'cada_stories', function ( $a ) {
	$a = shortcode_atts( array( 'kind' => '', 'limit' => '3' ), $a );
	$out = '';
	foreach ( cada_items( 'cada_story', $a['kind'] ? array( 'kind' => $a['kind'] ) : array(), (int) $a['limit'] ) as $st ) { $out .= cada_story_card( $st ); }
	return '<div class="stories">' . $out . '</div>';
} );
add_shortcode( 'cada_news', function () {
	$featured = ''; $grid = '';
	foreach ( cada_items( 'cada_story' ) as $st ) {
		if ( '1' === cada_m( $st, 'featured' ) && ! $featured ) {
			$featured = '<a class="story reveal" href="' . esc_url( cada_link( cada_m( $st, 'url' ) ) ) . '" style="display:grid;grid-template-columns:1.3fr 1fr" data-cat="' . esc_attr( cada_m( $st, 'kind' ) ) . '"><div class="si" style="aspect-ratio:auto;min-height:320px"><img src="' . esc_url( cada_img( $st ) ) . '" alt="" loading="lazy"></div><div class="sb" style="padding:40px"><small>' . cada_m( $st, 'source' ) . '</small><h3 style="font-size:clamp(24px,2.6vw,34px)">' . $st->post_title . '</h3><p style="color:var(--grey)">' . cada_m( $st, 'summary' ) . '</p><span class="go" style="margin-top:24px">' . cada_m( $st, 'cta' ) . ' →</span></div></a><div style="height:40px"></div>';
		} else {
			$grid .= cada_story_card( $st );
		}
	}
	$cats = array( 'all' => 'All', 'news' => 'In the news', 'announce' => 'Announcements', 'stories' => 'Stories', 'resources' => 'Resources' );
	return $featured . cada_chips( '#news-grid', $cats, 'Filter' ) . '<div class="stories" id="news-grid">' . $grid . '</div>';
} );

add_shortcode( 'cada_faq', function ( $a ) {
	$a = shortcode_atts( array( 'group' => '' ), $a );
	$out = '';
	foreach ( cada_items( 'cada_faq', array( 'group' => $a['group'] ) ) as $q ) {
		$out .= '<details><summary>' . $q->post_title . '</summary><div class="ans">' . cada_m( $q, 'answer' ) . '</div></details>';
	}
	return '<div class="faq">' . $out . '</div>';
} );

/* Enquiry form: the markup is template-parts/enquiry-form.html (identical to the static site). */
function cada_enquiry_form( $id ) {
	$html = file_get_contents( CADA_DIR . '/template-parts/enquiry-form.html' );
	$sectors = '';
	foreach ( cada_items( 'cada_card', array( 'set' => 'sectors' ) ) as $c ) {
		$sectors .= '<option value="' . esc_attr( $c->post_title ) . '">' . esc_html( $c->post_title ) . '</option>';
	}
	return str_replace( array( 'CADAFID', '{{sectors}}' ), array( esc_attr( $id ), $sectors ), $html );
}
add_shortcode( 'cada_enquiry_form', function ( $a ) {
	$a = shortcode_atts( array( 'id' => 'contact-form' ), $a );
	return cada_enquiry_form( sanitize_html_class( $a['id'] ) );
} );
add_shortcode( 'cada_thanks', function () { return cada_body( file_get_contents( CADA_DIR . '/template-parts/thanks.html' ) ); } );
