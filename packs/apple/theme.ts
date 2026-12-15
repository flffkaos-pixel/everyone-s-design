/**
 * Apple design system - typed theme object
 * Everyone's Design (https://everyonesdesign.pages.dev/)
 * Independently observed from public pages. Not affiliated with Apple.
 *
 * Usage:
 *   import theme, { type appleTheme } from './theme';
 *   const style = { background: theme.color.canvas };
 */

export const theme = {
  name: 'Apple',
  color: {
    primary: "#0066cc",
    'primary-focus': "#0071e3",
    'primary-on-dark': "#2997ff",
    ink: "#1d1d1f",
    body: "#1d1d1f",
    'body-on-dark': "#ffffff",
    'body-muted': "#cccccc",
    'ink-muted-80': "#333333",
    'ink-muted-48': "#7a7a7a",
    'divider-soft': "#f0f0f0",
    hairline: "#e0e0e0",
    canvas: "#ffffff",
    'canvas-parchment': "#f5f5f7",
    'surface-pearl': "#fafafc",
    'surface-tile-1': "#272729",
    'surface-tile-2': "#2a2a2c",
    'surface-tile-3': "#252527",
    'surface-black': "#000000",
    'surface-chip-translucent': "#d2d2d7",
    'on-primary': "#ffffff",
    'on-dark': "#ffffff",
  },
  typography: {
    'hero-display': {
      fontFamily: "SF Pro Display, system-ui, -apple-system, sans-serif",
      fontSize: 56.0,
      fontWeight: 600,
      lineHeight: "1.07",
      letterSpacing: -0.28,
    },
    'display-lg': {
      fontFamily: "SF Pro Display, system-ui, -apple-system, sans-serif",
      fontSize: 40.0,
      fontWeight: 600,
      lineHeight: "1.1",
      letterSpacing: 0.0,
    },
    'display-md': {
      fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif",
      fontSize: 34.0,
      fontWeight: 600,
      lineHeight: "1.47",
      letterSpacing: -0.374,
    },
    lead: {
      fontFamily: "SF Pro Display, system-ui, -apple-system, sans-serif",
      fontSize: 28.0,
      fontWeight: 400,
      lineHeight: "1.14",
      letterSpacing: 0.196,
    },
    'lead-airy': {
      fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif",
      fontSize: 24.0,
      fontWeight: 300,
      lineHeight: "1.5",
      letterSpacing: 0.0,
    },
    tagline: {
      fontFamily: "SF Pro Display, system-ui, -apple-system, sans-serif",
      fontSize: 21.0,
      fontWeight: 600,
      lineHeight: "1.19",
      letterSpacing: 0.231,
    },
    'body-strong': {
      fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif",
      fontSize: 17.0,
      fontWeight: 600,
      lineHeight: "1.24",
      letterSpacing: -0.374,
    },
    body: {
      fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif",
      fontSize: 17.0,
      fontWeight: 400,
      lineHeight: "1.47",
      letterSpacing: -0.374,
    },
    'dense-link': {
      fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif",
      fontSize: 17.0,
      fontWeight: 400,
      lineHeight: "2.41",
      letterSpacing: 0.0,
    },
    caption: {
      fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif",
      fontSize: 14.0,
      fontWeight: 400,
      lineHeight: "1.43",
      letterSpacing: -0.224,
    },
    'caption-strong': {
      fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif",
      fontSize: 14.0,
      fontWeight: 600,
      lineHeight: "1.29",
      letterSpacing: -0.224,
    },
    'button-large': {
      fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif",
      fontSize: 18.0,
      fontWeight: 300,
      lineHeight: "1.0",
      letterSpacing: 0.0,
    },
    'button-utility': {
      fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif",
      fontSize: 14.0,
      fontWeight: 400,
      lineHeight: "1.29",
      letterSpacing: -0.224,
    },
    'fine-print': {
      fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif",
      fontSize: 12.0,
      fontWeight: 400,
      lineHeight: "1.0",
      letterSpacing: -0.12,
    },
    'micro-legal': {
      fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif",
      fontSize: 10.0,
      fontWeight: 400,
      lineHeight: "1.3",
      letterSpacing: -0.08,
    },
    'nav-link': {
      fontFamily: "SF Pro Text, system-ui, -apple-system, sans-serif",
      fontSize: 12.0,
      fontWeight: 400,
      lineHeight: "1.0",
      letterSpacing: -0.12,
    },
  },
  radius: {
    'none-0px': 0.0,
    'xs-5px': 5.0,
    'sm-8px': 8.0,
    'md-11px': 11.0,
    'lg-18px': 18.0,
    'pill-9999px': 9999.0,
    'full-9999px': 9999.0,
  },
  component: {
    'button-primary': {
      background: "#0066cc",
      color: "#ffffff",
      borderRadius: "9999px",
    },
    'button-primary-focus': {
      background: "#0066cc",
      color: "#ffffff",
      borderRadius: "9999px",
    },
    'button-primary-active': {
      background: "#0066cc",
      color: "#ffffff",
      borderRadius: "9999px",
    },
    'button-secondary-pill': {
      background: "#ffffff",
      color: "#000000",
      borderRadius: "9999px",
    },
    'button-dark-utility': {
      background: "#1d1d1f",
      color: "#ffffff",
      borderRadius: "8px",
    },
    'button-pearl-capsule': {
      background: "#fafafc",
      color: "#000000",
      borderRadius: "11px",
    },
    'button-store-hero': {
      background: "#0066cc",
      color: "#ffffff",
      borderRadius: "9999px",
    },
    'button-icon-circular': {
      background: "#d2d2d7",
      color: "#000000",
      borderRadius: "9999px",
    },
    'text-link': {
      background: "transparent",
      color: "#f5f5f7",
      borderRadius: "8px",
    },
    'text-link-on-dark': {
      background: "transparent",
      color: "#f5f5f7",
      borderRadius: "8px",
    },
    'global-nav': {
      background: "#000000",
      color: "#ffffff",
      borderRadius: "8px",
    },
    'sub-nav-frosted': {
      background: "#f5f5f7",
      color: "#000000",
      borderRadius: "8px",
    },
    'product-tile-light': {
      background: "#ffffff",
      color: "#000000",
      borderRadius: "0px",
    },
    'product-tile-parchment': {
      background: "#f5f5f7",
      color: "#000000",
      borderRadius: "0px",
    },
    'product-tile-dark': {
      background: "#272729",
      color: "#ffffff",
      borderRadius: "0px",
    },
    'product-tile-dark-2': {
      background: "#2a2a2c",
      color: "#ffffff",
      borderRadius: "0px",
    },
    'product-tile-dark-3': {
      background: "#252527",
      color: "#ffffff",
      borderRadius: "0px",
    },
    'store-utility-card': {
      background: "#ffffff",
      color: "#000000",
      borderRadius: "18px",
    },
    'configurator-option-chip': {
      background: "#ffffff",
      color: "#000000",
      borderRadius: "9999px",
    },
    'configurator-option-chip-selected': {
      background: "#ffffff",
      color: "#000000",
      borderRadius: "9999px",
    },
    'search-input': {
      background: "#ffffff",
      color: "#000000",
      borderRadius: "9999px",
    },
    'floating-sticky-bar': {
      background: "#f5f5f7",
      color: "#000000",
      borderRadius: "8px",
    },
    'environment-quote-card': {
      background: "#272729",
      color: "#ffffff",
      borderRadius: "0px",
    },
    footer: {
      background: "#f5f5f7",
      color: "#000000",
      borderRadius: "8px",
    },
  },
} as const;

export type appleTheme = typeof theme;
export type appleColor = keyof typeof theme.color;
export type appleRadius = keyof typeof theme.radius;
export default theme;
