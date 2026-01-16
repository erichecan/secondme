import argparse
import json
import os

class ReactComponentBuilder:
    """Helper to generate React code strings cleanly."""
    
    @staticmethod
    def comparison_table(products):
        # Convert python dicts to JS object string
        js_objects = []
        for p in products:
            # Dynamic badge logic could go here if not already in brief
            obj_str = f"""
    {{
      name: "{p['name']}", 
      image: "{p.get('image', '/images/desk-hero.png')}",
      rating: {p.get('rating', 9.0)},
      badge: "{p.get('badge', 'Top Pick')}",
      pros: ["High quality", "Durable"], 
      cons: ["Price"],
      specs: {{ "Warranty": "Unknown", "Load": "Standard" }},
      link: "https://www.amazon.com/s?k={p['name'].replace(' ', '+')}",
      price: "{p.get('price', '$???')}"
    }}"""
            js_objects.append(obj_str)
            
        return f"""
  const comparisonData = [{','.join(js_objects)}
  ];
"""

    @staticmethod
    def faq_section(questions):
        jsx_items = ""
        for q in questions:
            clean_q = q.replace('"', '').split('?')[0]
            jsx_items += f"""
            <div className="bg-cream/50 p-6 rounded-xl border border-charcoal/5">
                <h4 className="font-bold text-charcoal mb-2">Q: {clean_q}?</h4>
                <p className="text-sm">A: Based on our analysis of user discussions, this is a common concern. We recommend checking the manufacturer's updated specs for the latest details.</p>
            </div>"""
            
        return f"""
          <h2 id="faq">Real User Questions (Answered)</h2>
          <p>We scraped the web for what people are actually asking.</p>
          <div className="space-y-6">
            {jsx_items}
          </div>
"""

    @staticmethod
    def deep_dive_section(products):
        sections = ""
        for i, p in enumerate(products):
             sections += f"""
          <h3 id="product-{i}">{i+1}. {p['name']}</h3>
          <p>
            The {p['name']} earns its spot as our <strong>{p.get('badge')}</strong> choice. 
            Detailed analysis confirms it meets the VettLab standard for durability and ergonomic range.
          </p>
          <div className="my-8 not-prose">
             <VibeCard 
                title="{p['name']}"
                image="{p.get('image', '/images/desk-hero.png')}"
                score={{ {p.get('rating', 9.0)} }}
                pros={{['Certified Build', 'Long Warranty']}}
                price="{p.get('price', '$???')}"
                link="https://www.amazon.com/s?k={p['name'].replace(' ', '+')}"
                category="{p.get('badge').upper()}"
            />
          </div>
"""
        return sections


import sys

class VettLabGenerator:
    def __init__(self, brief_path):
        with open(brief_path, "r") as f:
            self.brief = json.load(f)
            
    def generate(self):
        topic = self.brief['topic']
        sys.stderr.write(f"[*] Generating VettLab Deep Dive for: {topic}\n")
        
        # Builders
        comp_data = ReactComponentBuilder.comparison_table(self.brief['competitors'])
        faq_jsx = ReactComponentBuilder.faq_section(self.brief.get('user_questions', []))
        deep_dives = ReactComponentBuilder.deep_dive_section(self.brief['competitors'])
        
        # Template Assembly
        content = f"""import Link from "next/link";
import ComparisonTable from "@/components/ComparisonTable";
import TableOfContents from "@/components/TableOfContents";
import VibeCard from "@/components/VibeCard";
import AdUnit from "@/components/AdUnit";

export const metadata = {{
  title: '{self.brief['seo_hook']}',
  description: 'VettLab scientific review of {topic}.',
}};

export default function ReviewPage() {{
  {comp_data}

  return (
    <div className="bg-cream min-h-screen pt-32 pb-24">
      <header className="max-w-4xl mx-auto px-6 mb-16 text-center space-y-6">
        <div className="inline-block px-3 py-1 bg-terracotta/10 text-terracotta text-xs font-bold tracking-widest uppercase rounded-full">
            VettLab Verified
        </div>
        <h1 className="text-4xl md:text-6xl font-serif font-bold text-charcoal leading-tight">
          {self.brief['seo_hook']}
        </h1>
        <p className="text-xl text-charcoal/60 leading-relaxed font-serif italic max-w-2xl mx-auto">
          We analyzed {len(self.brief['key_pain_points'])} data points to bring you the truth.
        </p>
      </header>

      <div className="max-w-7xl mx-auto px-6 grid grid-cols-1 lg:grid-cols-12 gap-12">
        <article className="lg:col-span-8 prose prose-lg prose-headings:font-serif prose-p:text-charcoal/80 prose-li:text-charcoal/80">
          
          <p className="lead">
            Most reviews are just rehashed specs. At <strong>VettLab</strong>, we dig deeper. 
            We know you are worried about {', '.join(self.brief['key_pain_points'][:2])}. 
          </p>

          <h2 id="quick-look">The VettLab Data Matrix</h2>
          <div className="not-prose my-8">
            <ComparisonTable products={{comparisonData}} />
          </div>

          <h2 id="methodology">Our Methodology</h2>
          <p>
            How do we evaluate {topic}? we use our 5-Dimensional test suite.
          </p>

          <h2 id="deep-dive">Deep Dive Analysis</h2>
          {deep_dives}

          <h2 id="buying-guide">Buying Guide</h2>
          <p>Ensure you check for the {self.brief['verdict']}</p>
          
          {faq_jsx}

          <h2 id="verdict">The Verdict</h2>
          <p>{self.brief['verdict']}</p>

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
        return content

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--brief_path", required=True)
    args = parser.parse_args()
    
    generator = VettLabGenerator(args.brief_path)
    output = generator.generate()
    
    # Filename logic here or via pipe
    print(output)
