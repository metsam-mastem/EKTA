<?php
if (!defined('ABSPATH')) { exit; }

function tr_theme_setup(): void {
    load_theme_textdomain('takrazm-reference', get_template_directory() . '/languages');
    add_theme_support('title-tag');
    add_theme_support('post-thumbnails');
    add_theme_support('custom-logo', ['height' => 80, 'width' => 220, 'flex-height' => true, 'flex-width' => true]);
    add_theme_support('woocommerce');
    add_theme_support('wc-product-gallery-zoom');
    add_theme_support('wc-product-gallery-lightbox');
    add_theme_support('wc-product-gallery-slider');
    register_nav_menus(['primary' => __('Primary Navigation', 'takrazm-reference')]);
}
add_action('after_setup_theme', 'tr_theme_setup');

function tr_enqueue_assets(): void {
    wp_enqueue_style('tr-style', get_stylesheet_uri(), [], wp_get_theme()->get('Version'));
}
add_action('wp_enqueue_scripts', 'tr_enqueue_assets');

function tr_product_columns(): int { return 4; }
add_filter('loop_shop_columns', 'tr_product_columns');

function tr_excerpt_length(int $length): int { return 24; }
add_filter('excerpt_length', 'tr_excerpt_length', 999);

function tr_product_card_link_text(): string {
    return __('مشاهده محصول', 'takrazm-reference');
}
add_filter('woocommerce_product_add_to_cart_text', 'tr_product_card_link_text');
add_filter('woocommerce_product_single_add_to_cart_text', static function (): string {
    return __('افزودن به سبد خرید', 'takrazm-reference');
});

function tr_product_search_form(): void {
    if (!class_exists('WooCommerce')) { return; }
    ?>
    <form class="tr-search" role="search" method="get" action="<?php echo esc_url(home_url('/')); ?>">
      <input type="search" name="s" value="<?php echo esc_attr(get_search_query()); ?>" placeholder="<?php esc_attr_e('جستجو در محصولات...', 'takrazm-reference'); ?>">
      <input type="hidden" name="post_type" value="product">
      <button class="tr-search-submit" type="submit"><?php esc_html_e('جستجو', 'takrazm-reference'); ?></button>
    </form>
    <?php
}
