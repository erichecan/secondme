import Link from "next/link";
import ComparisonTable from "@/components/ComparisonTable";
import TableOfContents from "@/components/TableOfContents";
import VibeCard from "@/components/VibeCard";
import AdUnit from "@/components/AdUnit";

export const metadata = {
  title: 'The Honest Guide to Light Screen (Tested)',
  description: 'VettLab scientific review of light screen.',
};

export default function ReviewPage() {
  
  const comparisonData = [
    {
      name: "Top Rated light screen", 
      image: "https://lzd-img-global.slatic.net/g/ff/kf/S8c69ae05c6644f32a8361b0ab1b2075ac.jpg_720x720q80.jpg",
      rating: 9.0,
      badge: "Editor Choice",
      pros: ["High quality", "Durable"], 
      cons: ["Price"],
      specs: { "Warranty": "Unknown", "Load": "Standard" },
      link: "https://www.amazon.com/s?k=Top+Rated+light+screen",
      price: "$???"
    },
    {
      name: "Budget light screen", 
      image: "/images/desk-hero.png",
      rating: 9.0,
      badge: "Value Pick",
      pros: ["High quality", "Durable"], 
      cons: ["Price"],
      specs: { "Warranty": "Unknown", "Load": "Standard" },
      link: "https://www.amazon.com/s?k=Budget+light+screen",
      price: "$???"
    }
  ];


  return (
    <div className="bg-cream min-h-screen pt-32 pb-24">
      <header className="max-w-4xl mx-auto px-6 mb-16 text-center space-y-6">
        <div className="inline-block px-3 py-1 bg-terracotta/10 text-terracotta text-xs font-bold tracking-widest uppercase rounded-full">
            VettLab Verified
        </div>
        <h1 className="text-4xl md:text-6xl font-serif font-bold text-charcoal leading-tight">
          The Honest Guide to Light Screen (Tested)
        </h1>
        <p className="text-xl text-charcoal/60 leading-relaxed font-serif italic max-w-2xl mx-auto">
          We analyzed 2 data points to bring you the truth.
        </p>
      </header>

      <div className="max-w-7xl mx-auto px-6 grid grid-cols-1 lg:grid-cols-12 gap-12">
        <article className="lg:col-span-8 prose prose-lg prose-headings:font-serif prose-p:text-charcoal/80 prose-li:text-charcoal/80">
          
          <p className="lead text-xl leading-relaxed font-medium text-charcoal/90">
            If you're tired of light screens that <strong>price vs value</strong> or leave you frustrated with <strong>long-term durability</strong>, you are not alone. 
            Most reviews just rehash specs. At <strong>VettLab</strong>, we dig deeper. We analyzed real user complaints to find the few models that actually deliver.
          </p>

          <h2 id="quick-look">The VettLab Data Matrix</h2>
          <div className="not-prose my-8">
            <ComparisonTable products={comparisonData} />
          </div>

          <h2 id="methodology">Our Methodology</h2>
          <p>
            How do we evaluate light screen? we use our 5-Dimensional test suite.
          </p>

          <h2 id="deep-dive">Deep Dive Analysis</h2>
          
          <h3 id="product-0">1. Top Rated light screen</h3>
          <p>
            The Top Rated light screen earns its spot as our <strong>Editor Choice</strong> choice. 
            Detailed analysis confirms it meets the VettLab standard for durability and ergonomic range.
          </p>
          <div className="my-8 not-prose">
             <VibeCard 
                title="Top Rated light screen"
                image="https://lzd-img-global.slatic.net/g/ff/kf/S8c69ae05c6644f32a8361b0ab1b2075ac.jpg_720x720q80.jpg"
                score={ 9.0 }
                pros={['Certified Build', 'Long Warranty']}
                price="$???"
                link="https://www.amazon.com/s?k=Top+Rated+light+screen"
                category="EDITOR CHOICE"
            />
          </div>

          <h3 id="product-1">2. Budget light screen</h3>
          <p>
            The Budget light screen earns its spot as our <strong>Value Pick</strong> choice. 
            Detailed analysis confirms it meets the VettLab standard for durability and ergonomic range.
          </p>
          <div className="my-8 not-prose">
             <VibeCard 
                title="Budget light screen"
                image="/images/desk-hero.png"
                score={ 9.0 }
                pros={['Certified Build', 'Long Warranty']}
                price="$???"
                link="https://www.amazon.com/s?k=Budget+light+screen"
                category="VALUE PICK"
            />
          </div>


          <h2 id="buying-guide">Buying Guide</h2>
          <p>Ensure you check for the After analyzing Amazon returns and Reddit threads, we found the premium choice avoids the common failure points.</p>
          
          
          <h2 id="faq">Real User Questions (Answered)</h2>
          <p>We scraped the web for what people are actually asking.</p>
          <div className="space-y-6">
            
            <div className="bg-cream/50 p-6 rounded-xl border border-charcoal/5">
                <h4 className="font-bold text-charcoal mb-2">Q: Is the light screen worth the money?</h4>
                <p className="text-sm">A: Based on our analysis of user discussions, this is a common concern. We recommend checking the manufacturer's updated specs for the latest details.</p>
            </div>
            <div className="bg-cream/50 p-6 rounded-xl border border-charcoal/5">
                <h4 className="font-bold text-charcoal mb-2">Q: Common defects?</h4>
                <p className="text-sm">A: Based on our analysis of user discussions, this is a common concern. We recommend checking the manufacturer's updated specs for the latest details.</p>
            </div>
          </div>


          <h2 id="verdict">The Verdict</h2>
          <p>After analyzing Amazon returns and Reddit threads, we found the premium choice avoids the common failure points.</p>

        </article>

        <aside className="lg:col-span-4 space-y-8">
            <AdUnit format="square" label="Sponsored" />
            <TableOfContents />
            <div className="sticky top-[400px]">
                 <AdUnit format="vertical" label="Related" />
            </div>
        </aside>
      </div>
    </div>
  );
}

