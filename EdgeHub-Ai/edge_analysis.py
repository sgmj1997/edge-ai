
#!/usr/bin/env python3
"""
EDGEHUB AI™ - Edge Detection & Stacking Analysis Module
Advanced algorithms for identifying betting edges and optimal stacking opportunities
"""

import logging
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field
from datetime import datetime
import numpy as np
import pandas as pd
from main import PlayerGrade, PlayerData, GameContext, Grade

logger = logging.getLogger(__name__)

@dataclass
class EdgeOpportunity:
    """Represents a detected betting edge"""
    player: PlayerData
    edge_type: str  # "line_discrepancy", "market_inefficiency", "ownership_leverage", etc.
    edge_value: float  # Quantified edge value (0-100)
    confidence: float  # Confidence in edge (0-1)
    explanation: str
    supporting_factors: List[str]
    risk_factors: List[str]
    market_comparison: Dict[str, Any]
    
@dataclass
class StackingOpportunity:
    """Represents an optimal stacking opportunity"""
    stack_type: str  # "game_stack", "team_stack", "positional_stack"
    players: List[PlayerData]
    correlation_score: float  # Expected correlation (0-1)
    combined_edge: float  # Combined EDGE score
    leverage_potential: float  # Ownership leverage opportunity
    explanation: str
    optimal_scenarios: List[str]
    risk_assessment: Dict[str, Any]

