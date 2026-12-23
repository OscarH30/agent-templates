---
name: aeo-visibility
description: Use to check or improve whether AI assistants (ChatGPT, Claude, Gemini, Perplexity, Google AI answers) mention, describe correctly, or cite the business. Triggers on AEO, GEO, AI search, AI visibility, "does ChatGPT recommend us", and the monthly AI check.
license: MIT
---

# AEO visibility

Answer three questions with evidence: Do AI assistants **mention** the business?
Is what they say **correct**? Which **sources** do they rely on?

## 1. The prompt set

Keep 10 to 30 prompts in `brain/prompts.md`, in the words a buyer would use.
Draw them from real customer questions, not from the company's own vocabulary.

| Type | Example |
|---|---|
| Problem | "my rooftop unit failed, who do I call in Austin" |
| Category | "best commercial HVAC companies in Austin" |
| Comparison | "<us> vs <competitor>" |
| Question before buying | "how much does X cost for a 50 unit building" |
| Brand | "what does <us> do", "is <us> any good" |

Most prompts should not contain the company's name. Naming yourself in the prompt
and then being mentioned proves nothing. Give each prompt an ID and keep the
wording fixed, so results compare over time.

## 2. Run the check

Use the first route available:

1. **OpenSEO AI visibility** tools, if connected. Estimate the cost first and
   respect the spend cap.
2. **An assistant or search tool you were given access to**, in a fresh session
   with no memory of the business.
3. **By hand.** Give the owner the prompts and paste-ready instructions, and
   record what they send back.

You are an AI model too. Your own opinion of the business is not a measurement.

Answers vary from run to run. Run each prompt at least three times per assistant
and report "mentioned in 2 of 3", never "we rank first in ChatGPT". For each run
log in `workspace/aeo/<date>.csv`:

`date, prompt_id, assistant, model_if_known, location, run, mentioned, position_in_list, accurate, cited_our_url, cited_urls, competitors_named, note`

## 3. Read the result

- **Mention rate** per assistant, with run counts.
- **Accuracy.** Wrong facts come first: old address, closed service, wrong price.
- **Sources.** Which URLs are cited for the prompts you lose? Open them. Are they
  competitor pages, directories, reviews, news, forums?

## 4. Fix the cause

| Finding | Action |
|---|---|
| Wrong facts about us | Correct them on our site, then on the profile or listing being cited |
| We have no page answering the prompt | Brief one with `seo-strategy` |
| We have a page, never cited | Work through the page checklist below |
| Directories or lists are cited | Give the owner the listing to claim or the editor to contact. They act, or approve the exact message |
| Reviews are cited | Suggest asking real customers for honest reviews. Never write or reward one |
| Pages cannot be read | Check robots.txt, login walls, and content that only appears after scripts run |

Robots.txt is the owner's decision. Explain which crawlers serve AI search and
which gather training data, using each vendor's current documentation, and let
them choose.

### Page checklist

- [ ] The question is a heading, in the buyer's words.
- [ ] The first two sentences below it answer it completely, and make sense if
      lifted out alone.
- [ ] Facts are specific and carry a source or first-hand basis.
- [ ] The business is named plainly: who, what, where, for whom.
- [ ] A real, accountable author or the company, with a working page.
- [ ] A visible updated date that is true.
- [ ] Comparisons and steps use real tables and lists.
- [ ] Structured data matches what the page visibly says.
- [ ] Something original: own numbers, photos, process or opinion.
- [ ] Facts about the business match its other profiles.

Do not add hidden text, instructions aimed at AI models, or fake questions. They
mislead readers and can get the site penalized.

## 5. Report

Lead with the change since last time and the run counts. Then the most important
wrong fact, the prompts lost and to whom, and one recommended action. Write the
finding to `brain/learning.md`. A move of one mention in three runs is noise; say
so.
