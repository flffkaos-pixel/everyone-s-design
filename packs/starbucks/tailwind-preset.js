/**
 * Starbucks design system - Tailwind CSS preset
 * Everyone's Design (https://everyonesdesign.pages.dev/)
 * Independently observed from public pages. Not affiliated with Starbucks.
 *
 * Usage:
 *   // tailwind.config.js
 *   const preset = require('./starbucks/tailwind-preset.js');
 *   module.exports = { presets: [preset], content: ['./src'] };
 */

module.exports = {
  theme: {
    extend: {
      colors: {
        'starbucks-green': '#006241',
        'green-accent': '#00754A',
        'house-green': '#1E3932',
        'green-uplift': '#2b5148',
        'green-light': '#d4e9e2',
        gold: '#cba258',
        white: '#ffffff',
        'neutral-warm': '#f2f0eb',
        ceramic: '#edebe9',
        black: '#000000',
        red: '#c82014',
      },
      fontFamily: {
        'display-10': '\'SoDoSans,Helvetica Neue,Arial\'',
        'jumbo-9': '\'SoDoSans,Helvetica Neue,Arial\'',
        'hero-large-8': '\'SoDoSans,Helvetica Neue,Arial\'',
        h1: '\'SoDoSans,Helvetica Neue,Arial\'',
        'body-large': '\'SoDoSans,Helvetica Neue,Arial\'',
        body: '\'SoDoSans,Helvetica Neue,Arial\'',
        small: '\'SoDoSans,Helvetica Neue,Arial\'',
      },
      fontSize: {
        'display-10': ["80px"],
        'jumbo-9': ["58px"],
        'hero-large-8': ["45px"],
        h1: ["24px"],
        'body-large': ["19px"],
        body: ["16px"],
        small: ["14px"],
      },
      fontWeight: {
        'display-10': '400',
        'jumbo-9': '400',
        'hero-large-8': '400',
        h1: '600',
        'body-large': '400',
        body: '400',
        small: '400',
      },
      lineHeight: {
        'display-10': '1.2',
        'jumbo-9': '1.2',
        'hero-large-8': '1.2',
        h1: '1.5',
        'body-large': '1.75',
        body: '1.5',
        small: '1.5',
      },
      letterSpacing: {
        'display-10': '-0.16px',
        'jumbo-9': '-0.16px',
        'hero-large-8': '-0.16px',
        h1: '-0.16px',
        'body-large': '-0.16px',
        body: '-0.01em',
        small: '-0.01em',
      },
      borderRadius: {
        '12-12px': 12.0,
        '50-50px': 50.0,
        'pill-9999px': 9999.0,
      },
    },
  },
};
