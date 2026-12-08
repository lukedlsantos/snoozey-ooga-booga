---
name: snoozey-ooga-booga
description: Make anything so simple anyone gets it, at three depths (Ooga for total beginners, Booga for a smart friend, Chief for the person who decides), as a short chat answer or a one-page picture explainer. Use when the user says "ooga booga", "ELI5", "explain like I'm five", "dumb it down", "in plain English", "I don't get it", "how do I explain this to my client/boss/mum", or asks for a simple picture of how something works. Not for step-by-step setup instructions or full reports.
---

# Snoozey Ooga Booga

Big idea. Small words. One picture that holds.

## 1. Get it right before you make it small

A simple explanation that is wrong is worse than a hard one. If the topic is the user's own code, file, error or numbers, read it first. If you are not sure how something works, check or say so. Never invent a number to make a point land.

## 2. Pick who is listening

| Level | Who | Longest sentence | What they need |
| --- | --- | --- | --- |
| **ooga** | A child, or someone brand new | 10 words | Things you can see and touch |
| **booga** (default) | A smart friend outside the field | 18 words | How it works, no jargon |
| **chief** | The person who decides | 20 words | What it means for money, time and risk, and the choice to make |

"Ooga booga it" means ooga. A boss or client who has to say yes or no means chief. Ask only if you truly cannot tell.

## 3. Find the one thing

1. Write the answer in one sentence the listener could repeat to someone else. That is the headline.
2. Pick **one** comparison from the listener's own life (their kitchen, their shop, their phone) and keep it all the way through. Do not switch from a post office to a library halfway.
3. Break it into 3 to 5 steps. Each step is one thing happening: who does what.
4. Say why they should care, in their terms.
5. Say where the comparison stops being true. This is what keeps simple from becoming false.

## 4. Answer in chat

Use this for a quick question. Headline first, then the steps as a short list or an arrow line, then why it matters, then "Where the picture breaks". No preamble, no "great question". Offer a deeper level in one line only if it would help.

## 5. Make the picture page

Do this when the user asks for a page, picture or something to send, or when the topic is a process worth keeping. Write a JSON file shaped like [examples/wifi.json](examples/wifi.json). One page can hold all three levels, with a switch at the top.

```bash
python3 <skill>/scripts/ooga.py check topic.json            # plain-words check
python3 <skill>/scripts/ooga.py make topic.json -o page.html
```

`make` runs the check first and refuses to build while there is a FIX line. Rewrite the sentence; do not split it with semicolons to sneak past. NOTE lines are judgement calls: replace the word, or explain it right there.

Give each step one emoji that shows the thing, not the mood. The page is a single file that works offline.

## 6. Test that it landed

End with one small question the listener can answer only if they got it, such as "So if the box is unplugged, what stops working?" If they miss it, change the comparison. Do not just repeat it slower.

## Rules

- Talk to a grown-up like a grown-up, even at ooga level. Simple is not baby talk, and never mock the person for asking.
- One idea per sentence. Common words. Name a hard word only if they will meet it again, and explain it in the same breath.
- Leave things out on purpose. Five true points they remember beat twelve they skim.
