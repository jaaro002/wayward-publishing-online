<?php
/**
 * Plugin Name: Wayward Desktop
 * Description: Makes the Wayward Publishing site behave like a computer desktop: icons open as windows, with a clock, ticker and Spotify player. Pages and posts stay editable in WordPress.
 * Version: 1.0.1
 * Author: Wayward Publishing
 * License: GPL-2.0-or-later
 */

defined( 'ABSPATH' ) || exit;

// Pages open inside the home page, so every page needs the same block styles.
add_filter( 'should_load_separate_core_block_assets', '__return_false', 20 );

add_action(
	'wp_enqueue_scripts',
	function () {
		$dir = plugin_dir_path( __FILE__ );
		$url = plugin_dir_url( __FILE__ );
		wp_enqueue_style( 'wayward-desktop', $url . 'desktop.css', array(), (string) filemtime( $dir . 'desktop.css' ) );
		wp_enqueue_script( 'wayward-desktop', $url . 'app.js', array(), (string) filemtime( $dir . 'app.js' ), true );
	},
	100
);
