"use client";

import Sidebar from "@/components/dashboard/sidebar";

export default function EnterprisePage() {
  const stats = [
    { label: 'Total Users', value: '1,240', change: '+12%', icon: '👥' },
    { label: 'API Calls', value: '580K', change: '+34%', icon: '⚡' },
    { label: 'Revenue (MRR)', value: '$24.5K', change: '+18%', icon: '💰' },
    { label: 'Active Agents', value: '15', change: '+3', icon: '🤖' },
  ];

  return (
    <div className="flex min-h-screen bg-[#070B14] text-white">
      <Sidebar />
      <main className="flex-1 p-8">
        <h1 className="text-3xl font-bold mb-2">Enterprise Dashboard</h1>
        <p className="text-gray-400 mb-8">Organizations, teams, billing, and platform analytics.</p>

        {/* Stats Grid */}
        <div className="grid md:grid-cols-4 gap-5 mb-10">
          {stats.map((stat) => (
            <div key={stat.label} className="p-5 rounded-2xl bg-white/5 border border-white/10">
              <div className="flex items-center justify-between mb-3">
                <span className="text-2xl">{stat.icon}</span>
                <span className="text-xs px-2 py-1 rounded-full bg-emerald-500/20 text-emerald-400 font-medium">{stat.change}</span>
              </div>
              <p className="text-2xl font-bold">{stat.value}</p>
              <p className="text-sm text-gray-500 mt-1">{stat.label}</p>
            </div>
          ))}
        </div>

        {/* Quick Management Cards */}
        <div className="grid md:grid-cols-3 gap-5">
          {[
            { title: 'Teams & Roles', desc: 'Manage organizations, invite members, assign roles.', icon: '🏢', color: 'from-blue-500/15 to-blue-900/10', border: 'border-blue-500/20' },
            { title: 'Billing & Stripe', desc: 'Subscription plans, invoices, and payment methods.', icon: '💳', color: 'from-purple-500/15 to-purple-900/10', border: 'border-purple-500/20' },
            { title: 'API Keys', desc: 'Generate and manage API keys for integrations.', icon: '🔑', color: 'from-amber-500/15 to-amber-900/10', border: 'border-amber-500/20' },
            { title: 'Audit Logs', desc: 'Track all platform activity and security events.', icon: '📋', color: 'from-emerald-500/15 to-emerald-900/10', border: 'border-emerald-500/20' },
            { title: 'Cost Tracking', desc: 'Monitor LLM token usage and costs per model.', icon: '📈', color: 'from-red-500/15 to-red-900/10', border: 'border-red-500/20' },
            { title: 'Security', desc: 'SSO configuration, 2FA, and access policies.', icon: '🛡️', color: 'from-cyan-500/15 to-cyan-900/10', border: 'border-cyan-500/20' },
          ].map((card) => (
            <div key={card.title} className={`p-6 rounded-2xl bg-gradient-to-b ${card.color} border ${card.border} hover:scale-[1.02] transition-all cursor-pointer`}>
              <div className="text-3xl mb-3">{card.icon}</div>
              <h3 className="text-lg font-semibold mb-1">{card.title}</h3>
              <p className="text-sm text-gray-400">{card.desc}</p>
            </div>
          ))}
        </div>
      </main>
    </div>
  );
}
