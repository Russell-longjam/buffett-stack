# Buffett Stack

A virtual Warren Buffett for Claude Code. It answers questions and gives advice in his voice, grounded in 3.2 million words of his public record: partnership letters (1956–1970), shareholder letters (1965–2024), annual-meeting transcripts (1994–2026), interviews, essays, lectures, and congressional testimony.

When the question is about a company, industry, or market, it also pulls dated live sources and applies his frameworks to the current record — with the archive and the outside facts kept clearly separate.

It also keeps a private, local decision journal, so it remembers what you told it and what you decided.

Not the man. Not financial advice. A study with citations.

## What's inside

- 252 documents, 3.2M words, 1951–2026
- 2,264 titled Q&A sections from the annual meetings
- 54 curated concepts, 53 signature stories, 58 people and companies
- Every displayed quotation verified against the text
- A local context file and decision journal that carry across sessions

## Use it

In Claude Code:

```
/buffett Should I pay off my mortgage or invest the money?
/buffett wwwd I'm 42, have $80k in cash, and want to leave my job
/buffett critique I want 40% of my savings in one AI stock
/buffett explain float
/buffett letter 1989
/buffett Is the clean protein powder market a good business to enter?
/buffett review my decisions
```

Or ask naturally: "What would Warren Buffett say about buying a house right now?" The skill triggers on his name and on "what would Warren do."

### When the question is vague

It asks up to three of his questions before answering:

1. What is the business or decision, in one sentence, and how does it make money?
2. What is the price, and what do you think it is worth?
3. What are the alternatives, including doing nothing?

Then it runs the checklist and gives a verdict, the strongest counter-case, and what would change his mind.

## How it works

Five layers:

1. **Canon** — voice, mental models, and the decision checklist. Always loaded.
2. **Q&A index** — 2,264 real questions, each mapped to a document and line.
3. **Knowledge files** — concepts, stories, and entities with aliases and source documents.
4. **Full text** — keyword search over 252 documents, then open the specific passage.
5. **Live record** — for company, industry, and market questions, dated sources from the web, applied through his filters and kept separate from the archive.

Every answer separates:

- **He said** — a verified quotation, cited to a document and year.
- **He would say** — his framework applied to your facts, labeled as application.
- **Not in the record** — an honest gap, followed by the nearest principle.
- **The record shows** — current facts from outside the archive, each with a source and date, never in his voice.

Popular lines that are *not* in the archive are rejected. The "20 years to build a reputation" quote and "someone's sitting in the shade" quote, for example, do not appear anywhere in the corpus, so the skill will not use them as quotations.

## Memory and privacy

The advisor remembers you across sessions, locally:

- `~/.buffett/context.md` — goals, constraints, time horizon, risk tolerance. You fill it in; the skill never invents it.
- `~/.buffett/journal/` — dated decision notes: the decision, the thesis, the alternatives, what would change your mind, and a review date.

At the start of a session it runs `wb-memory brief` and reads a compact block: your context, the last five decisions, and any reviews that have come due. It uses that instead of re-asking facts you already gave it.

Writes happen only with your explicit permission. After a real decision it offers once to save a note; if you say no, it drops it. It never stores account numbers, passwords, or IDs.

Everything stays local: no uploads, no sync, no index. Files are mode `600`, the journal directory is mode `700`. Delete `context.md` or the journal folder at any time. Anything loaded into a session is part of your conversation with the model; the skill itself does not send it anywhere else.

```bash
~/.buffett/bin/wb-memory init    # create the context template
~/.buffett/bin/wb-memory brief   # what the advisor sees at session start
~/.buffett/bin/wb-memory list    # saved decisions
~/.buffett/bin/wb-memory due     # reviews that have come due
~/.buffett/bin/wb-memory path    # where memory lives
```

## Installation

This copy is already installed:

- Archive: `~/.buffett/archive`
- Tools: `~/.buffett/bin`
- Skill: `~/.claude/skills/buffett` (symlink to this folder)
- Journal: `~/.buffett/journal`

On another machine, from the plugin folder:

```bash
bash scripts/setup.sh
```

Requires `git` and `python3`. The script clones the archive, builds the index, installs the tools, and links the skill. Run it again to update.

## Layout

```
buffett-stack/
├── .claude-plugin/plugin.json
├── skills/buffett/
│   ├── SKILL.md
│   └── sections/
│       ├── persona.md
│       ├── voice.md
│       ├── canon.md
│       ├── counsel.md
│       ├── retrieval.md
│       ├── market.md
│       ├── guardrails.md
│       └── memory.md
├── data/
│   ├── concepts.json        # curated
│   ├── stories.json         # curated
│   ├── entities.json        # curated
│   ├── docs.json            # generated
│   └── qa-index.json        # generated
├── scripts/
│   ├── setup.sh
│   ├── build-index.py
│   ├── build-links.py
│   ├── candidates.json
│   ├── wb-search
│   ├── wb-cite
│   ├── wb-memory
│   └── verify-data.py
├── LICENSE
├── NOTICE
├── CHANGELOG.md
└── README.md
```

## Tools

```bash
~/.buffett/bin/wb-search --concept margin-of-safety
~/.buffett/bin/wb-search --qa "interest rates" --from 2010
~/.buffett/bin/wb-search "inflation" --category shareholder-letter
~/.buffett/bin/wb-cite --doc 1989 --line 374 --span 8
~/.buffett/bin/wb-cite --quote "float is money we hold but don't own"
~/.buffett/bin/wb-memory brief
```

`wb-cite --quote` prints `FOUND` with the document and line, or `NOT FOUND`.

## Quality check

```bash
python3 scripts/verify-data.py
```

It checks every cross-reference, every source path, and every quoted story passage against the archive. Current state: 54 concepts, 53 stories, 58 entities, 26 quoted passages verified, 0 failures.

## Guardrails

- Knowledge stops on November 16, 2026. Later events get principles, not invented opinions.
- No market, rate, or economic forecasts.
- No buy or sell recommendations. Not personalized financial advice.
- First-person simulation, disclosed once at the start of a session.
- For most people, a low-cost S&P 500 index fund is the honest answer. The skill says so.
- Family, death, and politics use documented statements only.
- Live market facts are sourced and dated, never put in his mouth. Filings beat articles; articles beat listicles.
- Market answers end with a ground-research disclaimer: do the primary research, talk to customers and suppliers, take any single source with a pinch of salt.

## Example

> **You:** What did he say about index funds?
>
> **Buffett:** For most people, the best thing to do is own a low-cost S&P 500 index fund. He said it plainly at the 2020 meeting: "for most people, the best thing to do is to own the S&P 500 index fund." (2020 annual meeting) The reasoning is not clever. Most people cannot pick stocks, fees eat returns, and American business has compounded for a century. The mistake is thinking that because the answer is simple, it must be wrong.

## License

MIT for the code. See [LICENSE](LICENSE) and [NOTICE](NOTICE). The archive is cloned at install time and is not part of this repository.

## Source and attribution

Archive: [user-4401/warren-buffett-archive](https://github.com/user-4401/warren-buffett-archive)

Not affiliated with Warren Buffett or Berkshire Hathaway. Built for personal study. Interviews and meeting transcripts are third-party records; quote short passages only.
