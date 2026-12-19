"""Ranks candidates by the Schulze method.

For more information read http://en.wikipedia.org/wiki/Schulze_method.
"""

__authors__ = [
    "Michael G. Parker (http://omgitsmgp.com/)",
    "Woctezuma (https://github.com/woctezuma/)",
]

from collections import defaultdict


def _add_remaining_ranks(
    d: dict[tuple[str, str], int],
    candidate_name: str,
    remaining_ranks: list[list[str]],
    weight: int,
) -> None:
    for remaining_rank in remaining_ranks:
        for other_candidate_name in remaining_rank:
            d[candidate_name, other_candidate_name] += weight


def _add_ranks_to_d(
    d: dict[tuple[str, str], int],
    ranks: list[list[str]],
    weight: int,
) -> None:
    for i, rank in enumerate(ranks):
        remaining_ranks = ranks[i + 1 :]
        for candidate_name in rank:
            _add_remaining_ranks(d, candidate_name, remaining_ranks, weight)


def _compute_d(
    weighted_ranks: list[tuple[list[list[str]], int]],
) -> dict[tuple[str, str], int]:
    """Computes the d array in the Schulze method.

    d[V,W] is the number of voters who prefer candidate V over W.
    """
    d: dict[tuple[str, str], int] = defaultdict(int)
    for ranks, weight in weighted_ranks:
        _add_ranks_to_d(d, ranks, weight)
    return dict(d)


def _compute_p(
    d: dict[tuple[str, str], int],
    candidate_names: list[str],
) -> dict[tuple[str, str], int]:
    """Computes the p array in the Schulze method.

    p[V,W] is the strength of the strongest path from candidate V to W.
    """
    p: dict[tuple[str, str], int] = {}
    for candidate_name1 in candidate_names:
        for candidate_name2 in candidate_names:
            if candidate_name1 != candidate_name2:
                strength = d.get((candidate_name1, candidate_name2), 0)
                if strength > d.get((candidate_name2, candidate_name1), 0):
                    p[candidate_name1, candidate_name2] = strength

    for candidate_name1 in candidate_names:
        for candidate_name2 in candidate_names:
            if candidate_name1 != candidate_name2:
                for candidate_name3 in candidate_names:
                    if candidate_name3 not in (candidate_name1, candidate_name2):
                        curr_value = p.get((candidate_name2, candidate_name3), 0)
                        new_value = min(
                            p.get((candidate_name2, candidate_name1), 0),
                            p.get((candidate_name1, candidate_name3), 0),
                        )
                        if new_value > curr_value:
                            p[candidate_name2, candidate_name3] = new_value

    return p


def _rank_p(
    candidate_names: list[str],
    p: dict[tuple[str, str], int],
) -> list[list[str]]:
    """Ranks the candidates by p."""
    candidate_wins: dict[int, list[str]] = defaultdict(list)

    for candidate_name1 in candidate_names:
        num_wins = 0

        # Compute the number of wins this candidate has over all other candidates.
        for candidate_name2 in candidate_names:
            if candidate_name1 == candidate_name2:
                continue
            candidate1_score = p.get((candidate_name1, candidate_name2), 0)
            candidate2_score = p.get((candidate_name2, candidate_name1), 0)
            if candidate1_score > candidate2_score:
                num_wins += 1

        candidate_wins[num_wins].append(candidate_name1)

    sorted_wins = sorted(candidate_wins.keys(), reverse=True)
    return [candidate_wins[num_wins] for num_wins in sorted_wins]


def _validate_inputs(
    candidate_names: list[str],
    weighted_ranking_orders: list[tuple[list[list[str]], int]],
) -> None:
    if len(candidate_names) != len(set(candidate_names)):
        msg = "candidate_names contains duplicates"
        raise ValueError(msg)

    candidate_set = set(candidate_names)
    for ranks, weight in weighted_ranking_orders:
        if weight < 0:
            msg = f"weight must be non-negative, got {weight}"
            raise ValueError(msg)
        ballot_candidates: set[str] = set()
        for rank in ranks:
            for name in rank:
                if name not in candidate_set:
                    msg = f"ballot references unknown candidate: {name!r}"
                    raise ValueError(msg)
                if name in ballot_candidates:
                    msg = f"ballot contains duplicate candidate: {name!r}"
                    raise ValueError(msg)
                ballot_candidates.add(name)


def compute_ranks(
    candidate_names: list[str],
    weighted_ranking_orders: list[tuple[list[list[str]], int]],
) -> list[list[str]]:
    """Returns the Schulze ranking of candidates.

    See http://en.wikipedia.org/wiki/Schulze_method for details.

    Parameter candidate_names is a list which contains all the candidate names.

    Parameter weighted_ranking_orders is a list of pairs (ranking_order, weight), where:
    - ranking_order is a list of lists, which allows ties, e.g. [[a, b], [c], [d, e]] represents a = b > c > d = e.
    - weight is a numerical value, typically the number of voters who choose this ranking_order.
    """
    _validate_inputs(candidate_names, weighted_ranking_orders)
    d = _compute_d(weighted_ranking_orders)
    p = _compute_p(d, candidate_names)
    return _rank_p(candidate_names, p)


def compute_schulze_ranking(
    candidate_names: list[str],
    ballots: list[list[list[str]]],
) -> list[list[str]]:
    """Returns the Schulze ranking of candidates, in the case where each ballot is given equal weight.

    Parameter candidate_names is a list which contains all the candidate names.

    Parameter ballots is a list of ballots, where each ballot is actually a ranking order expressed as a list of lists,
    e.g. [[a, b], [c], [d, e]] represents a = b > c > d = e.
    """
    weighted_ranking_orders = [(ballot, 1) for ballot in ballots]
    return compute_ranks(candidate_names, weighted_ranking_orders)