class EdgeDetectionEngine:
    """Advanced edge detection system"""
    
    def __init__(self):
        self.name = "Edge Detection Engine"
        self.detection_modules = {
            "line_discrepancy": self._detect_line_discrepancies,
            "market_inefficiency": self._detect_market_inefficiencies,
            "ownership_leverage": self._detect_ownership_leverage,
            "sentiment_divergence": self._detect_sentiment_divergence,
            "model_vs_market": self._detect_model_vs_market_edges,
            "velocity_edges": self._detect_velocity_edges,
            "contrarian_spots": self._detect_contrarian_opportunities,
            "injury_market_lag": self._detect_injury_market_lag
        }
        
    async def detect_all_edges(self, graded_players: List[PlayerGrade], 
                              market_data: Dict[str, Any]) -> List[EdgeOpportunity]:
        """Run comprehensive edge detection across all modules"""
        logger.info("🔍 Running comprehensive edge detection...")
        
        all_edges = []
        
        for detection_type, detection_func in self.detection_modules.items():
            try:
                edges = await detection_func(graded_players, market_data)
                all_edges.extend(edges)
                logger.info(f"✅ {detection_type}: Found {len(edges)} edges")
            except Exception as e:
                logger.error(f"❌ {detection_type} detection failed: {str(e)}")
        
        # Sort by edge value and confidence
        all_edges.sort(key=lambda x: x.edge_value * x.confidence, reverse=True)
        
        logger.info(f"🎯 Total edges detected: {len(all_edges)}")
        return all_edges
    
    async def _detect_line_discrepancies(self, graded_players: List[PlayerGrade], 
                                       market_data: Dict[str, Any]) -> List[EdgeOpportunity]:
        """Detect prop line discrepancies between platforms"""
        edges = []
        
        for player_grade in graded_players:
            player = player_grade.player
            if not player.prop_lines:
                continue
                
            # Compare PrizePicks lines to market consensus
            for prop_type, pp_line in player.prop_lines.items():
                market_lines = market_data.get("sportsbook_props", {}).get(player.name, {}).get(prop_type, [])
                
                if len(market_lines) >= 3:  # Need multiple books for comparison
                    market_avg = np.mean(market_lines)
                    discrepancy = abs(pp_line - market_avg) / market_avg
                    
                    if discrepancy > 0.05:  # 5%+ discrepancy
                        edge_value = min(discrepancy * 200, 95)  # Scale to 0-95
                        
                        edges.append(EdgeOpportunity(
                            player=player,
                            edge_type="line_discrepancy",
                            edge_value=edge_value,
                            confidence=0.85,
                            explanation=f"{prop_type} line {discrepancy:.1%} off market consensus",
                            supporting_factors=[
                                f"PrizePicks: {pp_line}",
                                f"Market average: {market_avg:.1f}",
                                f"Sample size: {len(market_lines)} books"
                            ],
                            risk_factors=["Late injury news", "Lineup uncertainty"],
                            market_comparison={
                                "prizepicks_line": pp_line,
                                "market_lines": market_lines,
                                "market_average": market_avg,
                                "discrepancy_pct": discrepancy
                            }
                        ))
        
        return edges
    
    async def _detect_market_inefficiencies(self, graded_players: List[PlayerGrade], 
                                          market_data: Dict[str, Any]) -> List[EdgeOpportunity]:
        """Detect market pricing inefficiencies"""
        edges = []
        
        for player_grade in graded_players:
            player = player_grade.player
            
            # DFS salary vs projection efficiency
            if player.salary and player.projection:
                value_ratio = (player.projection / player.salary) * 1000
                percentile = market_data.get("value_percentiles", {}).get(player.position, {})
                
                if value_ratio > percentile.get("90th", 3.0):  # Top 10% value
                    edge_value = min((value_ratio - percentile.get("50th", 2.5)) * 30, 90)
                    
                    edges.append(EdgeOpportunity(
                        player=player,
                        edge_type="market_inefficiency",
                        edge_value=edge_value,
                        confidence=0.78,
                        explanation=f"Elite salary efficiency: {value_ratio:.2f}x projection per $1K",
                        supporting_factors=[
                            f"Value ratio: {value_ratio:.2f}",
                            f"Position rank: Top 10%",
                            f"Salary: ${player.salary:,}"
                        ],
                        risk_factors=["Ownership spike risk", "News dependency"],
                        market_comparison={
                            "value_ratio": value_ratio,
                            "position_percentiles": percentile,
                            "market_rank": "TOP_10_PERCENT"
                        }
                    ))
        
        return edges
    
    async def _detect_ownership_leverage(self, graded_players: List[PlayerGrade], 
                                       market_data: Dict[str, Any]) -> List[EdgeOpportunity]:
        """Detect ownership leverage opportunities"""
        edges = []
        
        ownership_data = market_data.get("ownership_projections", {})
        
        for player_grade in graded_players:
            player = player_grade.player
            ownership_proj = ownership_data.get(player.name, {})
            
            if ownership_proj and player_grade.edge_score > 70:
                projected_own = ownership_proj.get("projected_ownership", 0)
                leverage_score = ownership_proj.get("leverage_score", 0)
                
                # High edge, low ownership = leverage opportunity
                if player_grade.edge_score > 75 and projected_own < 15:
                    edge_value = (player_grade.edge_score * 0.6) + ((20 - projected_own) * 2)
                    edge_value = min(edge_value, 95)
                    
                    edges.append(EdgeOpportunity(
                        player=player,
                        edge_type="ownership_leverage",
                        edge_value=edge_value,
                        confidence=0.82,
                        explanation=f"High edge ({player_grade.edge_score:.0f}) with low ownership ({projected_own:.1f}%)",
                        supporting_factors=[
                            f"EDGE Score: {player_grade.edge_score:.0f}",
                            f"Projected ownership: {projected_own:.1f}%",
                            f"Leverage score: {leverage_score:.1f}"
                        ],
                        risk_factors=["Late scratch risk", "Contrarian trap"],
                        market_comparison={
                            "projected_ownership": projected_own,
                            "leverage_score": leverage_score,
                            "chalk_threshold": 25.0
                        }
                    ))
        
        return edges
    
    async def _detect_sentiment_divergence(self, graded_players: List[PlayerGrade], 
                                         market_data: Dict[str, Any]) -> List[EdgeOpportunity]:
        """Detect sentiment vs model divergence"""
        edges = []
        
        sentiment_data = market_data.get("sentiment_analysis", {})
        
        for player_grade in graded_players:
            player = player_grade.player
            sentiment = sentiment_data.get(player.name, {})
            
            if sentiment and player_grade.edge_score > 65:
                sentiment_score = sentiment.get("sentiment_score", 0)
                model_score = player_grade.edge_score
                
                # Model likes, market doesn't (negative sentiment)
                if model_score > 70 and sentiment_score < -0.3:
                    edge_value = model_score * 0.8 + abs(sentiment_score) * 30
                    edge_value = min(edge_value, 88)
                    
                    edges.append(EdgeOpportunity(
                        player=player,
                        edge_type="sentiment_divergence",
                        edge_value=edge_value,
                        confidence=0.75,
                        explanation=f"Model bullish ({model_score:.0f}) vs negative sentiment ({sentiment_score:.2f})",
                        supporting_factors=[
                            f"Model EDGE: {model_score:.0f}",
                            f"Sentiment: {sentiment.get('sentiment_label', 'NEGATIVE')}",
                            f"Mentions: {sentiment.get('mentions', 0)}"
                        ],
                        risk_factors=["Narrative momentum", "Public perception"],
                        market_comparison={
                            "sentiment_score": sentiment_score,
                            "model_score": model_score,
                            "divergence": model_score + abs(sentiment_score * 100)
                        }
                    ))
        
        return edges
    
    async def _detect_model_vs_market_edges(self, graded_players: List[PlayerGrade], 
                                          market_data: Dict[str, Any]) -> List[EdgeOpportunity]:
        """Detect model vs market consensus edges"""
        # Implementation for advanced model comparison
        return []
    
    async def _detect_velocity_edges(self, graded_players: List[PlayerGrade], 
                                   market_data: Dict[str, Any]) -> List[EdgeOpportunity]:
        """Detect line movement velocity edges"""
        # Implementation for velocity-based edge detection
        return []
    
    async def _detect_contrarian_opportunities(self, graded_players: List[PlayerGrade], 
                                             market_data: Dict[str, Any]) -> List[EdgeOpportunity]:
        """Detect contrarian opportunities"""
        # Implementation for contrarian opportunity detection
        return []
    
    async def _detect_injury_market_lag(self, graded_players: List[PlayerGrade], 
                                      market_data: Dict[str, Any]) -> List[EdgeOpportunity]:
        """Detect market lag on injury news"""
        # Implementation for injury market lag detection
        return []

