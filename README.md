# Whatcha — support pages

The Support and Privacy Policy pages for Whatcha, the app (iPhone and Android) that teaches English
words for everyday things. Served by GitHub Pages under the wz333.app domain:

- <https://wz333.app/whatcha/support/> — Support URL
- <https://wz333.app/whatcha/privacy/> — Privacy Policy URL (also in the app's
  membership sheet, `Membership.privacyURL`, and in AdMob's consent message)
- <https://wz333.app/whatcha/delete-account/> — how to delete a Whatcha account, in the app or by
  email: the Delete account URL Google Play's Data safety form asks for once the app has sign-in

This repository (`wz333/whatcha` on GitHub, so its pages sit at `/whatcha/`) is public because
Pages on a free plan only publishes from a public repository. It holds the pages and nothing
else; the app's source stays private.

```
index.html          A home page linking the two, with the story behind Whatcha.
support/index.html  Contact email and common questions.
privacy/index.html  The privacy policy.
delete-account/index.html  Deleting an account: how, and what goes and what stays.
<code>/              All four pages in zh-Hans, zh-Hant, ja, es and ko. Built by build.py: don't edit.
i18n/<code>.json    Their translations: the English text and what it becomes.
build.py            Builds the translated pages, and the language menus, from the English ones.
lang.js             The language menu; sends visitors from the English addresses to their language.
style.css           The app's sky, cream card and navy ink (colors from Theme.swift), light and dark.
sky.js              Draws Learn's clouds behind the card, moving at 0.4 of the scroll (parallax).
img/                The app icon and two mascot poses, from the app's asset catalog.
```

Preview with `python3 -m http.server 8780` here.

After editing an English page, update each `i18n/<code>.json` to match (its effective
date too) and run `python3 build.py`, which stops on anything missing, left over or with different
links or bold. Labels quoted from the app match its `Localizable.xcstrings`.

Keep the privacy policy in step with the app: a new SDK, a new thing sent off the device, or
a change to the app's `PrivacyInfo.xcprivacy` means updating it, its effective date, and the
App Privacy answers in App Store Connect.
