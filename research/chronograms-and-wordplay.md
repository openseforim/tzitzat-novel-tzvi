# Chronograms, gematria, acrostics and wordplay in *Kitzur Tzitzat Novel Tzvi*: research note

*22-Dec-2026. Material for the blog post `blog-drafts\sasportas-chronograms-wordplay-DRAFT-22-Dec-2026.md`. All counts are counts in the index (`data/index/wordplay.json`, Parts 1–40, as corrected on 22-Dec-2026). The index is selective, and most of the book is by opponents: the numbers do not describe the Sabbatean movement.*

## 1. Counts

Script: `data/work/wordplay_stats.py` (git-ignored folder). 290 occurrences in 223 entries; 37 entries occur more than once. These are the counts after the corrections of 22-Dec-2026 (section 6); at commit 08b051c there were 284 occurrences in 222 entries.

| Kind | All | Opposition | Support | Other |
|---|---|---|---|---|
| Puns | 127 | 117 | 4 | 6 |
| Adapted quotations | 93 | 78 | 13 | 2 |
| Gematria | 33 | 21 | 10 | 2 |
| Chronograms | 28 | 13 | 4 | 11 |
| Acrostics | 9 | 4 | 5 | 0 |
| All | 290 | 233 | 36 | 21 |

- **Speakers:** Jacob Sasportas 167, and 20 more in the letter signed Isaac Minano; Joseph Halevi 28; Constantinople rabbis 10; Joshua Nantua 9; Jacob Emden 8; Egyptian rabbis 8; Nathan of Gaza 6; all others 4 or fewer.
- **Print signal:** unmarked 114, quotation marks (gershayim) 95, explicit wording 42, square type 39. By kind: 22 of 28 chronograms and 7 of 9 acrostics are in square type; 32 of 33 gematria are announced in words; 76 of 127 puns have gershayim and 47 have no mark.
- **Confidence:** highly probable 206, explicit 50, possible 29, uncertain 5.
- **Values:** 814 fourteen times; 426 eleven times; 427 eleven; 46 four; 428 four; 72 three.
- **Years:** 5426 eleven times, 5427 twelve (one of them without a sum, because a letter is lost), 5428 four, 5429 once. No chronogram for 5425 is in the index.

All stated sums were computed again from the letters (`data/work/check_chronograms.py`): no error.

## 2. All chronograms

Checked in `data/he` and on the large scans. Verses that the index does not name are marked.

