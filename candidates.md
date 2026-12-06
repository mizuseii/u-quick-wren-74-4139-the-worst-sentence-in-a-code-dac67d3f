# Candidates — "The Worst Sentence in a Code Review"

Judge criteria (most important first):
1. It must BE one single worst sentence someone would hear in a code review.
2. Funnier wins — laugh from recognition, not a strained joke.
3. Specific: names the concrete thing (diff, PR, variable name, test, release).
4. Sounds like something a person would really say across a desk, in one breath.
5. Fresh angle — NOT not-compiling / works-on-my-machine / someone else's tests.

## Ranked candidates

### 1. WINNER (82 chars)
> This pull request changes 4,000 lines and the description just says 'fixes stuff'.

Why it wins: the laugh is instant recognition — every developer has opened exactly
this PR. It is maximally specific (pull request, 4,000-line diff, description
field) while sounding like a verbatim sentence said across a desk in one breath.
The contrast between the enormous diff and the two-word description does the
comedy work with no setup and no strained joke. Fresh angle: nobody's stock
line is about the PR description.

### 2. (80 chars)
> I left 47 comments on this pull request, and 46 of them are just the word 'why'.

Very close second: specific (PR + comment count), natural, fresh. Loses to #1
only because the 47/46 number joke is slightly more "joke-shaped" — it reads a
touch more constructed than #1, which feels overheard rather than written.

### 3. (87 chars)
> Your tests all pass, which would be great news if any of them actually tested anything.

Sharp and specific (the test suite), and the twist lands. Loses ground on
freshness: it lives in the test-complaint neighbourhood the brief steers away
from, and it is a touch more of a crafted zinger than a sentence someone says
in one breath.

### 4. (74 chars)
> The variable is named data2, and I'm afraid to ask what happened to data1.

Funny, specific (a variable name), natural. Loses on weight: it is a wry
observation about one name, while #1 indicts the whole PR — the "worst
sentence" sting is smaller, and the laugh is a smile rather than a groan.

### 5. (90 chars)
> This variable is called temp_final_v2, and I need you to know that name is a cry for help.

Good recognition laugh and a concrete variable name, but "a cry for help" is
a slightly performed punchline — it sounds written, not said. #1 stays in a
plain spoken register throughout.

### 6. (100 chars)
> This is the third time I've reviewed this exact bug, and it's wearing a different variable name now.

Fresh angle (the recurring bug, renamed) and specific. Loses because the
metaphor ("wearing a different variable name") needs a half-beat to land,
so it is less of a one-breath desk sentence than #1.

## Winner
`This pull request changes 4,000 lines and the description just says 'fixes stuff'.`
