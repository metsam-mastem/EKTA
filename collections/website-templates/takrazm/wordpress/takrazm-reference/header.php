<!doctype html>
<html <?php language_attributes(); ?>>
<head><meta charset="<?php bloginfo('charset'); ?>"><meta name="viewport" content="width=device-width, initial-scale=1"><?php wp_head(); ?></head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<div class="tr-topbar"><div class="tr-container"><?php esc_html_e('فروشگاه تخصصی تجهیزات ورزشی و رزمی', 'takrazm-reference'); ?></div></div>
<header class="tr-header"><div class="tr-container tr-header-inner">
  <a class="tr-brand" href="<?php echo esc_url(home_url('/')); ?>">
    <?php if (has_custom_logo()) { the_custom_logo(); } else { bloginfo('name'); } ?>
  </a>
  <?php tr_product_search_form(); ?>
  <?php if (class_exists('WooCommerce')): ?>
    <a class="tr-header-link" href="<?php echo esc_url(wc_get_page_permalink('myaccount')); ?>"><?php esc_html_e('ورود | عضویت', 'takrazm-reference'); ?></a>
    <a class="tr-header-link tr-cart" href="<?php echo esc_url(wc_get_cart_url()); ?>"><?php esc_html_e('سبد خرید', 'takrazm-reference'); ?> (<?php echo esc_html(WC()->cart ? WC()->cart->get_cart_contents_count() : 0); ?>)</a>
  <?php endif; ?>
</div></header>
<nav class="tr-nav" aria-label="<?php esc_attr_e('فهرست اصلی', 'takrazm-reference'); ?>"><div class="tr-container"><?php wp_nav_menu(['theme_location'=>'primary','container'=>false,'fallback_cb'=>false,'menu_class'=>'menu']); ?></div></nav>
<details class="tr-mobile-menu"><summary><?php esc_html_e('فهرست دسته‌بندی‌ها', 'takrazm-reference'); ?></summary><?php wp_nav_menu(['theme_location'=>'primary','container'=>false,'fallback_cb'=>false,'menu_class'=>'menu']); ?></details>
