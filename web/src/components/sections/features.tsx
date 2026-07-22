import {
  MessageSquare,
  Bot,
  Code2,
  FileText,
  ImageIcon,
  Mic,
} from "lucide-react";

const features = [
  {
    title: "AI Chat",
    description: "Chat with multiple AI models in one workspace.",
    icon: MessageSquare,
  },
  {
    title: "AI Agents",
    description: "Automate research, coding and business tasks.",
    icon: Bot,
  },
  {
    title: "Code Assistant",
    description: "Generate, debug and explain code.",
    icon: Code2,
  },
  {
    title: "PDF Chat",
    description: "Upload PDFs and ask questions.",
    icon: FileText,
  },
  {
    title: "Image Generation",
    description: "Create professional AI images.",
    icon: ImageIcon,
  },
  {
    title: "Voice AI",
    description: "Speak naturally with AI.",
    icon: Mic,
  },
];

export default function Features() {
  return (
    <section className="py-28 px-6">
      <div className="max-w-7xl mx-auto">
        <div className="text-center mb-16">
          <h2 className="text-4xl md:text-5xl font-bold">
            Everything you need in one
            <span className="bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">
              
              AI workspace
            </span>
          </h2>
          <p className="mt-4 text-gray-400 text-lg max-w-2xl mx-auto">
            Powerful AI tools designed for developers, students, creators and businesses.
          </p>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {features.map((feature) => {
            const Icon = feature.icon;

            return (
              <div
                key={feature.title}
                className="group p-6 rounded-3xl bg-white/5 border border-white/10 backdrop-blur-xl hover:border-blue-400/40 hover:bg-white/10 transition-all duration-300 hover:-translate-y-2"
              >
                <div className="w-14 h-14 rounded-2xl bg-gradient-to-br from-blue-500 to-purple-600 flex items-center justify-center mb-6 group-hover:scale-110 transition-transform">
                  <Icon className="w-7 h-7 text-white" />
                </div>

                <h3 className="text-2xl font-semibold mb-3">{feature.title}</h3>
                <p className="text-gray-400 leading-relaxed">
                  {feature.description}
                </p>
              </div>
            );
          })}
        </div>
      </div>
    </section>
  );
}
