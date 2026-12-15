/**
 * Starbucks design system - typed theme object
 * Everyone's Design (https://everyonesdesign.pages.dev/)
 * Independently observed from public pages. Not affiliated with Starbucks.
 *
 * Usage:
 *   import theme, { type starbucksTheme } from './theme';
 *   const style = { background: theme.color.canvas };
 */

export const theme = {
  name: 'Starbucks',
  color: {
    'starbucks-green': "#006241",
    'green-accent': "#00754A",
    'house-green': "#1E3932",
    'green-uplift': "#2b5148",
    'green-light': "#d4e9e2",
    gold: "#cba258",
    white: "#ffffff",
    'neutral-warm': "#f2f0eb",
    ceramic: "#edebe9",
    black: "#000000",
    red: "#c82014",
  },
  typography: {
    'display-10': {
      fontFamily: "'SoDoSans,Helvetica Neue,Arial'",
      fontSize: 80.0,
      fontWeight: 400,
      lineHeight: "1.2",
      letterSpacing: -0.16,
    },
    'jumbo-9': {
      fontFamily: "'SoDoSans,Helvetica Neue,Arial'",
      fontSize: 58.0,
      fontWeight: 400,
      lineHeight: "1.2",
      letterSpacing: -0.16,
    },
    'hero-large-8': {
      fontFamily: "'SoDoSans,Helvetica Neue,Arial'",
      fontSize: 45.0,
      fontWeight: 400,
      lineHeight: "1.2",
      letterSpacing: -0.16,
    },
    h1: {
      fontFamily: "'SoDoSans,Helvetica Neue,Arial'",
      fontSize: 24.0,
      fontWeight: 600,
      lineHeight: "1.5",
      letterSpacing: -0.16,
    },
    'body-large': {
      fontFamily: "'SoDoSans,Helvetica Neue,Arial'",
      fontSize: 19.0,
      fontWeight: 400,
      lineHeight: "1.75",
      letterSpacing: -0.16,
    },
    body: {
      fontFamily: "'SoDoSans,Helvetica Neue,Arial'",
      fontSize: 16.0,
      fontWeight: 400,
      lineHeight: "1.5",
      letterSpacing: -0.16,
    },
    small: {
      fontFamily: "'SoDoSans,Helvetica Neue,Arial'",
      fontSize: 14.0,
      fontWeight: 400,
      lineHeight: "1.5",
      letterSpacing: -0.16,
    },
  },
  radius: {
    '12-12px': 12.0,
    '50-50px': 50.0,
    'pill-9999px': 9999.0,
  },
  component: {
    'button-primary-filled': {
      background: "#00754A",
      color: "#ffffff",
      borderRadius: "50%",
    },
    'button-primary-outlined': {
      background: "transparent",
      color: "#f5f5f7",
      borderRadius: "50%",
    },
    'button-black-filled': {
      background: "#000000",
      color: "#ffffff",
      borderRadius: "50%",
    },
    'button-dark-outlined': {
      background: "transparent",
      color: "#f5f5f7",
      borderRadius: "50%",
    },
    'button-frap': {
      background: "#00754A",
      color: "#ffffff",
      borderRadius: "50%",
    },
  },
} as const;

export type starbucksTheme = typeof theme;
export type starbucksColor = keyof typeof theme.color;
export type starbucksRadius = keyof typeof theme.radius;
export default theme;
