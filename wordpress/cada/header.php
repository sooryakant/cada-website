<?php if ( ! defined( 'ABSPATH' ) ) { exit; } ?>
<!DOCTYPE html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1">
<?php wp_head(); ?>
</head>
<?php // WordPress body classes ("page", "home") are left out on purpose: the site stylesheet uses those names for other things. ?>
<body<?php echo is_admin_bar_showing() ? ' class="admin-bar"' : ''; ?>>
<?php wp_body_open(); ?>
<?php cada_header(); ?>
<main id="main">
