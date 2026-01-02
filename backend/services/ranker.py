from db import SeedProfile, CandidateFeatures

TOP_K = 10
MIN_WEIGHTED_SEED_OVERLAP = 0.10
OVERLAP_WEIGHT = 0.15
EXTRA_WEIGHT = 0.60


def passes_parity(seed: SeedProfile, candidate: CandidateFeatures) -> bool:
    return (
        seed.is_family == candidate.is_family
        and seed.is_comedy == candidate.is_comedy
        and seed.is_documentary == candidate.is_documentary
        and seed.is_animation == candidate.is_animation
    )


def compute_score(candidate: CandidateFeatures, overlap_weight: float, extra_weight: float) -> float:
    return (
        candidate.semantic_sim
        + overlap_weight * candidate.genre_overlap_ratio
        - extra_weight * candidate.extra_prevalence_sum
    )


def rank_candidates(
    seed: SeedProfile,
    candidates: list[CandidateFeatures],
    top_k: int = TOP_K,
    min_weighted_seed_overlap: float = MIN_WEIGHTED_SEED_OVERLAP,
    overlap_weight: float = OVERLAP_WEIGHT,
    extra_weight: float = EXTRA_WEIGHT,
) -> list[tuple[CandidateFeatures, float]]:
    if top_k <= 0:
        return []

    scored: list[tuple[CandidateFeatures, float]] = []

    for candidate in candidates:
        if not passes_parity(seed, candidate):
            continue
        if candidate.genre_overlap_ratio < min_weighted_seed_overlap:
            continue

        score = compute_score(candidate, overlap_weight, extra_weight)
        scored.append((candidate, score))

    scored.sort(key=lambda pair: pair[1], reverse=True)
    return scored[:top_k]
