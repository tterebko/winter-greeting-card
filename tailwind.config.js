/** @type {import('tailwindcss').Config} */
module.exports = {
  darkMode: "class",
  content: [
    "./scripts/assets/_tailwind_content.html",
    "./scripts/styles/panel.tailwind.css"
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['system-ui', '-apple-system', '"Segoe UI"', 'Roboto', '"PingFang SC"', '"Noto Sans CJK SC"', 'sans-serif'],
        mono: ['ui-monospace', 'SFMono-Regular', 'Menlo', 'Consolas', 'monospace']
      },
      screens: {
        tv: "2400px"
      }
    }
  },
  plugins: []
};
