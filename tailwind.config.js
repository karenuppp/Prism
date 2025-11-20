/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}", // 关键：指定所有 .vue 文件
  ],
  theme: {
    extend: {
      // 在这里添加您需要的自定义颜色，例如：
      primary: '#5E52FF',
    },
  },
  plugins: [],
}

