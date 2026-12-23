<?php
/** Fallback for anything that is not a page (blog posts are not part of the CADA site design). */
if ( ! defined( 'ABSPATH' ) ) { exit; }
get_header();
echo '<section class="sec" style="padding-top:70px"><div class="wrap narrow">';
if ( have_posts() ) {
	while ( have_posts() ) {
		the_post();
		echo '<h1 style="font-size:clamp(34px,4.4vw,54px);color:var(--navy);margin-bottom:18px">' . esc_html( get_the_title() ) . '</h1>';
		the_content();
	}
} else {
	echo '<h1 style="font-size:clamp(34px,4.4vw,54px);color:var(--navy)">Nothing here yet.</h1>';
}
echo '</div></section>';
get_footer();
