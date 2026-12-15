/**
 * Spotify design system - typed theme object
 * Everyone's Design (https://everyonesdesign.pages.dev/)
 * Independently observed from public pages. Not affiliated with Spotify.
 *
 * Usage:
 *   import theme, { type spotifyTheme } from './theme';
 *   const style = { background: theme.color.canvas };
 */

export const theme = {
  name: 'Spotify',
  color: {
    'spotify-green': "#1ed760",
    'near-black': "#121212",
    'dark-surface': "#181818",
    'mid-dark': "#1f1f1f",
    white: "#ffffff",
    silver: "#b3b3b3",
    'negative-red': "#f3727f",
    'warning-orange': "#ffa42b",
    'announcement-blue': "#539df5",
    'border-gray': "#4d4d4d",
    'light-border': "#7c7c7c",
  },
  typography: {
    'section-title': {
      fontFamily: "'SpotifyMixUITitle,Helvetica,Arial'",
      fontSize: 24.0,
      fontWeight: 700,
      lineHeight: "1.3",
      letterSpacing: 0,
    },
    'feature-heading': {
      fontFamily: "'SpotifyMixUI,Helvetica,Arial'",
      fontSize: 18.0,
      fontWeight: 600,
      lineHeight: "1.30",
      letterSpacing: 0,
    },
    body: {
      fontFamily: "'SpotifyMixUI,Helvetica,Arial'",
      fontSize: 16.0,
      fontWeight: 400,
      lineHeight: "1.4",
      letterSpacing: 0,
    },
    'button-uppercase': {
      fontFamily: "'SpotifyMixUI,Helvetica,Arial'",
      fontSize: 14.0,
      fontWeight: 600,
      lineHeight: "1.00",
      letterSpacing: 1.4,
    },
    'nav-link': {
      fontFamily: "'SpotifyMixUI,Helvetica,Arial'",
      fontSize: 14.0,
      fontWeight: 700,
      lineHeight: "1.2",
      letterSpacing: 0,
    },
    caption: {
      fontFamily: "'SpotifyMixUI,Helvetica,Arial'",
      fontSize: 14.0,
      fontWeight: 400,
      lineHeight: "1.5",
      letterSpacing: 0,
    },
  },
  radius: {
    '2-2px': 2.0,
    '4-4px': 4.0,
    '6-6px': 6.0,
    '8-8px': 8.0,
    '100-100px': 100.0,
    '500-500px': 500.0,
    'pill-9999px': 9999.0,
  },
  component: {
    'button-dark-pill': {
      background: "#1f1f1f",
      color: "#ffffff",
      borderRadius: "9999px",
    },
    'button-light-pill': {
      background: "#eeeeee",
      color: "#181818",
      borderRadius: "500px",
    },
    'button-outlined-pill': {
      background: "transparent",
      color: "#ffffff",
      borderRadius: "9999px",
    },
    'button-circular-play': {
      background: "#1f1f1f",
      color: "#ffffff",
      borderRadius: "50%",
    },
    'search-input': {
      background: "#1f1f1f",
      color: "#ffffff",
      borderRadius: "500px",
    },
  },
} as const;

export type spotifyTheme = typeof theme;
export type spotifyColor = keyof typeof theme.color;
export type spotifyRadius = keyof typeof theme.radius;
export default theme;