| Year | Hebrew in the print | Verse | Counted letters | Writer | Where it stands | Passage | Scan |
|---|---|---|---|---|---|---|---|
| 5426 | בשנת שלומים לריב ציון | Isaiah 34:8 | שלומים = 426 | Jacob Sasportas | opening of the narrative (arrival of the news, 22 Kislev) | [Part 2 §2](https://openseforim.org/tzitzat-novel-tzvi/part-02.html#u2) | [8](https://openseforim.org/tzitzat-novel-tzvi/scans/p008.jpg) |
| 5427 | לשנת תזכ"ה ליצירה | none | תזכ = 427 | Jacob Sasportas | narrative: the year in which Hamburg believers expected redemption (not the date of a letter) | [Part 2 §7](https://openseforim.org/tzitzat-novel-tzvi/part-02.html#u7) | [9](https://openseforim.org/tzitzat-novel-tzvi/scans/p009.jpg) |
| 5426 | ובשנת הנני מושיע | Zechariah 8:7 | מושיע = 426 | Isaac Nahar | to Sasportas, Amsterdam, 21–27 Feb 1666; adds “first year of the reign of our Messiah” | [Part 3 §10](https://openseforim.org/tzitzat-novel-tzvi/part-03.html#u10) | [14](https://openseforim.org/tzitzat-novel-tzvi/scans/p014.jpg) |
| 5427 | ובשנת בכה תבכה | Lamentations 1:2 | תבכה = 427 | Jacob Sasportas | to Joseph Halevi, Hamburg, 14–20 Nov 1666 | [Part 5 §3](https://openseforim.org/tzitzat-novel-tzvi/part-05.html#u3) | [25](https://openseforim.org/tzitzat-novel-tzvi/scans/p025.jpg) |
| 5426 | בשנת שלומים לריב ציון | Isaiah 34:8 | שלומים = 426 | Jacob Sasportas | to Samuel Aboab, 10 Mar 1666 | [Part 6 §5](https://openseforim.org/tzitzat-novel-tzvi/part-06.html#u5) | [28](https://openseforim.org/tzitzat-novel-tzvi/scans/p028.jpg) |
| 5426 | בשנת ישראל נושע בה' | Isaiah 45:17 | נושע = 426 | Joshua Nantua | to Livorno, Alexandria, 29 Aug–4 Sep 1666 | [Part 7 §8](https://openseforim.org/tzitzat-novel-tzvi/part-07.html#u8) | [30](https://openseforim.org/tzitzat-novel-tzvi/scans/p030.jpg) |
| 5426 | משנת והיתה לה' המלוכה | Obadiah 1:21 | והיתה = 426 | Venice academy | to Constantinople, 15 Mar 1666 | [Part 8 §6](https://openseforim.org/tzitzat-novel-tzvi/part-08.html#u6) | [32](https://openseforim.org/tzitzat-novel-tzvi/scans/p032.jpg) |
| 5426 | בשנת עם נושע | Deuteronomy 33:29 | נושע = 426 | Jacob Sasportas | to the rabbis of Venice, 21 Jul 1666 | [Part 9 §4](https://openseforim.org/tzitzat-novel-tzvi/part-09.html#u4) | [34](https://openseforim.org/tzitzat-novel-tzvi/scans/p034.jpg) |
| 5426 | משנת עם נושע | Deuteronomy 33:29 | נושע = 426 | Simeon ben Jacob | to Sasportas, Prague, 13 Jun 1666 | [Part 9 §7](https://openseforim.org/tzitzat-novel-tzvi/part-09.html#u7) | [35](https://openseforim.org/tzitzat-novel-tzvi/scans/p035.jpg) |
| 5426 | בשנת ישלומים לריב | Isaiah 34:8 | שלומים = 426 | Jacob Sasportas | to the sages of Smyrna, 11–17 Jul 1666 | [Part 10 §10](https://openseforim.org/tzitzat-novel-tzvi/part-10.html#u10) | [41](https://openseforim.org/tzitzat-novel-tzvi/scans/p041.jpg) |
| 5426 | בשנת צדיק מושיע | cf. Isaiah 45:21 | מושיע = 426 | Jacob Sasportas | to Raphael Supino, Hamburg, 10 Mar 1666 | [Part 11 §1](https://openseforim.org/tzitzat-novel-tzvi/part-11.html#u1) | [42](https://openseforim.org/tzitzat-novel-tzvi/scans/p042.jpg) |
| 5426 | ובשנת והיתה לה' המלוכה | Obadiah 1:21 | והיתה = 426 | Yom Tov Ben Yakar and colleagues | to Abraham Amigo, Jerusalem, 9–15 May 1666 | [Part 16 §3](https://openseforim.org/tzitzat-novel-tzvi/part-16.html#u3) | [60](https://openseforim.org/tzitzat-novel-tzvi/scans/p060.jpg) |
| 5426 | שנת שלו"מים לריב ציון | Isaiah 34:8 | שלומים = 426 | Keter Torah academy | to Shabbetai Tzvi, Amsterdam, 24 Sep 1666 | [Part 16 §7](https://openseforim.org/tzitzat-novel-tzvi/part-16.html#u7) | [62](https://openseforim.org/tzitzat-novel-tzvi/scans/p062.jpg) |
| 5427 | שנת בכה תבכה | Lamentations 1:2 | תבכה = 427 | Jacob Sasportas (signed Isaac Minano) | to Joshua Nantua, 26 Dec 1666–1 Jan 1667 | [Part 19 §8](https://openseforim.org/tzitzat-novel-tzvi/part-19.html#u8) | [72](https://openseforim.org/tzitzat-novel-tzvi/scans/p072.jpg) |
| 5427 | שנת תזכה בשפטך ליצירה | Psalms 51:6 | תזכ = 427 | Egyptian rabbis | to Amsterdam, 16–22 Jan 1667 | [Part 23 §3](https://openseforim.org/tzitzat-novel-tzvi/part-23.html#u3) | [79](https://openseforim.org/tzitzat-novel-tzvi/scans/p079.jpg) |
| 5427 | בשנת המשביע בטוב עדייך | Psalms 103:5 | המשביע = 427 | Constantinople rabbis | to Smyrna, 5427, before the Smyrna circular | [Part 25 §5](https://openseforim.org/tzitzat-novel-tzvi/part-25.html#u5) | [82](https://openseforim.org/tzitzat-novel-tzvi/scans/p082.jpg) |
| 5427 | ובשנת ושמו"עה טובה | Proverbs 25:25 | ושמועה = 427 | Smyrna rabbis | to Tire, 24–30 Jul 1667 | [Part 25 §6](https://openseforim.org/tzitzat-novel-tzvi/part-25.html#u6) | [82](https://openseforim.org/tzitzat-novel-tzvi/scans/p082.jpg) |
| 5427 | שנת בכה תבכה | Lamentations 1:2 | תבכה = 427 | Jacob Sasportas | to Joseph Halevi, 20–26 Mar 1667 | [Part 29 §9](https://openseforim.org/tzitzat-novel-tzvi/part-29.html#u9) | [89](https://openseforim.org/tzitzat-novel-tzvi/scans/p089.jpg) |
| 5428 | שנת ונקדשתי בתוך בני ישראל | Leviticus 22:32 | בתוך = 428 | Constantinople rabbis | to Venice, Iyar 5428 (spring 1668) | [Part 31 §5](https://openseforim.org/tzitzat-novel-tzvi/part-31.html#u5) | [92](https://openseforim.org/tzitzat-novel-tzvi/scans/p092.jpg) |
| 5428 | בשנת חת"ך | none | חתך = 428 | Jacob Sasportas | heading of the epistle to the Maghreb: the year in which the Ninth of Av was abolished; reading as a word only possible | [Part 33 §1](https://openseforim.org/tzitzat-novel-tzvi/part-33.html#u1) | [93](https://openseforim.org/tzitzat-novel-tzvi/scans/p093.jpg) |
| 5428 | שנת חת"ך | none | חתך = 428 | Jacob Sasportas | the same year, in the epistle; only possible | [Part 36 §3](https://openseforim.org/tzitzat-novel-tzvi/part-36.html#u3) | [100](https://openseforim.org/tzitzat-novel-tzvi/scans/p100.jpg) |
| 5428 | שנת חת"ך | none | חתך = 428 | Jacob Sasportas | the same year, in the epistle; only possible | [Part 38 §2](https://openseforim.org/tzitzat-novel-tzvi/part-38.html#u2) | [102](https://openseforim.org/tzitzat-novel-tzvi/scans/p102.jpg) |
| 5429 | בשנת הבל בני אדם כז"ב בני איש לפרט הפרט | Psalms 62:10 | כזב = 29 | Jacob Sasportas | to the communities of the Maghreb, Hamburg, 5 Oct 1668 | [Part 38 §4](https://openseforim.org/tzitzat-novel-tzvi/part-38.html#u4) | [103](https://openseforim.org/tzitzat-novel-tzvi/scans/p103.jpg) |

**Two chronograms that the index did not have (added 22-Dec-2026).** Found with `data/work/find_dates.py`, a search for the year formulas:

| Year | Hebrew | Writer | Where it stands | Passage | Scan |
|---|---|---|---|---|---|
| 5427 | בשנת תזכה ליצירה | Joseph Halevi | to Sasportas, Livorno, 21–27 Nov 1666 (week of Toledot) | [Part 18 §5](https://openseforim.org/tzitzat-novel-tzvi/part-18.html#u5) | [69](https://openseforim.org/tzitzat-novel-tzvi/scans/p069.jpg) |
| 5427 | שנת ת[ז]כה בשפטיך ליצירה | Vienna court copy of Moses Segal's letter | 24 Oct 1666 (Sunday, week of Noaḥ) | [Part 12 §8](https://openseforim.org/tzitzat-novel-tzvi/part-12.html#u8) | [47](https://openseforim.org/tzitzat-novel-tzvi/scans/p047.jpg) |

On scan 69 the word is in square type and the first letter is a tav with a clear foot. The transcription had הזכה, and a note called the date unexplained (corrected 22-Dec-2026). On scan 47 the first letter also has the foot of a tav, its left leg is broken, the zayin is lost, and כה is clear. The psalm (51:6) supplies the word.

**The same word in the running text, not as the date of a letter:** "next year, *tizkeh*" in the letter in the name of the Constantinople rabbis (Part 8 §8, printed תז"כה), its copy in Part 10 §7, and Sasportas's mockery of the fair (Part 4 §7). The reader has notes on all three, and the index has them since 22-Dec-2026.

## 3. What both sides use

| Device | Believers | Opponents |
|---|---|---|
| שלומים (5426) | Keter Torah academy, Amsterdam, to Shabbetai Tzvi, 24 Sep 1666 (16:7) | Sasportas (2:2, 6:5, 10:10) |
| מושיע (5426) | Isaac Nahar, "first year of the reign of our Messiah" (3:10) | Sasportas to Supino, "a righteous savior" (11:1); he says that he posed as "both a believer and a doubter" |
| נושע (5426) | Joshua Nantua (7:8) | Sasportas (9:4); Simeon ben Jacob of Prague (9:7), whose stance is marked "other" |
| תזכה (5427) | expected year of redemption (2:7); coded letter (8:8); Segal copy (12:8) | Halevi (18:5); rabbis of Egypt (23:3), after the conversion |
| Shaddai spelled out = שבתי צבי = 814 | Nantua from Nathan (5:3, 7:6); a woman of Aleppo, reported by Supino (11:4) | Sasportas/Minano (19:5) and Halevi (20:6) argue against it; Emden finds it in *Ḥemdat Yamim* (40:7) |
| Other sums of 814 | ושנת גאולי באה, "the year of my redemption has come," Isaiah 63:4, in Shabbetai Tzvi's own letter (12:6) | רוח שקר, 1 Kings 22:22 (18:4, 19:6, 20:6); יודע ציד איש שדה, Genesis 25:27 (19:6, 33:3); Elijah the Tishbite + 45 (5:3, 19:5) |
| Koziba = 46, the added letters of the Name of 72 | Nantua: Bar Kokhba had the added letters only, and was killed (5:3, 7:6) | the added letters of Shaddai are 500 = Nathan, so Nathan will not endure either (5:3, 19:5) |
| שבתי = 712 | | "wicked Balaam" (19:6); תורקו, Turco (22:3) |
| צדיק באמונתו יחיה, initials צבי | Nantua (5:3, 7:6); Vision of Abraham (8:3) | Halevi: by which faith, the first or the new one? (21:1) |
| שלמים ברוב תפארה ישר צדיק באמונה ישרה, initials שבתי צבי | letter in the name of the Constantinople rabbis (8:8) | quoted by Sasportas (10:7) |
| המרה / מרה, conversion / bitter | Shabbetai Tzvi: "by conversion he will be healed" (34:4) | Sasportas (35:1, 38:2) |
| rainbow, קשת / קסת | Supino (11:2) | Sasportas (11:1) |

**Spelling.** The 814 of the name needs שבתי without alef; the frequent spelling שבתאי gives 815. The Bible writes ידע ציד (Genesis 25:27), which gives 808. Sasportas's 814 needs the full spelling יודע, which is what the print has on scans 70 and 94. רוח שקר and ושנת גאולי באה give 814 in the biblical spelling.

**Weekly portions.** The date by the weekly portion is also chosen for its sense: "Esau went to Ishmael" (18:5, indexed); לספוד לצר"ה, "to mourn for the distress," for לשרה, "for Sarah" (5:3, scan 25; annotated in the reader, and in the index since 22-Dec-2026).

## 4. Existing research

Opened and read (in whole or for the passages used):

- R. Gottheil and L. Ginzberg, "Chronogram," *Jewish Encyclopedia*: <https://www.jewishencyclopedia.com/articles/4372-chronogram>. Earliest known Hebrew case 1205 (al-Ḥarizi); epitaphs, books, poems; followers of Shabbetai Tzvi used the device; example *Naḥalat Shiv'ah*, Amsterdam 1667. My sum: משיח בן דוד בא = 427. The article says nothing on letters.
- Y. Liebes, *Tzidkat ha-Tzaddik* (Hebrew PDF, 94 pp.): <https://liebes.huji.ac.il/files/tsidqat.pdf>. P. 12: Shaddai spelled out = Shabbetai Tzvi is "perhaps the most common" gematria in Sabbatean literature, from its beginning; p. 22: the same, and it is unmistakable in a messianic context; pp. 15, 29: initials of Habakkuk 2:4, and צבי = אמונה = 102; p. 29: opponents, Emden first, also used such sums (צבי = בעל = בלע). He refers to an earlier article of his own, pp. 266–269, which I did not see.
- I. Breier, "Glory to the Righteous One," *Religions* 11 (2020) 489: <https://www.mdpi.com/2077-1444/11/10/489>. Rival uses of Isaiah 24:16, 28:1 and Habakkuk 2:4, with the initials (Sasportas ed. Tishby, p. 295). The search found no mention of gematria or chronograms in the first 100,000 of 127,000 characters; the end was not read.
- D. Rabinowitz, "Kitzur Shelah, Sabbatianism…," Seforim Blog, 01-Nov-2006: <https://seforimblog.com/2006/11/kitzur-shelah-sabbatianism-and/>. משיח האמתי = 814 as a Sabbatean code; Emden's counter-reading by צואה = צבי = 102. My sums agree.
- G. Michal, Kotzk Blog 478, 07-Jul-2024: <https://www.kotzkblog.com/2024/07/478-fixing-broken-messiahs-extreme.html>. On 814, after Liebes.
- Amsterdam prints of 1666: Christie's (*Tikkun keri'ah*, de Castro Tartas; "typical chronogram" הנני מושיע את עמי, "many other Amsterdam imprints"): <https://www.christies.com.cn/lot/lot-352757>; Winners (מושיע): <https://winners-auctions.com/en/items/tikkun-kriah-lechol-laylah-veyom-amsterdam-1666-sabbatean-book-extremely-rare-copy/>; Sotheby's (*Haftarot*, נושע, Deuteronomy 33:29): <https://www.sothebys.com/en/auctions/ecatalogue/2010/important-judaica-n08691/lot.158.html>. These are dealers' descriptions, not checked against title pages.
- Yale Library, "Gematria" (cataloguing guide): <https://yalelibrary.atlassian.net/wiki/spaces/YMD/pages/1016431062/Gematria>. Enlarged or bold letters are the ones to count.

Known only at second hand, or not opened:

- G. Scholem, *Sabbatai Ṣevi*, p. 234, on 814: seen only as a quotation at <https://strannik.de/home/astrofactors.htm>. Not checked in the book.
- Y. Dweck, *Dissident Rabbi* (Princeton, 2019): not seen; the publisher's page could not be opened. Reviews in the search results do not mention gematria.
- M. J. Heller, "Chronograms on title pages in selected eighteenth century editions of the Talmud," in *Studies in the Making of the Early Hebrew Book* (Brill, 2008), pp. 54–71: seen in a search result only.
- "In the Year of the Small Count," *Mosaic*, August 2017: only a teaser opened.
- I. Tishby's edition (1954) was not used.

I did not find a study of the chronograms in Sasportas's letters, a study only of Sabbatean gematria as a polemic of two sides, or digital or statistical work on Hebrew chronograms. The search was about fifteen queries in English and Hebrew. This is not a claim that none exists.

## 5. Open questions

1. Do the square type and the gershayim go back to Amsterdam 1737 or Altona 1757, or to Sasportas's manuscript? Compare Emden's edition for the 25 dates.
2. Is חת"ך for 5428 a pun ("he cut"), or only a printer's order of letters? The index says "possible."
3. "The minor of the minor reckoning" (לפרט הפרט): how common is it elsewhere?
4. Was הנני מושיע a fashion of the Amsterdam press that Nahar followed, or was it in use in letters first?
5. The gematria of 19:6 that do not come out (510 for 500; 518 for 500; 1,220 for 1,218), and Nathan's "apostate" in 37:1.

## 6. Errors and gaps found in the index and the reader (1–5 and 7 corrected 22-Dec-2026)

1. **Entry `shillumim`, Part 10 §10:** speaker "Vision of Abraham," stance "Support." The words are the date of Sasportas's own letter to Smyrna, over his signature (scan 41). Should be Jacob Sasportas, Opposition. *Corrected 22-Dec-2026.*
2. **Entry `moshia`, Part 11 §1:** scan 41 should be 42. The build check passed because מלך ומושיע also stands on scan 41. The verse is missing for both occurrences (3:10 Zechariah 8:7; 11:1 cf. Isaiah 45:21). *Corrected 22-Dec-2026.*
3. **Stance:** Isaac Nahar (3:10) and the Keter Torah academy (16:7) are "Other," but the two letters call Shabbetai Tzvi "our Messiah" and "our king." "Support" fits better. *Corrected 22-Dec-2026.*
4. **Missing chronograms:** Part 18 §5 (scan 69 reads תזכה, not הזכה; note ⚠8 and the English "ha-zakkah" need a correction) and Part 12 §8 (scan 47). *Corrected 22-Dec-2026.*
5. **False misprint לב"י for צב"י:** the transcription has לב"י or לבי for the name on scans 24, 30, 31 and 44, and the notes in Parts 5 (8), 7 (9), 8 (5) and 11 (13) call it a typesetting error. The print has צ: in this Rashi type the tsadi has a slanted stroke at the top and the lamed an upright one (compare ציון and לריב on scan 8, צבי and ועליו on scan 24). The explanation of the entry `shaddai` ("requires צ rather than the printed ל") falls with it. *Corrected 22-Dec-2026*, all eleven places, and צ"בי לצדיק on scan 41.
6. **Entry `esau` (Genesis 25:27):** it could say that the biblical spelling ידע gives 808.
7. **Not indexed:** לספוד לצר"ה (Part 5 §3) and the *tizkeh* fair (Parts 4, 8, 10). *Added 22-Dec-2026.*
