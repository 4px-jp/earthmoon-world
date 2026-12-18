# Contributing a translation

Thank you for helping. This page explains how a fix becomes part of the app and the website.

## 1. Find the text

Search the `.po` file of your language for the English text you see in the English version of the app or website, or for the wrong translation itself.

```
msgid "Moon age"
msgstr "Edad lunar"
```

Change only the line that starts with `msgstr`. Do not change `msgid` or `msgctxt`.

## 2. Rules

- **Keep the markup.** HTML tags (`<b>`, `<i>`, `<span class="nw">`) and placeholders (`{x}`, `{n}`) must stay, the same number of times. You may translate the text inside `aria-label`, `title` and `alt`. `<wbr>`, `<br>` and `&nbsp;` (no-break space) are hints for line breaks: add or remove them where your language needs it.
- **Use the glossary.** If you think a glossary word is wrong, change it in `glossary.csv` in a separate pull request and explain why. Then the same word can be fixed everywhere.
- **Keep it short.** Many texts are buttons or labels on a phone screen. If the English is short, the translation should be short too.
- **Numbers, dates and times** come from the app. Keep the numbers; you may change the order or the separators to the usual style of your language.
- **Arabic** is shown right to left. Keep Latin place names and units (km, hPa) as they are; the app handles the direction.
- **One topic per pull request** is easiest to review (for example “full moon names in French”).
- Do not use machine translation without reading and correcting the result.

## 3. Pull request

1. Click the pencil icon on the `.po` file, make your changes, then “Propose changes”.
2. In the pull request, say what you changed and why (for example “this is the usual term in Spanish astronomy books”).
3. The automatic check runs. If it shows an **ERROR**, a tag or placeholder is missing: fix it in the same pull request. **Warnings** are for the reviewer and do not block.

You can run the same check on your computer: `python3 tools/check.py --base origin/main`

## 4. After the merge

The maintainer copies the merged text into the app and the website, checks the pages on screen (also right to left for Arabic), and releases it with the next update.

## Terms (please read before you send anything)

By sending a translation or a fix (a pull request, an issue, or an email from the website), you agree to all of the following:

- **This is volunteer help.** There is no payment. The thank-you gifts below (wallpapers, the name listing and the TestFlight invitation) are a token of our thanks, not payment or a promise, and may change or end.
- **All rights go to the developer.** All rights in what you send, including the copyright (including the rights under Articles 27 and 28 of the Copyright Act of Japan), are transferred to 4px LLC, the developer of Earth and Moon. You will not exercise moral rights against 4px LLC or anyone 4px LLC allows to use it. 4px LLC may use, change, or not use what you send, anywhere (the app, the website, App Store pages and others), without asking you.
- **App rights are not included.** Sending a fix does not give you any rights to the app, its code, its content or its name.
- **It is yours to give.** What you send is your own work. Do not copy it from other apps, books or websites.

If you cannot agree to these terms, please do not send a fix. We cannot accept it.

## Credits and thank-you gifts

- We may show your name or nickname on the supporters page of the website and in the app. This is a thank-you, not a promise: where it appears may change when the screens change, and it may stop being shown.
- Wallpapers and TestFlight invitations are also a thank-you, not payment. They may change or end.
- Tell us in your pull request or issue if you prefer not to be listed.
