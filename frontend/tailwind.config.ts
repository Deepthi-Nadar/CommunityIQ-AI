import type { Config } from "tailwindcss";

const config: Config = {
  darkMode: "class",
  content: [
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        background: "#05060a",
        surface: "rgba(255, 255, 255, 0.06)",
        border: "rgba(255, 255, 255, 0.12)",
        accent: "#6366f1",
        accentSoft: "#8b5cf6",
      },
      backgroundImage: {
        aurora:
          "radial-gradient(60% 60% at 20% 20%, rgba(99,102,241,0.25) 0%, rgba(0,0,0,0) 60%), radial-gradient(50% 50% at 80% 30%, rgba(139,92,246,0.2) 0%, rgba(0,0,0,0) 60%)",
      },
      backdropBlur: {
        glass: "16px",
      },
    },
  },
  plugins: [],
};

export default config;
