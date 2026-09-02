/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#fff7f2',
          100: '#ffeedebd',
          200: '#ffd7b5',
          300: '#ffb982',
          400: '#f9904d',
          500: '#c25e2e', // Terracotta warm accent
          600: '#b44e23',
          700: '#963c1c',
          800: '#79331d',
          900: '#632c1b',
        },
        neutral: {
          sand: '#f5f2eb',
          concrete: '#e2dec',
          charcoal: '#1c1b18',
        },
      },
      fontFamily: {
        serif: ['Cinzel', 'Georgia', 'serif'],
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
      boxShadow: {
        warm: '0 10px 30px -10px rgba(194, 94, 46, 0.15)',
        'warm-lg': '0 20px 40px -15px rgba(194, 94, 46, 0.25)',
        '3d': '0 15px 35px -5px rgba(0, 0, 0, 0.1), 0 5px 15px -5px rgba(194, 94, 46, 0.1)',
        '3d-hover': '0 30px 60px -15px rgba(0, 0, 0, 0.15), 0 15px 30px -10px rgba(194, 94, 46, 0.2)',
      },
      borderRadius: {
        architectural: '0.75rem',
      },
      keyframes: {
        'float-slow': {
          '0%, 100%': { transform: 'translateY(0)' },
          '50%': { transform: 'translateY(-10px)' },
        },
        'float-3d': {
          '0%, 100%': { transform: 'translateY(0) rotateX(2deg) rotateY(1deg)' },
          '50%': { transform: 'translateY(-12px) rotateX(-2deg) rotateY(-1deg)' },
        }
      },
      animation: {
        'float-slow': 'float-slow 6s ease-in-out infinite',
        'float-3d': 'float-3d 7s ease-in-out infinite',
      }
    },
  },
  plugins: [
    function({ addUtilities }) {
      addUtilities({
        '.translate-z-10': {
          transform: 'translateZ(10px)',
        },
      })
    }
  ],
};
