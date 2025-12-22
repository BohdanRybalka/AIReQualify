import type { Metadata } from "next"
import "./globals.css"

export const metadata: Metadata = {
  title: "Intelligent Reskilling Pathfinder",
  description:
    "AI-powered career transition planning using Vector Space Models and Graph Theory",
}

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode
}>) {
  return (
    <html lang="en">
      <body className="font-sans antialiased">{children}</body>
    </html>
  )
}
