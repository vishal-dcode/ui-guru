# Change requests: one correction, the whole site

After the first version, every change the user asks for (or makes in the code) says something about
taste. "Make these cards less round" is about one section, and usually about every card on the site.
Find out which, show the other places, ask, and only then change them.

**Read the reason → change it here → audit the site → ask → apply → remember.**

## 1. Is there a rule in it?

| The user | Treat it as |
|---|---|
| Changes a look: colour, radius, type, spacing, shadow, icon style, motion | A rule. Audit |
| Changes how something works: icon instead of text button, drag instead of arrows, where an error shows | A rule. Audit |
| Renames a thing, changes the tone, a price or a fact that appears in several places | A rule. Audit |
| Edits one sentence, swaps one photo, fixes one bug, adds or removes a section | One-off. Do it, no audit, no question |
| Says "everywhere", "all the buttons" | Already confirmed for the **certain** places. List what you changed, ask only about the rest |
| Says "only here" | One-off. Log it as an exception |

The user edited files themselves: read their diff (`git diff`, or compare with what you wrote), treat
the edit as the request, and never write over it.

## 2. Work out why

Write one sentence: **what changed, and the reason behind it.** The reason decides where else to look.

| Request | Weak reading | The reason | So look at |
|---|---|---|---|
| "Make this green" on a paid badge | green is the new accent | done states should read as done | every paid, saved, completed state, not the buttons |
| "These cards are too round" | 12px on `.plan` | the product should feel more precise | cards, inputs, dialogs, image frames |
| "Use an icon here" on Prev / Next | icon on this button | familiar actions do not need words | steppers, close, refresh, row actions |
| "Too much text" on the hero | cut this paragraph | people scan here | every section intro |

Use the user's own words when they gave a reason. If two readings lead to different places, offer both
in the question below. Do not ask a separate "why".

## 3. Change the asked place first

Do exactly what was asked, at that place, now. Keep it **local** for the moment: editing a token or a
shared component would change the rest of the site before anyone agreed. If the thing is shared by
nature (the header, the one button component), run `project_map.py <root> --impact <file>` and name
the screens it reaches.

## 4. Audit the site

```bash
python <skill>/scripts/project_map.py <root> --where "--accent"              # a token
python <skill>/scripts/project_map.py <root> --where "#1b7f4b"               # a colour, any notation
python <skill>/scripts/project_map.py <root> --where 12px --prop border-radius
python <skill>/scripts/project_map.py <root> --where .plan                   # a class, and rules built like it
python <skill>/scripts/project_map.py <root> --where "rounded-xl border p-6" # Tailwind class lists
python <skill>/scripts/project_map.py <root> --where PlanCard                # a component
python <skill>/scripts/project_map.py <root> --where "Get started"           # words on the page
```

Search for the **old** value: that is what is still out there. Then look at the screenshots of every
screen for the same thing built differently. The script finds matching code; only looking finds
matching meaning.

Sort what you find:
- **Certain:** the same thing with the same meaning.
- **Likely:** almost the same value, or another part that plays the same role.
- **Unsure:** the same value with another meaning (a green chart line is not a paid badge). Leave it out
  unless the user picks it.

A match in the code is not yet a match in meaning: move a "certain" line from the script down when the
reason in section 2 does not cover it. Nothing else found: say so in one line and stop.

## 5. Ask once

Show the rule, the places by screen (about eight lines, not code), and one question. Use the question
tool if there is one; otherwise print it and stop.

> Done: the plan cards on Pricing are now 6px instead of 16px. I read it as "sharper, more precise".
> The same rounding is in other places:
> - **Home:** 3 feature cards, the product frame
> - **Dashboard:** 4 stat tiles, the invite dialog
> - **Not sure:** the search field (12px)
>
> **Do you want the same change there too?**
> 1. Yes, all of them
> 2. Yes, except the ones you are not sure about
> 3. No, only Pricing

- Ask every time there is a rule and another place, **also in "Select best on its own" mode.** That mode
  covers the first build; this is the user's own correction.
- Several changes in one message: one list, one question.
- Say when the change costs something ("the pale green text would drop to 2.9:1, so I would use the
  darker one"). The user's taste wins over the style file; readable contrast and keyboard access stay.
- No one can answer (a scheduled or automated run): keep the local change, list the rest in the report.

## 6. Apply what was confirmed

1. Tokens first, then shared components, then single places. Move the local change from section 3 into
   the token, and delete the override.
2. Only the confirmed places. Anything new you notice on the way goes in the report.
3. Run the same `--where` search again: what is left is what the user chose to keep.
4. Arm and run the check (`check.py --start <page>`), then shoot every screen you touched and look.
   A change that looked right on one card can break a small one.

## 7. Remember it

Add one entry to `.ui-guru/decisions.md`. Read that file at the start of every later task on the
project, and before building a new screen: the next page follows these without being told.

```
## 2026-03-14: Cards use a 6px radius
Why: sharper, more precise (user, about the pricing cards)
Where: --r-lg; cards, tiles, dialogs, product frame
Not: the search field stays at 12px
```

- A "no" is a decision too: log the exception, and do not ask about it again.
- A later request that contradicts an entry replaces it. Say so in one line: "this changes the 6px rule
  from March".
- Product decisions only. No names, emails or other personal details.

## 8. Report

Three lines: the rule, the screens that changed, what was left alone. Then the check result.
