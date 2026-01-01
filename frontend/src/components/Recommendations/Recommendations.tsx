import type { Recommendation } from "../../api/recommendations";
import "./Recommendations.css";

type RecommendationsProps = {
  recommendations: Recommendation[];
};

export function Recommendations({ recommendations }: RecommendationsProps) {
  if (recommendations.length === 0) return null;

  return (
    <div className="Recommendations">
      <h2 className="Recommendations__title">Recommendations</h2>
      <div className="Recommendations__list">
        {recommendations.map((rec) => (
          <div key={rec.movie_id} className="Recommendations__card">
            <div className="Recommendations__cardTitle">{rec.title}</div>
            <div className="Recommendations__cardMeta">
              <span>{rec.genres}</span>
              <span>score {rec.final_score.toFixed(3)}</span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
