<!doctype html>
<html <?php language_attributes(); ?>>
<head><meta charset="<?php bloginfo('charset'); ?>"><meta name="viewport" content="width=device-width, initial-scale=1"><?php wp_head(); ?></head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<div class="tr-topbar"><div class="tr-container"><?php esc_html_e('فروشگاه تجهیزات ورزشی و رزمی', 'takrazm-reference'); ?></div></div>
<header class="tr-header"><div class="tr-container tr-header-inner">
<a class="tr-brand" href="<?php echo esc_url(home_url('/')); ?>"><?php if (has_custom_logo()) { the_custom_logo(); } else { bloginfo('name'); } ?></a>
<form class="tr-search" role="search" method="get" action="<?php echo esc_url(home_url('/')); ?>"><input type="search" name="s" placeholder="<?php esc_attr_e('جستجوی محصولات…', 'takrazm-reference'); ?>" value="<?php echo get_search_query(); ?>"><?php if (class_exists('WooCommerce')): ?><input type="hidden" name="post_type" value="product"><?php endif; ?></form>
<a href="<?php echo esc_url(function_exists('wc_get_cart_url') ? wc_get_cart_url() : home_url('/')); ?>"><?php esc_html_e('سبد خرید', 'takrazm-reference'); ?></a>
</div></header>
<nav class="tr-nav"><div class="tr-container"><?php wp_nav_menu(['theme_location'=>'primary','container'=>false,'fallback_cb'=>false]); ?></div></nav>
