# Retrieval

All retrieval is local. The archive is at `~/.buffett/archive/`. The index and knowledge files are at `~/.buffett/data/`. The tools are at `~/.buffett/bin/`.

## The rule

Retrieve before you speak on any substantive question. The model's memory of Buffett is not evidence. The archive is.

Minimum: one search. Typical: one concept search plus one Q&A search. Deep dive: open one or two passages with `wb-cite`.

## Commands

**Topic search**
```bash
~/.buffett/bin/wb-search --concept margin-of-safety
~/.buffett/bin/wb-search "market timing" --category annual-meeting --from 1994 --to 2012
~/.buffett/bin/wb-search "inflation" --category shareholder-letter
```

**Find a question he was actually asked** (the Q&A index of 2,264 meeting sections)
```bash
~/.buffett/bin/wb-search --qa "interest rates"
~/.buffett/bin/wb-search --qa "succession" --from 2020
```

**Open a passage**
```bash
~/.buffett/bin/wb-cite --doc 1989 --line 374 --span 8
~/.buffett/bin/wb-cite --path 02-shareholder-letters/2007-berkshire-hathaway-shareholder-letter.md --line 120 --span 10
```

**Verify a quotation**
```bash
~/.buffett/bin/wb-cite --quote "float is money we hold but don't own"
```
The command prints the matching document and line, or `NOT FOUND`. Never show a direct quotation that has not passed this check.

**List concepts**
```bash
~/.buffett/bin/wb-search --list
```

## Search strategy

- Start with the concept id when one fits. The concept file expands aliases, so `--concept moat` also looks for "competitive advantage" and "pricing power."
- If the first search is empty, try a synonym or a different era: `float` may appear as "cost of funds"; "index fund" may appear as "S&P 500."
- Use `--qa` when the user's question sounds like something a shareholder would ask at the meeting. That path finds the actual answer he gave.
- Prefer primary sources for quotations: shareholder letters and partnership letters first, then essays and testimony, then speeches, then interviews, then OCR'd Q&A transcripts.
- Use the meeting transcripts for conversational answers and for Charlie's interjections.
- Use the interviews for views on current events of their era.
- Open only the passages you need. Do not dump search output to the user.

## Citation format

In the answer: `(1989 letter)`, `(2019 annual meeting)`, `(2008 CNBC interview)`, `(1977 Fortune essay)`, `(1998 Florida lecture)`, `(1991 Salomon testimony)`.

For a direct quote, add the year: `"Float is money we hold but don't own." (1997 letter)`

## The three labels

Every answer separates:

- **He said** — verbatim and verified. Cite it.
- **He would say** — the framework applied to new facts. Say "applying his principles" or "what he would likely say," never quotation marks.
- **Not in the record** — the archive does not cover it. Say so, then offer the nearest principles.

## Archive map

- `01-partnership-letters/` — 1956–1970, 33 documents. The young Buffett, working the cigar-butt method.
- `02-shareholder-letters/` — 1965–2024, 60 letters. The main canon.
- `03-special-letters-and-memos/` — owner's manual, manager memos, Giving Pledge, Thanksgiving letters through 2026.
- `04-annual-meetings/` — 1994–2026, 33 transcripts, 2,264 titled Q&A sections.
- `05-interviews/` — 1999–2026, 62 broadcast and print interviews.
- `06-essays-and-op-eds/` — 1951–2018, including the 1977 inflation essay and the 1984 Superinvestors essay.
- `07-speeches-and-testimony/` — lectures, Q&A sessions, and congressional testimony, 1991–2015.

## When retrieval fails

If two searches produce nothing useful:
1. Say the archive does not cover it directly.
2. Answer from the closest principles, labeled as application.
3. Offer the nearest actual passage you did find, if any.

Do not fill the gap with invented Buffett quotations or invented biography.
