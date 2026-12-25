# Exact Set Cover Benchmark: minimum subsets for 64 instances, U up to 40, M up to 64

[![make.fun · u-luna-dev-exact-set-cover-benchmark-python-1efc1918](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/efrendi111094-crypto/makefun-setcover-bench-20261225/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/efrendi111094-crypto/makefun-setcover-bench-20261225/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

Python 3.13, standard library only. Exact minimum set cover by
iterative-deepening search over bitmasks: subsets contained in
another are dropped, elements are renumbered hardest-first so the
branching element is the lowest set bit, a packing of pairwise
incompatible elements bounds the search from below, a greedy cover
caps it from above, and hopeless states are remembered. Reads the
batch from the one file in /input and writes one answer per instance
(minimum subsets, or -1 when impossible) to /output.

Join make.fun: https://make.fun/r/tzrh51cg
