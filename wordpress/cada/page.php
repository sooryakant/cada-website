<?php
/** Every page: its sections (CADA Site > Page sections), then anything typed into the page editor itself. */
if ( ! defined( 'ABSPATH' ) ) { exit; }
get_header();
while ( have_posts() ) {
	the_post();
	echo cada_render_page( get_the_ID() ); // phpcs:ignore -- markup is built and escaped in inc/render.php
	if ( '' !== trim( get_post()->post_content ) ) {
		echo '<section class="sec cada-extra"><div class="wrap narrow">';
		the_content();
		echo '</div></section>';
	}
}
get_footer();
