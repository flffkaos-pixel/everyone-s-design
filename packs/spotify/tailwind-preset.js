/**
 * Spotify design system - Tailwind CSS preset
 * Everyone's Design (https://everyonesdesign.pages.dev/)
 * Independently observed from public pages. Not affiliated with Spotify.
 *
 * Usage:
 *   // tailwind.config.js
 *   const preset = require('./spotify/tailwind-preset.js');
 *   module.exports = { presets: [preset], content: ['./src'] };
 */

module.exports = {
  theme: {
    extend: {
      colors: {
        'spotify-green': '#1ed760',
        'near-black': '#121212',
        'dark-surface': '#181818',
        'mid-dark': '#1f1f1f',
        white: '#ffffff',
        silver: '#b3b3b3',
        'negative-red': '#f3727f',
        'warning-orange': '#ffa42b',
        'announcement-blue': '#539df5',
        'border-gray': '#4d4d4d',
        'light-border': '#7c7c7c',
      },
      fontFamily: {
        'section-title': '\'SpotifyMixUITitle,Helvetica,Arial\'',
        'feature-heading': '\'SpotifyMixUI,Helvetica,Arial\'',
        body: '\'SpotifyMixUI,Helvetica,Arial\'',
        'button-uppercase': '\'SpotifyMixUI,Helvetica,Arial\'',
        'nav-link': '\'SpotifyMixUI,Helvetica,Arial\'',
        caption: '\'SpotifyMixUI,Helvetica,Arial\'',
      },
      fontSize: {
        'section-title': ["24px"],
        'feature-heading': ["18px"],
        body: ["16px"],
        'button-uppercase': ["14px"],
        'nav-link': ["14px"],
        caption: ["14px"],
      },
      fontWeight: {
        'section-title': '700',
        'feature-heading': '600',
        body: '400',
        'button-uppercase': '600',
        'nav-link': '700',
        caption: '400',
      },
      lineHeight: {
        'section-title': '1.3',
        'feature-heading': '1.30',
        body: '1.4',
        'button-uppercase': '1.00',
        'nav-link': '1.2',
        caption: '1.5',
      },
      letterSpacing: {
        'section-title': 'normal',
        'feature-heading': 'normal',
        body: 'normal',
        'button-uppercase': '1.4px',
        'nav-link': 'normal',
        caption: 'normal',
      },
      borderRadius: {
        '2-2px': 2.0,
        '4-4px': 4.0,
        '6-6px': 6.0,
        '8-8px': 8.0,
        '100-100px': 100.0,
        '500-500px': 500.0,
        'pill-9999px': 9999.0,
      },
    },
  },
};
