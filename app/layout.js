import "./globals.css";

export const metadata = {
  title: "暖爪宠物洗护店",
  description: "暖爪宠物洗护为猫狗提供洗浴、修剪、皮毛护理和基础健康观察。",
};

export default function RootLayout({ children }) {
  return (
    <html lang="zh-CN">
      <body>{children}</body>
    </html>
  );
}
