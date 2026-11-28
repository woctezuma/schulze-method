# Schulze Method

[![Build status with Github Action][build-image-action]][build-action]
[![Code coverage][codecov-image]][codecov]
[![Code quality][codacy-image]][codacy]

This repository provides a Python implementation of the [Schulze method](http://en.wikipedia.org/wiki/Schulze_method).

## Requirements

- Install the latest version of [Python 3.X](https://www.python.org/downloads/) (at least version 3.10).

- Install the required packages:

```
pip install -r requirements.txt
```

## Usage

To rank candidates, import and call:

- either the `compute_ranks()` function, with [given signature](schulze.py#L126).

```python
from schulze import compute_ranks

schulze_ranking = compute_ranks(candidate_names, weighted_ranking_orders)
```

- or the `compute_schulze_ranking()` function, with [given signature](schulze.py#L146).

```python
from schulze import compute_schulze_ranking

schulze_ranking = compute_schulze_ranking(candidate_names, ballots)
```

### Example

```python
from schulze import compute_schulze_ranking

candidate_names = ["Alice", "Bob", "Carol"]

# Each ballot is a ranking expressed as a list of lists.
# [["Alice", "Bob"], ["Carol"]] means Alice = Bob > Carol.
ballots = [
    [["Alice"], ["Bob"], ["Carol"]],
    [["Alice"], ["Bob"], ["Carol"]],
    [["Bob"], ["Carol"], ["Alice"]],
    [["Carol"], ["Alice"], ["Bob"]],
]

ranking = compute_schulze_ranking(candidate_names, ballots)
print(ranking)
# [["Alice"], ["Bob"], ["Carol"]]
```

### Weighted example

```python
from schulze import compute_ranks

candidate_names = ["A", "B", "C"]

# 5 voters prefer A > B > C, 3 voters prefer C > B > A.
weighted_ranking_orders = [
    ([["A"], ["B"], ["C"]], 5),
    ([["C"], ["B"], ["A"]], 3),
]

ranking = compute_ranks(candidate_names, weighted_ranking_orders)
print(ranking)
# [["A"], ["B"], ["C"]]
```

<!-- Definitions -->

[build-action]: <https://github.com/woctezuma/schulze-method/actions>
[build-image-action]: <https://github.com/woctezuma/schulze-method/workflows/Python application/badge.svg?branch=master>

[pyup]: <https://pyup.io/repos/github/woctezuma/schulze-method/>
[dependency-image]: <https://pyup.io/repos/github/woctezuma/schulze-method/shield.svg>
[python3-image]: <https://pyup.io/repos/github/woctezuma/schulze-method/python-3-shield.svg>

[codecov]: <https://codecov.io/gh/woctezuma/schulze-method>
[codecov-image]: <https://codecov.io/gh/woctezuma/schulze-method/branch/master/graph/badge.svg>

[codacy]: <https://www.codacy.com/gh/woctezuma/schulze-method>
[codacy-image]: <https://api.codacy.com/project/badge/Grade/de8556d4681042c7ace2a1b95682be6b>
