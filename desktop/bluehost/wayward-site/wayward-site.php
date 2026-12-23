<?php
/**
 * Plugin Name: Wayward Publishing Site
 * Description: Puts the Wayward Publishing desktop site at /wayward/ on this website. Your theme, pages and posts are not touched. Deactivate to take it down.
 * Version: 1.0.1
 * Author: Jackson Aaron
 * Requires PHP: 7.4
 */
defined( 'ABSPATH' ) || exit;

const WAYWARD_SITE_VERSION = '1.0.1';
const WAYWARD_SITE_MARK    = '.wayward-site'; // Only a folder holding this file is ever changed or removed.

function wayward_site_dir() {
	require_once ABSPATH . 'wp-admin/includes/file.php';
	return trailingslashit( get_home_path() ) . 'wayward';
}

function wayward_site_copy( $from, $to ) {
	if ( ! wp_mkdir_p( $to ) ) {
		return false;
	}
	foreach ( array_diff( scandir( $from ), array( '.', '..' ) ) as $f ) {
		$ok = is_dir( "$from/$f" ) ? wayward_site_copy( "$from/$f", "$to/$f" ) : copy( "$from/$f", "$to/$f" );
		if ( ! $ok ) {
			return false;
		}
		if ( is_file( "$to/$f" ) ) {
			chmod( "$to/$f", 0644 );
		}
	}
	// wp_mkdir_p copies the parent's mode. On cPanel hosts public_html is 0750, which locks the web server out of new folders.
	return chmod( $to, 0755 );
}

function wayward_site_remove( $dir ) {
	foreach ( array_diff( scandir( $dir ), array( '.', '..' ) ) as $f ) {
		$p = "$dir/$f";
		is_dir( $p ) && ! is_link( $p ) ? wayward_site_remove( $p ) : unlink( $p );
	}
	rmdir( $dir );
}

/** Copies the site into place. Returns '' or the reason it could not. */
function wayward_site_install() {
	$dir  = wayward_site_dir();
	$mark = $dir . '/' . WAYWARD_SITE_MARK;
	if ( file_exists( $dir ) && ! file_exists( $mark ) ) {
		return 'There is already a folder called "wayward" on this site, so nothing was changed. Rename that folder, then deactivate and activate this plugin again.';
	}
	if ( ! file_exists( $dir ) && get_page_by_path( 'wayward' ) ) {
		return 'There is already a page at /wayward/, so nothing was changed. Give that page another address, then deactivate and activate this plugin again.';
	}
	if ( ! wp_mkdir_p( $dir ) || false === file_put_contents( $mark, 'installing' ) || ! wayward_site_copy( __DIR__ . '/site', $dir ) ) {
		return 'WordPress could not write the site files. Upload them with Bluehost File Manager instead.';
	}
	file_put_contents( $mark, WAYWARD_SITE_VERSION );
	return '';
}

register_activation_hook( __FILE__, function () {
	update_option( 'wayward_site_error', wayward_site_install(), false );
} );

register_deactivation_hook( __FILE__, function () {
	$dir = wayward_site_dir();
	if ( ! is_link( $dir ) && file_exists( $dir . '/' . WAYWARD_SITE_MARK ) ) {
		wayward_site_remove( $dir );
	}
	delete_option( 'wayward_site_error' );
} );

// Uploading a newer copy of this plugin does not run activation, so refresh the files here.
add_action( 'admin_init', function () {
	$mark = wayward_site_dir() . '/' . WAYWARD_SITE_MARK;
	if ( current_user_can( 'activate_plugins' ) && file_exists( $mark ) && WAYWARD_SITE_VERSION !== file_get_contents( $mark ) ) {
		update_option( 'wayward_site_error', wayward_site_install(), false );
	}
} );

add_action( 'admin_notices', function () {
	$screen = get_current_screen();
	if ( ! $screen || 'plugins' !== $screen->id || ! current_user_can( 'activate_plugins' ) ) {
		return;
	}
	$error = get_option( 'wayward_site_error' );
	if ( $error ) {
		echo '<div class="notice notice-error"><p><strong>Wayward Publishing Site:</strong> ' . esc_html( $error ) . '</p></div>';
	} else {
		$url = home_url( '/wayward/' );
		echo '<div class="notice notice-success is-dismissible"><p>The Wayward site is up at <a href="' . esc_url( $url ) . '">' . esc_html( $url ) . '</a>.</p></div>';
	}
} );

add_filter( 'plugin_action_links_' . plugin_basename( __FILE__ ), function ( $links ) {
	array_unshift( $links, '<a href="' . esc_url( home_url( '/wayward/' ) ) . '">View site</a>' );
	return $links;
} );
