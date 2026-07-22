import Navbar from "@/components/layout/navbar";
import Hero from "@/components/sections/hero";
import Models from "@/components/sections/models";
import Features from "@/components/sections/features";
import Pricing from "@/components/sections/pricing";
import Footer from "@/components/sections/footer";

export default function Home() {
  return (
    <main>
      <Navbar />
      <Hero />
      <Models />
      <Features />
      <Pricing />
      <Footer />
    </main>
  );
}
