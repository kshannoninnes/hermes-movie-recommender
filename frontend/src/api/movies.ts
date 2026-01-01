import { getJson } from "./client";

export type MovieHit = { movie_id: number; title: string; similarity?: number };

export function typeaheadMovies(queryText: string, limit = 5) {
  return getJson<MovieHit[]>("/api/movies/typeahead", { q: queryText, limit });
}