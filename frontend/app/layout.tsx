import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Agent 评估平台",
  description: "LLM Agent 评估平台",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="zh">
      <body className="antialiased">{children}</body>
    </html>
  );
}
