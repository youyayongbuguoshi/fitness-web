/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{vue,js,ts,jsx,tsx}'],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Noto Sans SC', 'Source Han Sans SC', 'Microsoft YaHei', 'PingFang SC', 'sans-serif'],
      },
      colors: {
        ink: {
          950: '#0B0F14',
          900: '#111820',
          800: '#1B2430',
        },
        neon: {
          lime: '#B8FF3C',
          cyan: '#00D4FF',
          violet: '#7C3AED',
        },
      },
      boxShadow: {
        glow: '0 0 32px rgba(184, 255, 60, 0.18)',
        cyan: '0 0 28px rgba(0, 212, 255, 0.16)',
      },
      keyframes: {
        float: {
          '0%, 100%': { transform: 'translateY(0)' },
          '50%': { transform: 'translateY(-10px)' },
        },
        pulseGlow: {
          '0%, 100%': { opacity: '0.65' },
          '50%': { opacity: '1' },
        },
      },
      animation: {
        float: 'float 6s ease-in-out infinite',
        'pulse-glow': 'pulseGlow 2.5s ease-in-out infinite',
      },
    },
  },
  plugins: [require('tailwindcss-animate')],
}