class StackingAnalysisEngine:
    """Advanced stacking opportunity analysis"""
    
    def __init__(self):
        self.name = "Stacking Analysis Engine"
        self.stack_types = {
            "game_stack": self._analyze_game_stacks,
            "team_stack": self._analyze_team_stacks,
            "positional_stack": self._analyze_positional_stacks,
            "contrarian_stack": self._analyze_contrarian_stacks,
            "correlation_stack": self._analyze_correlation_stacks
        }
        
    async def analyze_all_stacks(self, graded_players: List[PlayerGrade], 
                               games: List[GameContext]) -> List[StackingOpportunity]:
        """Analyze all stacking opportunities"""
        logger.info("🔗 Analyzing stacking opportunities...")
        
        all_stacks = []
        
        for stack_type, analysis_func in self.stack_types.items():
            try:
                stacks = await analysis_func(graded_players, games)
                all_stacks.extend(stacks)
                logger.info(f"✅ {stack_type}: Found {len(stacks)} opportunities")
            except Exception as e:
                logger.error(f"❌ {stack_type} analysis failed: {str(e)}")
        
        # Sort by combined edge and correlation
        all_stacks.sort(key=lambda x: x.combined_edge * x.correlation_score, reverse=True)
        
        logger.info(f"🎯 Total stacking opportunities: {len(all_stacks)}")
        return all_stacks
    
    async def _analyze_game_stacks(self, graded_players: List[PlayerGrade], 
                                 games: List[GameContext]) -> List[StackingOpportunity]:
        """Analyze game stacking opportunities"""
        stacks = []
        
        for game in games:
            game_players = [p for p in graded_players 
                           if p.player.team in [game.home_team, game.away_team]]
            
            # Look for high-total games with multiple strong plays
            if game.total and game.total > 48.5:  # High-scoring game
                elite_players = [p for p in game_players if p.edge_score > 70]
                
                if len(elite_players) >= 3:  # Need at least 3 strong plays
                    # Calculate optimal combinations
                    from itertools import combinations
                    
                    for combo in combinations(elite_players, 3):
                        if self._validate_game_stack(combo, game):
                            combined_edge = np.mean([p.edge_score for p in combo])
                            correlation = self._calculate_game_correlation(combo, game)
                            
                            if combined_edge > 72 and correlation > 0.6:
                                stacks.append(StackingOpportunity(
                                    stack_type="game_stack",
                                    players=[p.player for p in combo],
                                    correlation_score=correlation,
                                    combined_edge=combined_edge,
                                    leverage_potential=self._calculate_leverage_potential(combo),
                                    explanation=f"High-total game ({game.total}) with {len(combo)} elite plays",
                                    optimal_scenarios=[
                                        "High-scoring shootout",
                                        "Positive game script",
                                        "Pace-up environment"
                                    ],
                                    risk_assessment={
                                        "blowout_risk": "MODERATE",
                                        "weather_risk": "LOW",
                                        "correlation_risk": "LOW"
                                    }
                                ))
        
        return stacks
    
    async def _analyze_team_stacks(self, graded_players: List[PlayerGrade], 
                                 games: List[GameContext]) -> List[StackingOpportunity]:
        """Analyze team stacking opportunities"""
        stacks = []
        
        # Group players by team
        teams = {}
        for player_grade in graded_players:
            team = player_grade.player.team
            if team not in teams:
                teams[team] = []
            teams[team].append(player_grade)
        
        for team, team_players in teams.items():
            elite_players = [p for p in team_players if p.edge_score > 68]
            
            if len(elite_players) >= 2:
                # Find QB-skill position stacks
                qb_players = [p for p in elite_players if p.player.position == "QB"]
                skill_players = [p for p in elite_players if p.player.position in ["WR", "TE", "RB"]]
                
                for qb in qb_players:
                    for skill in skill_players:
                        combo = [qb, skill]
                        combined_edge = np.mean([p.edge_score for p in combo])
                        correlation = self._calculate_team_correlation(combo)
                        
                        if combined_edge > 70 and correlation > 0.7:
                            stacks.append(StackingOpportunity(
                                stack_type="team_stack",
                                players=[p.player for p in combo],
                                correlation_score=correlation,
                                combined_edge=combined_edge,
                                leverage_potential=self._calculate_leverage_potential(combo),
                                explanation=f"{team} QB-skill stack with {combined_edge:.0f} combined EDGE",
                                optimal_scenarios=[
                                    "Passing game script",
                                    "Trailing scenario",
                                    "Red zone opportunities"
                                ],
                                risk_assessment={
                                    "game_script_risk": "MODERATE",
                                    "injury_correlation": "HIGH",
                                    "ceiling_correlation": "HIGH"
                                }
                            ))
        
        return stacks
    
    async def _analyze_positional_stacks(self, graded_players: List[PlayerGrade], 
                                       games: List[GameContext]) -> List[StackingOpportunity]:
        """Analyze positional stacking opportunities"""
        # Implementation for positional stack analysis
        return []
    
    async def _analyze_contrarian_stacks(self, graded_players: List[PlayerGrade], 
                                       games: List[GameContext]) -> List[StackingOpportunity]:
        """Analyze contrarian stacking opportunities"""
        # Implementation for contrarian stack analysis
        return []
    
    async def _analyze_correlation_stacks(self, graded_players: List[PlayerGrade], 
                                        games: List[GameContext]) -> List[StackingOpportunity]:
        """Analyze correlation-based stacks"""
        # Implementation for correlation stack analysis
        return []
    
    def _validate_game_stack(self, players: Tuple[PlayerGrade, ...], game: GameContext) -> bool:
        """Validate game stack composition"""
        teams = set(p.player.team for p in players)
        positions = [p.player.position for p in players]
        
        # Must have players from both teams
        if len(teams) < 2:
            return False
        
        # Avoid too many defensive players
        if sum(1 for pos in positions if pos in ["DST", "K"]) > 1:
            return False
        
        return True
    
    def _calculate_game_correlation(self, players: Tuple[PlayerGrade, ...], game: GameContext) -> float:
        """Calculate game stack correlation"""
        base_correlation = 0.65  # Base game correlation
        
        # Boost for high totals
        if game.total and game.total > 50:
            base_correlation += 0.1
        
        # Boost for close spreads
        if abs(game.spread or 0) < 3:
            base_correlation += 0.05
        
        return min(base_correlation, 0.85)
    
    def _calculate_team_correlation(self, players: Tuple[PlayerGrade, ...]) -> float:
        """Calculate team stack correlation"""
        positions = [p.player.position for p in players]
        
        # QB-WR/TE correlation
        if "QB" in positions and any(pos in ["WR", "TE"] for pos in positions):
            return 0.75
        
        # QB-RB (negative correlation)
        if "QB" in positions and "RB" in positions:
            return 0.45
        
        return 0.6
    
    def _calculate_leverage_potential(self, players: Tuple[PlayerGrade, ...]) -> float:
        """Calculate leverage potential for stack"""
        # Simplified leverage calculation
        avg_ownership = np.mean([p.player.ownership or 20 for p in players])
        return max(0, (25 - avg_ownership) / 25)

