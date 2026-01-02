import { useEffect, useMemo, useRef, useState } from "react";
import { typeaheadMovies, type MovieHit } from "../../api/movies";
import { useDebounce } from "../../hooks/useDebounce";
import { splitByMatch } from "./highlight";
import "./MovieSearch.css";

type MovieSearchProps = {
  onSelectMovie: (movie: MovieHit) => void;
};

export function MovieSearch({ onSelectMovie }: MovieSearchProps) {
  const [queryText, setQueryText] = useState("");
  const debouncedQueryText = useDebounce(queryText, 80);

  const [suggestions, setSuggestions] = useState<MovieHit[]>([]);
  const [isFocused, setIsFocused] = useState(false);
  const [highlightedIndex, setHighlightedIndex] = useState(-1);

  const containerRef = useRef<HTMLDivElement | null>(null);

  const shouldSearch = useMemo(
    () => debouncedQueryText.trim().length >= 2,
    [debouncedQueryText]
  );

  const isDropdownOpen = isFocused && suggestions.length > 0;

  useEffect(() => {
    let isCancelled = false;

    async function loadSuggestions() {
      if (!shouldSearch) {
        setSuggestions([]);
        setHighlightedIndex(-1);
        return;
      }

      const results = await typeaheadMovies(debouncedQueryText.trim(), 5);
      if (isCancelled) return;
      if (debouncedQueryText.trim().length < 2) return;

      setSuggestions(results);
      setHighlightedIndex(results.length > 0 ? 0 : -1);
    }

    loadSuggestions();
    return () => {
      isCancelled = true;
    };
  }, [debouncedQueryText, shouldSearch]);

  function commitSelection(index: number) {
    const selectedMovie = suggestions[index];
    if (!selectedMovie) return;

    onSelectMovie(selectedMovie);
    setSuggestions([]);
    setHighlightedIndex(-1);
    setQueryText("");
    setIsFocused(false);
  }

  function onKeyDown(event: React.KeyboardEvent<HTMLInputElement>) {
    if (event.key === "Escape") {
      setIsFocused(false);
      return;
    }

    if (event.key === "ArrowDown") {
      event.preventDefault();
      setHighlightedIndex((currentIndex) =>
        Math.min(currentIndex + 1, suggestions.length - 1)
      );
      return;
    }

    if (event.key === "ArrowUp") {
      event.preventDefault();
      setHighlightedIndex((currentIndex) => Math.max(currentIndex - 1, 0));
      return;
    }

    if (event.key === "Enter") {
      event.preventDefault();
      if (highlightedIndex >= 0) commitSelection(highlightedIndex);
      return;
    }
  }

  return (
    <div className="MovieSearch" ref={containerRef}>
      <input
        className="MovieSearch__input"
        value={queryText}
        onChange={(event) => setQueryText(event.target.value)}
        onFocus={() => setIsFocused(true)}
        onBlur={() => setIsFocused(false)}
        onKeyDown={onKeyDown}
        placeholder="Search movies…"
        autoComplete="off"
        spellCheck={false}
      />

      <div className={`MovieSearch__dropdown ${isDropdownOpen ? "is-open" : ""}`}>
        {suggestions.map((movie, index) => {
          const releaseYear = movie.release_date
              ? new Date(movie.release_date).getFullYear()
              : null;

          return (
              <button
                  key={movie.movie_id}
                  type="button"
                  className={`MovieSearch__item ${index === highlightedIndex ? "is-active" : ""}`}
                  onMouseEnter={() => setHighlightedIndex(index)}
                  onMouseDown={(event) => {
                    event.preventDefault();
                    commitSelection(index);
                  }}
              >
                <span className="MovieSearch__itemTitle">
                  {splitByMatch(movie.title, queryText).map((part, partIndex) =>
                      part.isMatch ? (
                          <mark key={partIndex} className="MovieSearch__mark">
                            {part.text}
                          </mark>
                      ) : (
                          <span key={partIndex}>{part.text}</span>
                      )
                  )}

                  {releaseYear && (
                      <span className="MovieSearch__year"> ({releaseYear})</span>
                  )}
                </span>
              </button>
          );
        })}
      </div>
    </div>
  );
}
