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


def rank_candidates(seed: SeedProfile, candidates: list[CandidateFeatures]) -> list[tuple[CandidateFeatures, float]]:
    scored = []

    for c in candidates:
        if not passes_parity(seed, c):
            continue
        if c.genre_overlap_ratio < MIN_WEIGHTED_SEED_OVERLAP:
            continue

        score = compute_score(c, OVERLAP_WEIGHT, EXTRA_WEIGHT)
        scored.append((c, score))

    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:TOP_K]
