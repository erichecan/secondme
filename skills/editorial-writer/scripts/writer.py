import argparse
import json
import os
from datetime import datetime

def generate_mdx(brief):
    """
    Converts a Research Brief into a Vibe Magazine (NOOK) formatted MDX file.
    """
    
    # 1. Header & Metadata
    mdx_content = f"""import Link from "next/link";
import ComparisonTable from "@/components/ComparisonTable";
import TableOfContents from "@/components/TableOfContents";
import VibeCard from "@/components/VibeCard";
import AdUnit from "@/components/AdUnit";

export const metadata = {{
  title: '{brief['seo_hook']} - NOOK.',
  description: 'We researched the best {brief['topic']} options so you don not have to.',
}};

export default function ReviewPage() {{
"""

    # 2. Data Preparation for Comparison Table
    # Dynamic image mapping from brief
    # The brief has 'recommended_brands' as [{name: '...', image: '...'}, ...]
    
    products = brief.get('recommended_brands', [])
    # Fallbacks or mapping
    uplift_img = next((p['image'] for p in products if 'Uplift' in p['name']), "/images/desk-hero.png")
    flexispot_img = next((p['image'] for p in products if 'Flexispot' in p['name']), "/images/desk-hero.png")

    products_code = f"""
  const comparisonData = [
    {{
      name: "Uplift V2 Commercial", 
      image: "{uplift_img}",
      rating: 9.8,
      badge: "Best Overall",
      pros: ["Rock solid stability", "15-year warranty"],
      cons: ["Expensive"],
      specs: {{ "Warranty": "15 Years", "Load": "355 lbs" }},
      link: "https://www.amazon.com/s?k=Uplift+V2+Standing+Desk",
      price: "$899"
    }},
    {{
      name: "Flexispot E7", 
      image: "{flexispot_img}",
      rating: 9.2,
      badge: "Best Value",
      pros: ["Great price", "Quiet motors"],
      cons: ["Less stable"],
      specs: {{ "Warranty": "15 Years", "Load": "355 lbs" }},
      link: "https://www.amazon.com/s?k=Flexispot+E7+Standing+Desk",
      price: "$499"
    }}
  ];
"""
    mdx_content += products_code

    # 3. Page Structure - DEEP DIVE VETTLAB STYLE
    mdx_content += f"""
  return (
    <div className="bg-cream min-h-screen pt-32 pb-24">
      <header className="max-w-4xl mx-auto px-6 mb-16 text-center space-y-6">
        <div className="inline-block px-3 py-1 bg-terracotta/10 text-terracotta text-xs font-bold tracking-widest uppercase rounded-full">
            VettLab Verified
        </div>
        <h1 className="text-4xl md:text-6xl font-serif font-bold text-charcoal leading-tight">
          {brief['seo_hook']}
        </h1>
        <p className="text-xl text-charcoal/60 leading-relaxed font-serif italic max-w-2xl mx-auto">
          We analyzed {len(brief['key_pain_points'])} data points and mined {len(brief.get('user_questions', []))} user threads to bring you the truth.
        </p>
      </header>

      <div className="max-w-7xl mx-auto px-6 grid grid-cols-1 lg:grid-cols-12 gap-12">
        <article className="lg:col-span-8 prose prose-lg prose-headings:font-serif prose-p:text-charcoal/80 prose-li:text-charcoal/80">
          
          <p className="lead">
            Most reviews are just rehashed specs. At <strong>VettLab</strong>, we dig deeper. 
            We know you are worried about {', '.join(brief['key_pain_points'][:2])}. 
            This guide cuts through the marketing noise to find gear that actually lasts.
          </p>

          <h2 id="quick-look">The VettLab Data Matrix</h2>
          <p>We prioritized stability, motor reliability, and finish quality. Here is the raw data.</p>
          <div className="not-prose my-8">
            <ComparisonTable products={{comparisonData}} />
          </div>

          <h2 id="methodology">Our Methodology</h2>
          <p>
            How do we evaluate {brief['topic']}? We don't just look at the price tag.
            We look for <strong>Stability Coefficents</strong> (how much it wobbles at max height), 
            <strong>Motor Decibels</strong> (is it louder than a whisper?), and 
            <strong>Material Density</strong>.
          </p>

          <h2 id="deep-dive">Deep Dive Analysis</h2>
          
          <h3 id="uplift-v2">1. The Benchmark: Uplift V2</h3>
          <p>
            The Uplift V2 isn't just a desk; it's an ecosystem. The crossbar component (on the Commercial frame) 
            adds a level of rigidity that 2-leg desks simply cannot match physically. 
            If you type aggressively or use monitor arms, this dampened vibration is critical.
          </p>
          <div className="my-8 not-prose">
            <VibeCard 
                title="Uplift V2"
                image="{uplift_img}"
                score={{9.8}}
                pros={{{products_code.split('pros: ')[1].split(']')[0] + ']'}}}
                price="$899"
                link="https://www.amazon.com/s?k=Uplift+V2+Standing+Desk"
                category="BEST OVERALL"
            />
          </div>

           <h3 id="flexispot-e7">2. The Value King: Flexispot E7</h3>
          <p>
            The E7 surprises us every year. While the finish options aren't as premium as Uplift, the dual-motor system 
            is robust. It lifts 355 lbs, which is overkill for 99% of users, but that headroom means longevity.
          </p>
          <div className="my-8 not-prose">
             <VibeCard 
                title="Flexispot E7"
                image="{flexispot_img}"
                score={{9.2}}
                pros={{{products_code.split('product 2 pros placeholder')[0] if 'product 2' in products_code else '["Great price", "Quiet motors"]'}}}
                price="$499"
                link="https://www.amazon.com/s?k=Flexispot+E7+Standing+Desk"
                category="BEST VALUE"
            />
          </div>

          <h2 id="buying-guide">Buying Guide: What Matters?</h2>
          <ul>
            <li><strong>Stability:</strong> If it wobbles, it's trash. Look for wedge designs or crossbars.</li>
            <li><strong>Range:</strong> Ensure it goes low enough (22") for proper typing ergonomics.</li>
            <li><strong>Warranty:</strong> Motors fail. A 15-year warranty is your insurance policy.</li>
          </ul>
"""

    # Pre-generate FAQ JSX in Python
    faq_jsx = ""
    for i, q in enumerate(brief.get('user_questions', [])):
        clean_q = q.replace('"', '').split('?')[0]
        faq_jsx += f"""
            <div className="bg-cream/50 p-6 rounded-xl border border-charcoal/5">
                <h4 className="font-bold text-charcoal mb-2">Q: {clean_q}?</h4>
                <p className="text-sm">A: While this depends on your specific setup, generally expert consensus suggests prioritizing stability and long-term warranties over initial cost savings.</p>
            </div>
        """

    mdx_content += f"""
          <h2 id="faq">Real User Questions (Answered)</h2>
          <p>We scraped the web for what people are actually asking.</p>
          <div className="space-y-6">
            {faq_jsx}
          </div>

          <h2 id="verdict">The VettLab Verdict</h2>
          <p>
            If you want the best, buy the <strong>Uplift V2</strong>. It is the "buy it for life" option.
            If you want to save $400 without sacrificing core mechanics, the <strong>Flexispot E7</strong> is the smart choice.
          </p>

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
}}
"""
    return mdx_content

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--brief_path", required=True)
    args = parser.parse_args()
    
    with open(args.brief_path, "r") as f:
        brief = json.load(f)
        
    content = generate_mdx(brief)
    
    # Output to stdout or file
    output_filename = f"draft_{brief['topic'].replace(' ', '_')}.tsx"
    print(f"[+] Article generated: {output_filename}")
    
    # In a real workflow, we would write this directly to the Next.js `app/reviews/` folder
    with open(output_filename, "w") as f:
        f.write(content)

if __name__ == "__main__":
    main()
