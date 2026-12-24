<?php
/**
 * CADA theme. Everything visitors read is stored in the database and edited in wp-admin.
 * Code lives in /inc: helpers, content types, rendering, navigation, settings, importer.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }

define( 'CADA_VER', '1.0.0' );
define( 'CADA_DIR', get_template_directory() );
define( 'CADA_URI', get_template_directory_uri() );

require CADA_DIR . '/inc/helpers.php';
require CADA_DIR . '/inc/types.php';
require CADA_DIR . '/inc/render.php';
require CADA_DIR . '/inc/nav.php';
require CADA_DIR . '/inc/settings.php';
require CADA_DIR . '/inc/import.php';

add_action( 'after_setup_theme', function () {
	add_theme_support( 'title-tag' );
	add_theme_support( 'post-thumbnails' );
	add_theme_support( 'custom-logo' );
	add_theme_support( 'html5', array( 'script', 'style', 'search-form' ) );
	register_nav_menus( array(
		'primary'  => 'Main menu (top of every page)',
		'footer-1' => 'Footer links, first column',
		'footer-2' => 'Footer links, second column',
	) );
	add_editor_style( array( 'css/site.css', 'css/editor.css' ) );
} );

/* Front-end assets: the same stylesheet and script as the static site. */
add_action( 'wp_enqueue_scripts', function () {
	wp_enqueue_style( 'cada-fonts', 'https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600&display=swap', array(), null );
	wp_enqueue_style( 'cada-site', CADA_URI . '/css/site.css', array(), CADA_VER );
	wp_enqueue_style( 'cada-wp', CADA_URI . '/css/wp.css', array( 'cada-site' ), CADA_VER );
	wp_enqueue_script( 'cada-site', CADA_URI . '/js/site.js', array(), CADA_VER, true );
	wp_add_inline_script( 'cada-site', 'window.CADA_WP=' . wp_json_encode( array(
		'endpoint' => cada_opt( 'form_endpoint' ),
		'thanks'   => cada_page_url( 'thank-you' ),
		'contact'  => cada_page_url( 'contact' ),
	) ) . ';window.CADA_SEARCH=' . wp_json_encode( cada_search_index() ) . ';', 'before' );
	// Sections carry their own markup; core block styles are only needed when a page also has block content.
	$post = get_queried_object();
	if ( ! ( $post instanceof WP_Post ) || '' === trim( $post->post_content ) ) {
		wp_dequeue_style( 'wp-block-library' );
		wp_dequeue_style( 'global-styles' );
		wp_dequeue_style( 'classic-theme-styles' );
	}
}, 20 );
remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
remove_action( 'wp_print_styles', 'print_emoji_styles' );
remove_action( 'wp_head', 'wp_generator' );

/* Browser title and meta description come from the page's "Search engine text" box. */
add_filter( 'pre_get_document_title', function ( $title ) {
	if ( is_singular( 'page' ) ) {
		$t = get_post_meta( get_queried_object_id(), '_cada_seo_title', true );
		if ( $t ) { return $t; }
	}
	return $title;
} );
add_action( 'wp_head', function () {
	$desc = '';
	if ( is_singular( 'page' ) ) { $desc = (string) get_post_meta( get_queried_object_id(), '_cada_seo_desc', true ); }
	if ( '' === $desc ) { $desc = (string) get_bloginfo( 'description' ); }
	if ( '' !== $desc ) { echo '<meta name="description" content="' . esc_attr( $desc ) . "\">\n"; }
	$url   = is_singular() ? get_permalink() : home_url( '/' );
	$title = wp_get_document_title();
	$img   = CADA_URI . '/assets/og-share.jpg';
	echo '<link rel="canonical" href="' . esc_url( $url ) . "\">\n";
	echo '<meta property="og:type" content="website">' . "\n";
	echo '<meta property="og:site_name" content="CADA">' . "\n";
	echo '<meta property="og:title" content="' . esc_attr( $title ) . "\">\n";
	echo '<meta property="og:description" content="' . esc_attr( $desc ) . "\">\n";
	echo '<meta property="og:url" content="' . esc_url( $url ) . "\">\n";
	echo '<meta property="og:image" content="' . esc_url( $img ) . "\">\n";
	echo '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">' . "\n";
	echo '<meta name="twitter:card" content="summary_large_image">' . "\n";
	echo '<meta name="twitter:title" content="' . esc_attr( $title ) . "\">\n";
	echo '<meta name="twitter:description" content="' . esc_attr( $desc ) . "\">\n";
	echo '<meta name="twitter:image" content="' . esc_url( $img ) . "\">\n";
	echo '<meta name="theme-color" content="#1c3657">' . "\n";
	if ( ! has_site_icon() ) {
		echo '<link rel="icon" href="' . esc_url( CADA_URI . '/assets/cada-logo.svg' ) . "\" type=\"image/svg+xml\">\n";
		echo '<link rel="icon" href="' . esc_url( CADA_URI . '/assets/favicon-32.png' ) . "\" sizes=\"32x32\" type=\"image/png\">\n";
		echo '<link rel="icon" href="' . esc_url( CADA_URI . '/assets/favicon-16.png' ) . "\" sizes=\"16x16\" type=\"image/png\">\n";
		echo '<link rel="shortcut icon" href="' . esc_url( CADA_URI . '/assets/favicon.ico' ) . "\">\n";
		echo '<link rel="apple-touch-icon" href="' . esc_url( CADA_URI . '/assets/apple-touch-icon.png' ) . "\">\n";
	}
	echo "<link rel=\"preconnect\" href=\"https://fonts.googleapis.com\">\n<link rel=\"preconnect\" href=\"https://fonts.gstatic.com\" crossorigin>\n";
}, 1 );

/* Old static addresses (about.html and so on) keep working after the switch. */
add_action( 'template_redirect', function () {
	if ( ! is_404() ) { return; }
	$path = trim( (string) wp_parse_url( home_url( add_query_arg( array() ) ), PHP_URL_PATH ), '/' );
	if ( ! preg_match( '~(?:^|/)([a-z0-9-]+)\.html$~', $path, $m ) ) { return; }
	$special = array( 'index' => '/', 'invest' => '/business/#incentives', 'test-certify' => '/business/#testing' );
	if ( isset( $special[ $m[1] ] ) ) {
		wp_safe_redirect( home_url( $special[ $m[1] ] ), 301 ); exit;
	}
	if ( get_page_by_path( $m[1] ) ) {
		wp_safe_redirect( cada_page_url( $m[1] ), 301 ); exit;
	}
} );
