import { getJson } from "./client";

export type Recommendation = {
  movie_id: number;
  title: string;
  genres: string;
  semantic_sim: number;
  final_score: number;
};

export function fetchRecommendations(movieId: number) {
  return getJson<Recommendation[]>("/api/recommendations", { movie_id: movieId });
}