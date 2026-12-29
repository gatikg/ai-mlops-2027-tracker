# The Climb

A study game: 12 levels, 164 lessons, 7 projects and 2 exams between 1 January and 30 September 2027, plus a radar of 12 new things in 2027, 12 bonus lessons and a set of skill certificates.

**Play it:** https://gatikg.github.io/ai-mlops-2027-tracker/quest/

| File | What it holds |
|---|---|
| `plan/plan.json` | The locked levels, exams, bosses and small builds |
| `plan/slots-2027.json` | One slot per level for new 2027 topics. Monthly updates fill these, never the levels |
| `plan/events.json` | Hackathons and competitions, with deadlines in Indian time |
| `plan/event-rules.json` | How to choose, and which project an event can count towards |
| `plan/coverage.json` | What employers and exams ask for, matched to topics |
| `lessons/` | One lesson per topic (`01.md` to `12.md`), the 2027 radar (`N.md`), bonus lessons (`X.md`) and outside sources (`sources.json`) |
| `library/` | The reading pages, interview questions and starter code |
| `template.html` | The site's design and behaviour |

## Change something

```sh
pip install markdown playwright
python quest-source/build.py   # writes quest/index.html, and stops if a link or topic is broken
python quest-source/test.py    # needs Chrome. Set CHROME to its path if it isn't found
```

Don't edit `quest/index.html` by hand. The next build overwrites it.

Progress is stored in your browser. Nothing is sent anywhere.
