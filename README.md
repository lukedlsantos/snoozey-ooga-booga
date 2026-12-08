# Snoozey Ooga Booga

**Big idea. Small words. One picture that holds.**

A free Claude Code skill from [snoozey](https://snoozeyai.com) that makes anything simple enough to get on the first read: how Wi-Fi works, what an error means, why a client should say yes.

![A picture page explaining Wi-Fi in four cards, with a switch for three levels.](docs/preview.png)

## Three levels

| Level | For |
| --- | --- |
| **Ooga** | Total beginners. Tiny words, things you can see. |
| **Booga** | A smart friend outside your field. |
| **Chief** | The person who decides. Money, time, risk and the choice. |

## What you get

- A short answer in chat, or a one-file picture page that works offline and on a phone.
- A switch on the page between the three levels.
- A plain-words check that refuses to build while a sentence is too long.
- "Where the picture breaks", so simple never turns into wrong.
- A one-question quiz to see if it landed.

## Install

```bash
git clone --depth 1 https://github.com/lukedlsantos/snoozey-ooga-booga
cp -r snoozey-ooga-booga/snoozey-ooga-booga ~/.claude/skills/
```

Needs Python 3 for the page builder. Nothing else.

## Use

```text
ooga booga: how does DNS work?
explain this error like I'm five
make a picture page my client can understand about why their site is slow
```

## License

[MIT](LICENSE).
