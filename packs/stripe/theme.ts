/**
 * Stripe design system - typed theme object
 * Everyone's Design (https://everyonesdesign.pages.dev/)
 * Independently observed from public pages. Not affiliated with Stripe.
 *
 * Usage:
 *   import theme, { type stripeTheme } from './theme';
 *   const style = { background: theme.color.canvas };
 */

export const theme = {
  name: 'Stripe',
  color: {
    primary: "#533afd",
    'primary-deep': "#4434d4",
    'primary-press': "#2e2b8c",
    'primary-soft': "#665efd",
    'primary-bg-subdued-hover': "#b9b9f9",
    'brand-dark-900': "#1c1e54",
    ink: "#0d253d",
    'ink-secondary': "#273951",
    'ink-mute': "#64748d",
    'ink-mute-2': "#61718a",
    'on-primary': "#ffffff",
    canvas: "#ffffff",
    'canvas-soft': "#f6f9fc",
    'canvas-cream': "#f5e9d4",
    hairline: "#e3e8ee",
    'hairline-input': "#a8c3de",
    ruby: "#ea2261",
    magenta: "#f96bee",
    lemon: "#9b6829",
    'shadow-blue': "#003770",
  },
  typography: {
    'display-xxl': {
      fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif",
      fontSize: 56.0,
      fontWeight: 300,
      lineHeight: "1.03",
      letterSpacing: -1.4,
    },
    'display-xl': {
      fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif",
      fontSize: 48.0,
      fontWeight: 300,
      lineHeight: "1.15",
      letterSpacing: -0.96,
    },
    'display-lg': {
      fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif",
      fontSize: 32.0,
      fontWeight: 300,
      lineHeight: "1.1",
      letterSpacing: -0.64,
    },
    'display-md': {
      fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif",
      fontSize: 26.0,
      fontWeight: 300,
      lineHeight: "1.12",
      letterSpacing: -0.26,
    },
    'heading-lg': {
      fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif",
      fontSize: 22.0,
      fontWeight: 300,
      lineHeight: "1.1",
      letterSpacing: -0.22,
    },
    'heading-md': {
      fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif",
      fontSize: 20.0,
      fontWeight: 300,
      lineHeight: "1.4",
      letterSpacing: -0.2,
    },
    'heading-sm': {
      fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif",
      fontSize: 18.0,
      fontWeight: 300,
      lineHeight: "1.4",
      letterSpacing: 0.0,
    },
    'body-lg': {
      fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif",
      fontSize: 16.0,
      fontWeight: 300,
      lineHeight: "1.4",
      letterSpacing: 0.0,
    },
    'body-md': {
      fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif",
      fontSize: 15.0,
      fontWeight: 300,
      lineHeight: "1.4",
      letterSpacing: 0.0,
    },
    'body-tabular': {
      fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif",
      fontSize: 14.0,
      fontWeight: 300,
      lineHeight: "1.4",
      letterSpacing: -0.42,
    },
    'button-md': {
      fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif",
      fontSize: 16.0,
      fontWeight: 400,
      lineHeight: "1.0",
      letterSpacing: 0.0,
    },
    'button-sm': {
      fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif",
      fontSize: 14.0,
      fontWeight: 400,
      lineHeight: "1.0",
      letterSpacing: 0.0,
    },
    caption: {
      fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif",
      fontSize: 13.0,
      fontWeight: 400,
      lineHeight: "1.4",
      letterSpacing: -0.39,
    },
    micro: {
      fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif",
      fontSize: 11.0,
      fontWeight: 300,
      lineHeight: "1.4",
      letterSpacing: 0.0,
    },
    'micro-cap': {
      fontFamily: "sohne-var, 'SF Pro Display', system-ui, -apple-system, sans-serif",
      fontSize: 10.0,
      fontWeight: 400,
      lineHeight: "1.15",
      letterSpacing: 0.1,
    },
  },
  radius: {
    'xs-4px': 4.0,
    'sm-6px': 6.0,
    'md-8px': 8.0,
    'lg-12px': 12.0,
    'xl-16px': 16.0,
    'pill-9999px': 9999.0,
  },
  component: {
    'button-primary-pill': {
      background: "#533afd",
      color: "#ffffff",
      borderRadius: "9999px",
    },
    'button-primary-pill-pressed': {
      background: "#2e2b8c",
      color: "#ffffff",
      borderRadius: "9999px",
    },
    'button-secondary': {
      background: "#ffffff",
      color: "#000000",
      borderRadius: "9999px",
    },
    'button-on-dark': {
      background: "#1c1e54",
      color: "#ffffff",
      borderRadius: "9999px",
    },
    'text-input': {
      background: "#ffffff",
      color: "#000000",
      borderRadius: "6px",
    },
    'text-input-focused': {
      background: "#ffffff",
      color: "#000000",
      borderRadius: "6px",
    },
    'card-feature-light': {
      background: "#ffffff",
      color: "#000000",
      borderRadius: "12px",
    },
    'card-pricing': {
      background: "#ffffff",
      color: "#000000",
      borderRadius: "12px",
    },
    'card-pricing-featured': {
      background: "#1c1e54",
      color: "#ffffff",
      borderRadius: "12px",
    },
    'card-cream-band': {
      background: "#f5e9d4",
      color: "#000000",
      borderRadius: "12px",
    },
    'card-dashboard-mockup': {
      background: "#ffffff",
      color: "#000000",
      borderRadius: "12px",
    },
    'pill-tag-soft': {
      background: "#b9b9f9",
      color: "#000000",
      borderRadius: "9999px",
    },
    'nav-bar-on-mesh': {
      background: "#ffffff",
      color: "#000000",
      borderRadius: "4px",
    },
    'link-on-light': {
      background: "#ffffff",
      color: "#000000",
      borderRadius: "4px",
    },
    'footer-light': {
      background: "#ffffff",
      color: "#000000",
      borderRadius: "4px",
    },
  },
} as const;

export type stripeTheme = typeof theme;
export type stripeColor = keyof typeof theme.color;
export type stripeRadius = keyof typeof theme.radius;
export default theme;
