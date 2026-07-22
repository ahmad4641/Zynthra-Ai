import './globals.css'
import React from 'react'

export const metadata = {
  title: 'Zynthra AI',
  description: 'Enterprise Multi-Model AI Platform'
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <div className="min-h-screen bg-background text-white">{children}</div>
      </body>
    </html>
  )
}
