<?php
if ( ! defined( 'ABSPATH' ) ) { exit; }
get_header();
?>
<section class="sec" style="padding-top:70px"><div class="wrap narrow">
 <h1 style="font-size:clamp(34px,4.4vw,54px);color:var(--navy)">Page not found.</h1>
 <p class="lead" style="margin:12px 0 30px">The page you were looking for has moved or does not exist.</p>
 <div class="btns"><a class="btn" href="<?php echo esc_url( home_url( '/' ) ); ?>">Home</a><a class="btn ghost" href="<?php echo esc_url( cada_page_url( 'contact' ) ); ?>">Contact CADA</a></div>
</div></section>
<?php
get_footer();
