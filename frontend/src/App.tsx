import { useState } from "react";
import "./App.css";
import { MovieSearch } from "./components/MovieSearch/MovieSearch"
import { Recommendations } from "./components/Recommendations/Recommendations";
import { fetchRecommendations, type Recommendation } from "./api/recommendations";
import type { MovieHit } from "./api/movies";

export default function App() {
  const [selectedTitle, setSelectedTitle] = useState<string>("");
  const [recommendations, setRecommendations] = useState<Recommendation[]>([]);
  const [isLoading, setIsLoading] = useState(false);

  async function onSelectMovie(movie: MovieHit) {
    setIsLoading(true);
    try {
      setSelectedTitle(movie.title);
      const results = await fetchRecommendations(movie.movie_id);
      setRecommendations(results);
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <div className="AppPage">
      <div className="AppCenter">
        <a href={"/"}>
          <img src="/favicon.png" alt="Hermes logo" className="AppLogo"/>
          <h1 className="AppTitle">Hermes Movie Recommender</h1>
        </a>
        <MovieSearch onSelectMovie={onSelectMovie} />
        {isLoading ? <div className="AppLoading">Loading…</div> : null}
        <Recommendations recommendations={recommendations} searchTitle={selectedTitle}/>
      </div>
    </div>
  );
}
