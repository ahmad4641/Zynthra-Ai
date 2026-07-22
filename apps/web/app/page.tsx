import React from 'react'
import Link from 'next/link'

export default function Home() {
  return (
    <main className="p-8">
      <header className="flex items-center justify-between">
        <h1 className="text-4xl font-bold">Zynthra AI</h1>
        <nav>
          <Link href="/chat" className="mr-4">Chat</Link>
          <Link href="/studio" className="mr-4">Studio</Link>
          <Link href="/agents">Agents</Link>
        </nav>
      </header>

      <section className="mt-12">
        <h2 className="text-2xl font-semibold">Welcome</h2>
        <p className="mt-4 text-gray-300">Enterprise multi-model AI platform foundation.</p>
      </section>
    </main>
  )
}
