<?php get_header(); ?>
<main class="tr-main"><div class="tr-container">
<?php if (have_posts()): ?>
<div class="tr-section"><h1><?php echo is_home() ? esc_html(get_bloginfo('name')) : esc_html(get_the_archive_title()); ?></h1></div>
<div class="tr-grid"><?php while (have_posts()): the_post(); ?>
<article <?php post_class('tr-card'); ?>>
<a href="<?php the_permalink(); ?>"><?php if (has_post_thumbnail()) { the_post_thumbnail('medium_large'); } ?>
<div class="tr-card-body"><h2><?php the_title(); ?></h2><?php the_excerpt(); ?></div></a>
</article>
<?php endwhile; ?></div><?php the_posts_pagination(); ?>
<?php else: ?><div class="tr-empty"><?php esc_html_e('محتوایی برای نمایش وجود ندارد.', 'takrazm-reference'); ?></div><?php endif; ?>
</div></main>
<?php get_footer(); ?>
