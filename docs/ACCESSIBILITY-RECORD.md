# Accessibility record

Last tested: 2026-12-27

This page records tests of beonux.com with a real screen reader and a real reading mode. The release check runs axe on every page, but it cannot show that a person can finish a task. The latest record must be less than 90 days old; a unit test checks its date.

## What was tested

Sebastien Rousseau used the website preview on a Mac, with VoiceOver and Safari 27.3 on macOS 27.3.

| Task | English | French |
| --- | --- | --- |
| Find the release status | Pass | Pass |
| Search for "usb", then close the search | Pass, by script | Pass |
| Change the theme and hear its name | Pass | Pass |
| Use the window demo with the arrow keys | Pass | Pass |
| Read the comparison table, with its column names | Pass | Pass |
| Open the tour in Safari Reader | Pass | Pass |

"By script" means that a script drove VoiceOver and recorded what it said: the search results were announced, and closing the search returned to its button. The script also heard the name, columns and rows of the table on the English USB page. Every other result is what a person heard.

## What nobody has tested yet

- NVDA with Firefox on Windows, in either language
- Firefox Reader View, in either language
- A phone with VoiceOver or TalkBack
- A daily screen reader user's own opinion of the site

The site launches before the NVDA test, which follows afterwards ([decision 7](adr/0007-launch-before-the-windows-screen-reader-test.md)).

## How to repeat the test

Use the preview or the live site. Do each task in both languages, and check that French is read by a French voice.

1. On Availability, press Control-Option-Command-H. The heading says whether a download exists.
2. On the homepage, open Search, type "usb", then press Escape. The results are announced, and focus returns to the Search button.
3. Press the Theme button three times. Each theme is named.
4. On the tour page, press Tab to reach "Read and write", then the right arrow. Each choice is named.
5. On Compare, press Control-Option-Command-T, then Control-Option-Right arrow. The table and its columns are named.
6. On the tour page, press Shift-Command-R. The whole text appears, from the first heading.

Then update the table and the date at the top.
