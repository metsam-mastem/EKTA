<?php get_header(); ?>
<main class="tr-main"><div class="tr-container">
  <section class="tr-hero">
    <p><?php esc_html_e('تجهیزات ورزشی، رزمی و باشگاهی', 'takrazm-reference'); ?></p>
    <h1><?php esc_html_e('تجهیزات متناسب با مسیر تمرین شما', 'takrazm-reference'); ?></h1>
    <p><?php esc_html_e('دسته‌بندی‌ها و محصولات را بررسی کنید و مشخصات هر محصول را ببینید.', 'takrazm-reference'); ?></p>
    <?php if (class_exists('WooCommerce')): ?><a class="tr-button" href="<?php echo esc_url(wc_get_page_permalink('shop')); ?>"><?php esc_html_e('مشاهده فروشگاه', 'takrazm-reference'); ?></a><?php endif; ?>
  </section>

  <?php if (class_exists('WooCommerce')): ?>
    <section class="tr-section">
      <h2><?php esc_html_e('دسته‌بندی محصولات', 'takrazm-reference'); ?></h2>
      <div class="tr-category-grid">
        <?php
        $terms = get_terms(['taxonomy'=>'product_cat','hide_empty'=>true,'parent'=>0,'number'=>10]);
        if (!is_wp_error($terms)):
          foreach ($terms as $term):
            $thumbnail_id = (int) get_term_meta($term->term_id, 'thumbnail_id', true);
            ?>
            <a class="tr-category-card" href="<?php echo esc_url(get_term_link($term)); ?>">
              <?php if ($thumbnail_id) { echo wp_get_attachment_image($thumbnail_id, 'woocommerce_thumbnail'); } ?>
              <strong><?php echo esc_html($term->name); ?></strong>
              <small><?php echo esc_html((string) $term->count); ?> <?php esc_html_e('محصول', 'takrazm-reference'); ?></small>
            </a>
          <?php endforeach; endif; ?>
      </div>
    </section>
    <section class="tr-section">
      <h2><?php esc_html_e('محصولات منتخب', 'takrazm-reference'); ?></h2>
      <?php
      $products = wc_get_products(['status'=>'publish','limit'=>8,'orderby'=>'date','order'=>'DESC']);
      if ($products):
        echo '<ul class="products columns-4">';
        foreach ($products as $product):
          $post_object = get_post($product->get_id());
          $GLOBALS['post'] = $post_object;
          $GLOBALS['product'] = $product;
          setup_postdata($post_object);
          wc_get_template_part('content', 'product');
        endforeach;
        wp_reset_postdata();
        unset($GLOBALS['product']);
        echo '</ul>';
      else:
        echo '<div class="tr-empty">' . esc_html__('محصولی برای نمایش وجود ندارد.', 'takrazm-reference') . '</div>';
      endif;
      ?>
    </section>
  <?php else: ?>
    <div class="tr-empty"><?php esc_html_e('برای فعال‌سازی فروشگاه، افزونه WooCommerce را نصب کنید.', 'takrazm-reference'); ?></div>
  <?php endif; ?>
</div></main>
<?php get_footer(); ?>
