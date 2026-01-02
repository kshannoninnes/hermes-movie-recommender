import type { Recommendation } from "../../api/recommendations";
import "./Recommendations.css";

type RecommendationsProps = {
    recommendations: Recommendation[];
    searchTitle: string;
};

const TMDB_POSTER_BASE = "https://image.tmdb.org/t/p/w342";

function posterUrl(path: string | null | undefined): string {
    if (!path) return '/placeholder.png';
    return `${TMDB_POSTER_BASE}${path}`;
}

export function Recommendations({ recommendations, searchTitle }: RecommendationsProps) {
    if (recommendations.length === 0) return null;

    return (
        <div className="Recommendations">
            <h2 className="Recommendations__title">Recommendations for {searchTitle}</h2>

            <div className="Recommendations__list">
                {recommendations.map((rec) => {
                    return (
                        <div key={rec.movie_id} className="Recommendations__item">
                            <a href={`https://www.themoviedb.org/movie/${rec.movie_id}`} target="_blank" rel="noopener noreferrer">
                                <img
                                    className="Recommendations__poster"
                                    src={posterUrl(rec.poster_path)}
                                    alt={rec.title}
                                    loading="lazy"
                                />
                            </a>

                            <div className="Recommendations__title">
                                {rec.title}
                            </div>
                        </div>
                    );
                })}
            </div>
        </div>
    );
}