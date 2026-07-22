import React from 'react'
import Link from 'next/link'
import Button from '../ui/Button'

export default function Navbar() {
  return (
    <div className="w-full bg-card p-4 flex items-center justify-between">
      <div className="flex items-center gap-4">
        <div className="font-bold">Zynthra</div>
      </div>
      <div className="flex items-center gap-4">
        <Link href="/">Home</Link>
        <Link href="/chat">Chat</Link>
        <Button>Sign In</Button>
      </div>
    </div>
  )
}
