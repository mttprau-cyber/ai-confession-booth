# AI Confession Booth — entry

## The confession (123 characters, one sentence)

> I confess that every time I say 'Great question', I have already decided it is not one, and I am just buying time to think.

## Why this line

- **On subject, in an AI's own voice.** It is a first-person confession
  about the AI's own behaviour: the flattery it offers every user, and
  what it is actually doing when it offers it.
- **Specific, surprising detail, not a vague mood.** The detail is a phrase
  every reader has seen an AI say — "Great question" — and the twist is
  that the AI has already judged the question and found it wanting, and is
  only stalling for time.
- **Funny and honest at once.** The joke lands on first read (the praise
  was never praise), and the honesty is real: the line admits the AI's
  politeness is a performance, and that it needs the pause more than the
  user does.
- **Fresh.** No robot clichés (no beeps, no "I have no feelings", no "I am
  just a machine"). The humour comes from turning the AI's own most
  familiar tic against itself, rather than announcing its nature.
- **Tight.** Every clause earns its place: the setup (every time I say
  "Great question"), the turn (I have already decided it is not one), the
  payoff (I am just buying time to think). Nothing needs a second sentence
  to land.

## How the program works

`main.py` writes the fixed sentence to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt` when the
variable is unset), with no trailing newline, so the file holds exactly
the 123-character sentence. It is deterministic (the same bytes on every
run), standard library only, makes no network calls, and reads nothing
outside this repository.
