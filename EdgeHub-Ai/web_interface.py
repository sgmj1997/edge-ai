
#!/usr/bin/env python3
"""
EDGEHUB AI™ Web Dashboard
Interactive web interface for viewing AI analysis and recommendations
"""

from flask import Flask, render_template, jsonify, request
import asyncio
import json
from datetime import datetime
import logging
from main import EdgeHubOrchestrator

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
orchestrator = None

@app.route('/')
def dashboard():
    """Main dashboard page"""
    return render_template('dashboard.html')

@app.route('/api/sports')
def get_available_sports():
    """Get list of available sports"""
    return jsonify({
        'sports': [
            {'id': 'nfl', 'name': 'NFL', 'emoji': '🏈'},
            {'id': 'nba', 'name': 'NBA', 'emoji': '🏀'},
            {'id': 'mlb', 'name': 'MLB', 'emoji': '⚾'},
            {'id': 'pga', 'name': 'PGA', 'emoji': '⛳'},
            {'id': 'cfb', 'name': 'CFB', 'emoji': '🏈'},
            {'id': 'wnba', 'name': 'WNBA', 'emoji': '🏀'}
        ]
    })

@app.route('/api/analyze/<sport>')
def analyze_sport(sport):
    """Analyze a specific sport"""
    try:
        # Run analysis asynchronously
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        # Initialize orchestrator if needed
        global orchestrator
        if not orchestrator:
            from main import EdgeHubAI, ComprehensiveSlateAnalyzer
            engine = EdgeHubAI()
            slate_analyzer = ComprehensiveSlateAnalyzer(engine)
            
            # Get analysis directly without telegram dependency
            from main import Sport
            sport_map = {
                "nfl": Sport.NFL,
                "nba": Sport.NBA, 
                "mlb": Sport.MLB,
                "pga": Sport.PGA,
                "cfb": Sport.CFB,
                "wnba": Sport.WNBA
            }
            
            sport_enum = sport_map.get(sport.lower())
            if sport_enum:
                analysis = loop.run_until_complete(slate_analyzer.analyze_complete_slate(sport_enum, "main"))
                formatted_analysis = format_analysis_for_user(analysis)
                
                return jsonify({
                    'success': True,
                    'data': formatted_analysis,
                    'timestamp': datetime.now().isoformat()
                })
        
        return jsonify({
            'success': False,
            'error': 'Sport not supported',
            'timestamp': datetime.now().isoformat()
        }), 400
        
    except Exception as e:
        logger.error(f"Analysis failed for {sport}: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

def format_analysis_for_user(analysis):
    """Format analysis in user-friendly way"""
    sport = analysis["sport"].upper()
    
    # Extract top recommendations
    top_plays = analysis["player_analysis"]["top_players"][:10]
    top_team_stacks = analysis["team_stacks"]["opportunities"][:5]
    top_lineups = analysis["optimal_lineups"][:5]
    prizepicks_plays = analysis["prizepicks_opportunities"]["top_opportunities"][:8]
    
    return {
        "sport": sport,
        "summary": {
            "total_players_analyzed": analysis["slate_overview"]["total_players"],
            "elite_plays_found": len([p for p in analysis["player_analysis"]["all_players"] if p["edge_score"] > 75]),
            "viable_team_stacks": analysis["team_stacks"]["viable_stacks"],
            "optimal_lineups_generated": len(analysis["optimal_lineups"]),
            "prizepicks_opportunities": len(analysis["prizepicks_opportunities"]["all_opportunities"])
        },
        "top_individual_plays": [
            {
                "name": p["name"],
                "team": p["team"], 
                "position": p["position"],
                "edge_score": p["edge_score"],
                "grade": p["grade"],
                "salary": p["salary"],
                "projection": p["projection"],
                "why_target": p["explanation"][:200] + "..." if len(p["explanation"]) > 200 else p["explanation"]
            } for p in top_plays
        ],
        "top_team_stacks": [
            {
                "team": stack["team"],
                "players": [f"{p['name']} ({p['position']})" for p in stack["players"]],
                "stack_score": stack["stack_score"],
                "avg_edge": stack["avg_edge_score"],
                "total_salary": stack["combined_salary"],
                "why_stack": stack["explanation"],
                "correlation_potential": stack.get("correlation_potential", 0.75)
            } for stack in top_team_stacks
        ],
        "optimal_dfs_lineups": [
            {
                "lineup_number": i+1,
                "total_salary": lineup.get("total_salary", 0),
                "projected_score": lineup.get("projected_score", 0),
                "players": lineup.get("players", {}),
                "explanation": lineup.get("explanation", "")
            } for i, lineup in enumerate(top_lineups) if lineup
        ],
        "prizepicks_opportunities": [
            {
                "player": opp["player"],
                "prop_type": opp["prop_type"],
                "line": opp["line"],
                "recommendation": opp["recommendation"],
                "edge_score": opp["edge_score"],
                "confidence": opp["confidence"],
                "reasoning": opp["reasoning"]
            } for opp in prizepicks_plays
        ]
    }

@app.route('/api/demo')
def demo_analysis():
    """Get demo analysis data"""
    return jsonify({
        'success': True,
        'data': get_demo_data(),
        'timestamp': datetime.now().isoformat()
    })

def get_demo_data():
    """Generate demo analysis data"""
    return {
        'sport': 'NFL',
        'summary': {
            'total_players_analyzed': 156,
            'elite_plays_found': 12,
            'viable_team_stacks': 8,
            'optimal_lineups_generated': 150,
            'prizepicks_opportunities': 24
        },
        'top_individual_plays': [
            {
                'name': 'Lamar Jackson',
                'team': 'BAL',
                'position': 'QB',
                'edge_score': 87.2,
                'grade': 'A+',
                'salary': 8500,
                'projection': 22.5,
                'why_target': 'Elite mobility in revenge spot vs weak pass rush. Strong prop fundamentals + favorable matchup.'
            },
            {
                'name': 'Derrick Henry',
                'team': 'BAL',
                'position': 'RB',
                'edge_score': 82.8,
                'grade': 'A+',
                'salary': 7200,
                'projection': 18.8,
                'why_target': 'Volume spike + game script favor rushing attempts. Salary too low for projected workload.'
            },
            {
                'name': 'Tyreek Hill',
                'team': 'MIA',
                'position': 'WR',
                'edge_score': 79.4,
                'grade': 'A',
                'salary': 8200,
                'projection': 20.8,
                'why_target': 'Weather-proof dome game. Target share increase with Waddle questionable.'
            },
            {
                'name': 'Mark Andrews',
                'team': 'BAL',
                'position': 'TE',
                'edge_score': 76.1,
                'grade': 'A',
                'salary': 5800,
                'projection': 14.2,
                'why_target': 'Red zone correlation with Jackson. Salary discount despite elite target share.'
            },
            {
                'name': 'Josh Allen',
                'team': 'BUF',
                'position': 'QB',
                'edge_score': 74.6,
                'grade': 'A',
                'salary': 8200,
                'projection': 21.8,
                'why_target': 'Dual-threat upside in potential shootout. Lower ownership expected.'
            }
        ],
        'top_team_stacks': [
            {
                'team': 'BAL',
                'players': ['Lamar Jackson (QB)', 'Derrick Henry (RB)', 'Mark Andrews (TE)'],
                'stack_score': 87.5,
                'avg_edge': 82.0,
                'total_salary': 21500,
                'why_stack': 'QB-pass catcher correlation maximizes upside in high-total game'
            },
            {
                'team': 'MIA',
                'players': ['Tua Tagovailoa (QB)', 'Tyreek Hill (WR)', 'Jaylen Waddle (WR)'],
                'stack_score': 78.3,
                'avg_edge': 75.8,
                'total_salary': 22400,
                'why_stack': 'Speed kills in dome environment with game script upside'
            },
            {
                'team': 'BUF',
                'players': ['Josh Allen (QB)', 'Stefon Diggs (WR)', 'Dawson Knox (TE)'],
                'stack_score': 76.9,
                'avg_edge': 73.4,
                'total_salary': 20200,
                'why_stack': 'Contrarian leverage in potential road upset scenario'
            }
        ],
        'optimal_dfs_lineups': [
            {
                'lineup_number': 1,
                'total_salary': 49800,
                'projected_score': 156.8,
                'players': {
                    'QB': 'Lamar Jackson ($8,500)',
                    'RB1': 'Derrick Henry ($7,200)',
                    'RB2': 'James Cook ($6,600)',
                    'WR1': 'Tyreek Hill ($8,200)',
                    'WR2': 'Stefon Diggs ($7,400)',
                    'WR3': 'Zay Flowers ($6,000)',
                    'TE': 'Mark Andrews ($5,800)',
                    'DST': 'Ravens DST ($2,500)'
                },
                'explanation': 'Optimal correlation with elite floor/ceiling combination'
            }
        ],
        'prizepicks_opportunities': [
            {
                'player': 'Lamar Jackson',
                'prop_type': 'rushing_yards',
                'line': 55.5,
                'recommendation': 'OVER',
                'edge_score': 87.2,
                'confidence': 85,
                'reasoning': 'Elite mobility in revenge spot with weak opposing run defense'
            },
            {
                'player': 'Derrick Henry',
                'prop_type': 'rushing_yards',
                'line': 95.5,
                'recommendation': 'OVER',
                'edge_score': 82.8,
                'confidence': 82,
                'reasoning': 'Volume spike expected with game script favoring ground game'
            },
            {
                'player': 'Tyreek Hill',
                'prop_type': 'receiving_yards',
                'line': 90.5,
                'recommendation': 'OVER',
                'edge_score': 79.4,
                'confidence': 78,
                'reasoning': 'Target share increase with teammate injury concern'
            },
            {
                'player': 'Mark Andrews',
                'prop_type': 'receptions',
                'line': 4.5,
                'recommendation': 'OVER',
                'edge_score': 76.1,
                'confidence': 76,
                'reasoning': 'Red zone correlation and increased target share in key matchup'
            }
        ]
    }

if __name__ == '__main__':
    print("🚀 Starting EDGEHUB AI™ Web Dashboard...")
    print("🌐 Dashboard will be available at: http://0.0.0.0:5000")
    print("📊 Features: Live analysis, player grades, optimal lineups, PrizePicks")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
