# Earth and Moon — translations

Help translate **Earth and Moon**, a free iPhone, iPad and Apple Watch app (and its website) that shows the Earth, the Moon, the Sun and the ISS as they are right now.

- App: https://apps.apple.com/app/id6808464474
- Website: https://earthmoon.4px.jp/
- Supporters page: https://earthmoon.4px.jp/en/supporters ([Español](https://earthmoon.4px.jp/es/supporters) · [Français](https://earthmoon.4px.jp/fr/supporters) · [العربية](https://earthmoon.4px.jp/ar/supporters))

The app is made in Japan, in Japanese and English. Spanish, French and Arabic were added in December 2026. The first versions were made without native speakers, so some words may sound unnatural or be wrong for astronomy. If you use the app and know one of these languages well, your corrections are very welcome.

> **Español:** ¿Usas Tierra y Luna y hablas español? Puedes corregir la traducción aquí.
> **Français :** Vous utilisez Terre et Lune et parlez français ? Vous pouvez corriger la traduction ici.
> **العربية:** هل تستخدم تطبيق الأرض والقمر وتتقن العربية؟ يمكنك تصحيح الترجمة هنا.

## What is here

| File | What it is |
|---|---|
| `site/es.po`, `site/fr.po`, `site/ar.po` | Website text. `msgid` is the English page, `msgstr` is the translation |
| `app/es.po`, `app/fr.po`, `app/ar.po` | App text. The `ja:` comment is the original Japanese, for reference |
| `glossary.csv` | Astronomy and app words. Please use these so the same thing has the same name everywhere. Empty cells are words we have not settled yet: suggestions welcome |
| `tools/check.py` | The check that runs on every pull request |

## How to help

- **Small fix, no GitHub account:** use “Send a translation fix by email” on the [supporters page](https://earthmoon.4px.jp/en/supporters) (it opens an email). Or open an issue with the form “Translation fix”.
- **More fixes:** edit the `.po` file on GitHub (the pencil icon) and open a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

Every pull request is checked automatically, and another speaker of the same language looks at it when possible. Fixes appear in the website and the app in the next update.

## Terms

Fixes are given for free, and all rights in them go to the developer (4px LLC). Please read the [terms in CONTRIBUTING.md](CONTRIBUTING.md#terms-please-read-before-you-send-anything) before you send anything. If you cannot agree, please do not send a fix.

## Thank you

As a thank-you (not payment, and it may change), people whose fixes we use may get:

- their name or nickname on the supporters page of the website and in the app (the place may change with the screens, and it may stop being shown)
- a set of wallpapers drawn by the app (the Earth, the Moon and eclipses) for iPhone, iPad and Mac
- an invitation to try new versions early with TestFlight, if they want
