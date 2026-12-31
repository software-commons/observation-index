# Which group had the larger share of yes answers?

Imagine asking two groups of ten people, “Did you run the checks this week?”
Four of five respondents in A said yes. Seven of ten respondents in B said
yes. A leads **among the people who answered**. What could happen if everyone
answered?

This is a **synthetic, unqualified** exercise. The people and counts are
invented. Run the commands from the repository root with Python 3.12.
The [model](model.py) uses only the standard library.

## Change who answered

Each group takes three counts in order — eligible people, people who
answered, and people who said yes. The first three counts describe A.
The next three describe B.

```sh
python -B -m research.response_example.model 10 5 4 10 10 7
python -B -m research.response_example.model 10 10 8 10 10 7
python -B -m research.response_example.model 3 2 1 2 2 1
```

Read `<`, `=` and `>` as “A lower”, “tie” and “A higher”. The first
result compares reported fractions. The second lists every order that
could occur if the missing answers were filled in.

| Run | Among answers | Possible shares in A | Possible shares in B | Possible orders |
| --- | --- | --- | --- | --- |
| Five missing in A | 4/5 > 7/10 | 4/10 through 9/10 in tenths | 7/10 | Lower, tie or higher |
| All answered | 8/10 > 7/10 | 8/10 | 7/10 | Higher only |
| Equal reported fractions | 1/2 = 1/2 | 1/3 or 2/3 | 1/2 | Lower or higher |

In the first run, three more yes answers would tie B. Four or five would
put A ahead. In the second run, A's reported fraction stays at 4/5 but
there are no missing answers left to reverse the order.

In the third run, a tie would require one and a half people in A to say
yes. Even though the bounds overlap, a tie is impossible. With group
sizes `m` and `n`, a shared fraction in lowest terms must have a
denominator dividing both. The model checks whether the overlap contains
a multiple of `1 / gcd(m, n)` using exact fractions.

## Distinguish zero, missing and unreported

```sh
python -B -m research.response_example.model 10 8 0 10 0 na
python -B -m research.response_example.model 10 8 0 10 8 na
```

A recorded **zero** among eight answers leaves two people who could still
say yes. Its bounds are 0 through 1/5. In the first run nobody in B answered.
In the second, eight answered but the yes count is unavailable. Both leave
the observed share unknown and allow any whole count from zero through ten.
Use `na` when nobody answered or when the yes count is unavailable.

For `y` known yes answers, `r` responses and `n` eligible people, the
observed share is `y/r`. The smallest possible share across everyone is
`y/n`. The largest is `(y + n - r)/n`. These endpoints describe possible
answers in this sample. They assign no probabilities or confidence level.

## Check the conditions first

```sh
python -B -m research.response_example.model 10 5 4 10 10 7 --start 13
python -B -m research.response_example.model 10 5 4 10 10 7 --start 0
python -B -m research.response_example.model 10 5 4 10 10 7 --days 6 --changed sampling --changed population
```

A covers days 7 through 13. B defaults to days 14 through 20. Starting
on day 13 causes an overlap. Starting on day 0 ends just before A begins.
The last run changes the duration, sampling and population. Any mismatch
withholds both orderings and leaves each group's arithmetic visible.
Use `--changed unknown` when a match is uncertain. Other flags include
`--changed item`, `--changed unit` and `--changed method`.

The defaults assume the same item, population definition, sampling plan,
unit and method, with separate groups and no constraints linking their
missing answers. Each eligible person has one opportunity to answer yes
or no. Exclude people who were ineligible for this question even if they
joined the wider survey. If eligibility or response totals are unavailable,
stop before calculating. For a multiple choice item allowing several picks,
summing selections may count a person several times. This exercise accepts
only one binary outcome per person.

Supply 1 to 1,000,000 eligible people per group. Use whole counts within
their denominators. B starts on a whole day between −1,000,000 and 1,000,000
and lasts 1 to 1,000,000 whole days. The exercise draws no population,
causal or comparable series conclusion. A real series requires
[peer evidence and review](../../ADOPTION.md#external-scope).

## Check the calculation

With the [pinned reader](../../ADOPTION.md#records-and-replay) on
`PYTHONPATH`, run `python -B -m unittest discover -s tests -v`. The
[tests](../../tests/test_response_example.py) enumerate complete yes/no
answers for samples of one through five people and check all 4,900 ordered
pairs of reports. They also check count and date boundaries against the
separate [count](../../fixtures/attribute-count/knowledge.json) and
[window](../../fixtures/comparable-series/knowledge.json) fixtures. Those
fixtures use their own subjects and provide no survey evidence.
