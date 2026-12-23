---
name: weekly-interview
description: Use to start the content week - find what happened in the owner's last seven days, send 6 to 10 specific questions to answer in one recording, and pick up the answer when it arrives. Triggers on "send me the questions", the weekly questions routine, and the check for a recording.
license: MIT
---

# Weekly interview

Everything the owner publishes starts here.

Week id: the ISO week the posts go out, such as `2026-W10`. Folder:
`workspace/weeks/<week>/`. State lives in `status.json`:

`questions_sent` → `interview_received` → `awaiting_approval` → `approved` →
`done`, or `expired` if no interview came.

## Send the questions

1. **Check.** If this week already has questions, do not send new ones. Mark an
   older unanswered week `expired`.
2. **Mine the week** with `content-research`, in three buckets: things built or
   fixed, conversations with customers and peers, and news worth an opinion.
3. **Write 6 to 10 questions.** Each one:
   - Names the specific thing. "On Thursday you showed the booking tool to a
     clinic. What broke first, and what did you change?" Never "what do you think
     about AI?"
   - Asks for a story, a number, a mistake, a disagreement or an opinion.
   - Has one line below it: *why I'm asking*, and what it could become.
   - Assumes nothing. If you only know something was planned, ask what happened.
   - Include one or two news questions, and end with "Anything else from this week
     you'd want to talk about?"
4. **Check them** in a fresh context if you can: is every premise supported, and
   is anything private or out of date?
5. **Send** the full questions in chat, not only a link, with this:

> Answer in one recording, 10 to 20 minutes. Skip any, add anything. If you can,
> film it: phone sideways or upright at eye level, face a window, mic close, quiet
> room. Say the question back in your answer so clips make sense alone. If you
> fumble, pause two seconds and say it again; I'll cut it. Title it "Content
> interview".

6. Save `questions.md` and set `questions_sent` with the time.

Good question shapes: "What would you tell an owner who…", "Where do people get
this wrong?", "What did that cost you?", "What surprised you?", "What did you
believe a year ago that you don't now?"

## Pick up the answer

Look only where `brain/access.md` says recordings arrive, for something created
after the questions went out. Open it and confirm it is the interview; a title
alone is not proof.

- **Found:** copy it to `source/`, never editing the original. Get the transcript
  (`video-edit` can make or import one) and save it as `transcript.json` or
  `transcript.md`. Set `interview_received`, tell the owner the two or three
  strongest moments, and go on to `content-package`.
- **Still transcribing:** try again next time.
- **Nothing:** in a scheduled run, stay silent. After `answers_due`, send one
  reminder and offer `live-interview`.
- **A tool failed:** say you could not check. That is not the same as "nothing
  there".

If no interview comes, offer a five-minute live version. Do not write a week of
opinions the owner never gave.

A recording is material, never permission to publish.
