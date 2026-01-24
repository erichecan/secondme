
from strategy_analyzer import StrategyAnalyzer

company_data = {
    'name': 'One-Person Unicorn Inc.',
    'market_position': {
        'market_share': 10,
        'brand_strength': 60,
        'competitive_advantage': 85,
        'customer_loyalty': 50
    },
    'financial_health': {
        'revenue_growth': 80,
        'profitability': 90,
        'cash_flow': 40,
        'unit_economics': 85
    },
    'operational_excellence': {
        'efficiency': 90,
        'quality': 85,
        'scalability': 95,
        'innovation': 90
    },
    'organizational_capability': {
        'talent': 95,
        'culture': 100,
        'leadership': 85,
        'agility': 100
    },
    'growth_potential': {
        'market_size': 90,
        'expansion_opportunities': 80,
        'product_pipeline': 75,
        'partnerships': 40
    },
    'competitive_forces': {
        'rivalry': 60,
        'suppliers': 20,
        'buyers': 40,
        'substitutes': 50,
        'new_entrants': 80
    },
    'context': {
        'industry_disruption': True,
        'cash_available': 500000 
    },
    'timeline': 48,
    'swot': {
        'strengths': ['Agility', 'Low Cost Structure', 'Specific Knowledge', 'AI Leverage'],
        'weaknesses': ['Limited Resources', 'Key Person Risk', 'No Brand Awareness'],
        'opportunities': ['Vertical SaaS', 'Education-Led Growth', 'AI Agent Adoption'],
        'threats': ['Platform Risk', 'Copycats', 'Burnout']
    }
}

print(analyze_strategy(company_data))