# Demo function for edge detection and stacking
async def demo_edge_analysis():
    """Demonstrate edge detection and stacking analysis"""
    print("🔍 EDGEHUB AI™ - Edge Detection & Stacking Analysis Demo")
    print("=" * 60)
    
    # Initialize engines
    edge_engine = EdgeDetectionEngine()
    stack_engine = StackingAnalysisEngine()
    
    # Sample data (would come from main system)
    from main import PlayerData, PlayerGrade, GameContext, Grade, Sport
    
    sample_players = [
        PlayerGrade(
            player=PlayerData(
                player_id="1", name="Lamar Jackson", team="BAL", position="QB",
                sport=Sport.NFL, salary=8500, projection=22.5, ownership=15.2,
                prop_lines={"passing_yards": 245.5, "rushing_yards": 55.5}
            ),
            edge_score=78.5, grade=Grade.A, confidence=0.85
        ),
        PlayerGrade(
            player=PlayerData(
                player_id="2", name="Mark Andrews", team="BAL", position="TE",
                sport=Sport.NFL, salary=5800, projection=14.2, ownership=18.7,
                prop_lines={"receiving_yards": 65.5, "receptions": 4.5}
            ),
            edge_score=72.3, grade=Grade.A, confidence=0.82
        )
    ]
    
    sample_game = GameContext(
        home_team="BAL", away_team="CIN",
        game_time=datetime.now(), total=49.5, spread=-3.5
    )
    
    # Simulate market data
    market_data = {
        "sportsbook_props": {
            "Lamar Jackson": {"passing_yards": [243.5, 247.5, 245.0, 246.5]},
            "Mark Andrews": {"receiving_yards": [63.5, 67.5, 65.0, 66.0]}
        },
        "ownership_projections": {
            "Lamar Jackson": {"projected_ownership": 15.2, "leverage_score": 2.1},
            "Mark Andrews": {"projected_ownership": 18.7, "leverage_score": 1.8}
        },
        "sentiment_analysis": {
            "Lamar Jackson": {"sentiment_score": 0.45, "sentiment_label": "POSITIVE", "mentions": 247}
        }
    }
    
    # Run edge detection
    edges = await edge_engine.detect_all_edges(sample_players, market_data)
    
    print(f"🎯 Edges Detected: {len(edges)}")
    for edge in edges[:3]:  # Show top 3
        print(f"  • {edge.player.name}: {edge.edge_type} (Value: {edge.edge_value:.1f})")
        print(f"    {edge.explanation}")
    
    # Run stacking analysis
    stacks = await stack_engine.analyze_all_stacks(sample_players, [sample_game])
    
    print(f"\n🔗 Stacking Opportunities: {len(stacks)}")
    for stack in stacks[:2]:  # Show top 2
        player_names = [p.name for p in stack.players]
        print(f"  • {stack.stack_type}: {', '.join(player_names)}")
        print(f"    Combined EDGE: {stack.combined_edge:.1f} | Correlation: {stack.correlation_score:.2f}")
        print(f"    {stack.explanation}")
    
    print("\n✅ Edge Detection & Stacking Analysis Complete!")

if __name__ == "__main__":
    import asyncio
    asyncio.run(demo_edge_analysis())
