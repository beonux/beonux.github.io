/-! Release contracts for observations from the built Beonux website. -/
namespace BeonuxSiteProofs.Website

/-- CSS uses the nearest thousandth to the positive root of x² = x + 1.
    The signs at the endpoints enclose this root in (1.618, 1.619). -/
theorem golden_bracket :
    1618 * 1618 < 1000 * 1618 + 1000000 ∧
    1000 * 1619 + 1000000 < 1619 * 1619 := by decide +kernel

def pairedColumns (width : Nat) (columns : List Nat) : Bool :=
  match columns with
  | [a] => width ≤ 800 && a > 0
  | [a, b] => width > 800 && a > 0 && 1616 * a ≤ 1000 * b && 1000 * b ≤ 1620 * a
  | _ => false

structure View where
  width : Nat
  height : Nat
  mains : Nat
  headings : Nat
  fontPx : Nat
  characters : Nat
  leadingMillis : Nat
  headingTop : Int
  headingBottom : Int
  leadTop : Int
  leadBottom : Int
  aligned : Bool
  branded : Bool
  stable : Bool
  visible : Bool
  overflow : Bool
  guideColumns : List (List Nat)
  deriving Repr

def View.usable (v : View) : Bool :=
  v.mains == 1 && v.headings == 1 && v.fontPx ≥ 16 && v.characters ≥ 40 &&
  v.aligned && v.branded && v.stable && v.visible && !v.overflow &&
  (v.width > 800 || (0 ≤ v.headingTop && v.headingBottom ≤ (v.height : Int) &&
    0 ≤ v.leadTop && v.leadBottom ≤ (v.height : Int)))

def View.balanced (v : View) : Bool :=
  1617 ≤ v.leadingMillis && v.leadingMillis ≤ 1619 && v.guideColumns.all (pairedColumns v.width)

structure Copy where
  readingTenths : Nat
  sentenceWords : Nat
  paragraphSentences : Nat
  openingWords : Nat
  passiveTenths : Nat
  deriving Repr

def Copy.clear (c : Copy) : Bool :=
  c.readingTenths ≥ 600 && c.sentenceWords < 20 && c.paragraphSentences ≤ 4 &&
  0 < c.openingWords && c.openingWords ≤ 50 && c.passiveTenths ≤ 150

structure Metadata where
  title : String
  description : String
  lang : String
  canonicals : List String
  socialURLs : List String
  englishAlternates : List String
  frenchAlternates : List String
  defaultAlternates : List String
  schemaURLs : List String
  sitemapCount : Nat
  searchCount : Nat
  noindex : Bool
  brokenLocalLinks : List String
  deriving Repr

def canonicalPath (route : String) : String :=
  if route.endsWith "/pricing/" then (route.dropEnd 8).toString ++ "live-usb/" else route

def discoverable (route : String) : Bool :=
  !(route.endsWith "/404/" || route.endsWith "/pricing/")

def Metadata.valid (m : Metadata) (route : String) : Bool :=
  let path := canonicalPath route
  let french := path.startsWith "/fr/"
  let english := if french then (path.drop 3).toString else path
  let origin := "https://beonux.com"
  let url := origin ++ path
  let count := if discoverable route then 1 else 0
  m.title.length > 0 && m.title.length ≤ 60 && 110 ≤ m.description.length && m.description.length ≤ 160 &&
  m.lang == (if french then "fr" else "en-GB") && m.canonicals == [url] && m.socialURLs == [url] &&
  m.englishAlternates == [origin ++ english] && m.defaultAlternates == m.englishAlternates &&
  m.frenchAlternates == [origin ++ "/fr" ++ english] && m.schemaURLs.contains url &&
  m.sitemapCount == count && m.searchCount == count && m.noindex == !(discoverable route) &&
  m.brokenLocalLinks.isEmpty

structure GalleryLabel where
  contrastMilli : Nat
  visible : Bool
  deriving Repr

structure AccessibilitySample where
  mode : String
  version : String
  passed : Nat
  violations : List String
  incomplete : List String
  gallery : List GalleryLabel
  deriving Repr

def AccessibilitySample.clean (s : AccessibilitySample) : Bool :=
  s.version == "4.14.1" && s.passed > 0 && s.violations.isEmpty

structure LabSample where
  version : String
  performance : Nat
  accessibility : Nat
  bestPractices : Nat
  seo : Nat
  lcpMs : Nat
  clsMillionths : Nat
  blockingMs : Nat
  failedSeoAudits : List String
  awaitedPictures : List String
  deriving Repr

/-- Pictures planned for launch day are the one accepted cause of a lower best-practices score. A release
cannot use this: pages.yml stops a push to main, and every deployment, while a picture is missing. -/
def LabSample.withinBudget (s : LabSample) (route : String) : Bool :=
  s.version == "13.9.0" && s.performance ≥ 95 && s.accessibility == 100 && (s.bestPractices == 100 || !s.awaitedPictures.isEmpty) &&
  0 < s.lcpMs && s.lcpMs ≤ 2500 && s.clsMillionths ≤ 100000 && s.blockingMs ≤ 200 &&
  (if discoverable route then s.seo == 100 && s.failedSeoAudits.isEmpty
   else s.failedSeoAudits == ["is-crawlable"])

structure SearchObservation where
  paths : List String
  message : String
  emptyCount : Nat
  inputFocused : Bool
  closed : Bool
  focus : String
  deriving Repr

def SearchObservation.usable (s : SearchObservation) (route : String) : Bool :=
  let fr := route.startsWith "/fr/"
  s.paths.contains (if fr then "/fr/live-usb/" else "/live-usb/") &&
  s.paths.all (fun path => path.startsWith "/fr/" == fr) &&
  s.message == (if fr then "Aucun résultat. Essayez un autre terme." else "No results. Try another word.") &&
  s.emptyCount == 0 && s.inputFocused && s.closed && s.focus == "ssg-search-btn"

/-- One section in the house style: a short name followed by a tagline of one to three beats. -/
structure Section where
  name : String
  nameWords : Nat
  tagline : String
  taglineWords : Nat
  beats : Nat
  deriving Repr

def Section.crisp (s : Section) : Bool :=
  1 ≤ s.nameWords && s.nameWords ≤ 8 && 1 ≤ s.taglineWords && s.taglineWords ≤ 14 &&
  1 ≤ s.beats && s.beats ≤ 3

/-- Error pages have no sections. Every guide opens each section in the house style. -/
def voiceOK (route : String) (sections : List Section) : Bool :=
  sections.all Section.crisp && (sections.map (·.name)).eraseDups.length == sections.length &&
  (route.endsWith "/404/" || !sections.isEmpty)

/-- What a browser reading mode keeps: one article holding all prose, with nothing hidden or link-heavy. -/
structure Reader where
  articles : Nat
  paragraphs : Nat
  articleWords : Nat
  outsideWords : Nat
  linkHeavy : List String
  hiddenProse : List String
  deriving Repr

/-- A page of one app or part stands below the list of all parts, and its trail names that step. -/
def belowTheList (route : String) : Bool :=
  let path := if route.startsWith "/fr/" then (route.drop 3).toString else route
  path.startsWith "/apps/" || (path.startsWith "/made-of/" && path != "/made-of/")

/-- A page of one app or part is short on purpose, and the list of all parts is a list
(docs/adr/0020-short-pages-for-apps.md). Every other page has five paragraphs and 150 words. -/
def leastParagraphs (route : String) : Nat := if route == "/made-of/" || route == "/fr/made-of/" then 4 else 5

def leastWords (route : String) : Nat := if belowTheList route then 100 else 150

def Reader.complete (r : Reader) (route : String) : Bool :=
  r.articles == 1 && r.outsideWords == 0 && r.linkHeavy.isEmpty && r.hiddenProse.isEmpty &&
  (route.endsWith "/404/" || (r.paragraphs ≥ leastParagraphs route && r.articleWords ≥ leastWords route))

structure Crumb where
  position : Nat
  name : String
  url : String
  deriving BEq, Repr

structure Discovery where
  ogTypes : List String
  ogImages : List String
  ogSites : List String
  ogLocales : List String
  titlesAgree : Bool
  descriptionsAgree : Bool
  published : String
  modified : String
  lastmods : List String
  schemaTypes : List String
  crumbs : List Crumb
  visibleTrail : String
  headingLevels : List Nat
  imagesWithoutAlt : List String
  unnamedLinks : List String
  insecureLinks : List String
  inboundPages : Nat
  deriving Repr

/-- The outline starts at level one, has one main heading and never skips a level going down. -/
def outlined (levels : List Nat) : Bool :=
  levels.head? == some 1 && levels.count 1 == 1 && (levels.zip levels.tail).all fun (a, b) => b ≤ a + 1

def isoDate (s : String) : Bool :=
  match s.toList with
  | [a, b, c, d, '-', e, f, '-', g, h] => [a, b, c, d, e, f, g, h].all Char.isDigit
  | _ => false

/-- Types whose Google rich result needs ratings, prices or reviews that the project does not have. -/
def unsupportedTypes : List String := ["SoftwareApplication", "Product", "Review", "AggregateRating", "Offer"]

def homeRoute (route : String) : Bool := route == "/" || route == "/fr/"

def Discovery.trailOK (d : Discovery) (route : String) : Bool :=
  if homeRoute route || route.endsWith "/404/" then d.crumbs.isEmpty && d.visibleTrail == "" else
  let home := "https://beonux.com" ++ (if route.startsWith "/fr/" then "/fr/" else "/")
  match d.crumbs with
  | [a, b] => !(belowTheList route) && a == ⟨1, "Beonux", home⟩ && b.position == 2 &&
      b.url == "https://beonux.com" ++ canonicalPath route && d.visibleTrail == "Beonux / " ++ b.name
  | [a, m, b] => belowTheList route && a == ⟨1, "Beonux", home⟩ && m.position == 2 && m.url.startsWith (home ++ "made-of/") &&
      b.position == 3 && b.url == "https://beonux.com" ++ canonicalPath route &&
      d.visibleTrail == "Beonux / " ++ m.name ++ " / " ++ b.name
  | _ => false

def Discovery.schemaOK (d : Discovery) (route : String) : Bool :=
  ["Organization", "WebSite", "WebPage"].all d.schemaTypes.contains &&
  d.schemaTypes.eraseDups.length == d.schemaTypes.length &&
  !(d.schemaTypes.any unsupportedTypes.contains) && d.schemaTypes.contains "FAQPage" == homeRoute route

def Discovery.sharingOK (d : Discovery) (route : String) : Bool :=
  d.ogTypes == ["website"] && d.ogSites == ["Beonux"] && d.titlesAgree && d.descriptionsAgree &&
  d.ogImages.length == 1 && d.ogImages.all (·.startsWith "https://cloudcdn.pro/beonux/") &&
  d.ogLocales == (if route.startsWith "/fr/" then ["fr_FR", "en_GB"] else ["en_GB", "fr_FR"])

def Discovery.valid (d : Discovery) (route : String) : Bool :=
  d.sharingOK route && d.schemaOK route && d.trailOK route && outlined d.headingLevels &&
  isoDate d.published && isoDate d.modified && d.published ≤ d.modified &&
  d.lastmods == (if discoverable route then [d.modified] else []) &&
  d.imagesWithoutAlt.isEmpty && d.unnamedLinks.isEmpty && d.insecureLinks.isEmpty &&
  (!(discoverable route) || d.inboundPages ≥ 3)

structure Page where
  route : String
  discovery : Discovery
  reader : Reader
  sections : List Section
  search : SearchObservation
  copy : Copy
  metadata : Metadata
  views : List View
  access : List AccessibilitySample
  runs : List LabSample
  deriving Repr

def Page.layoutOK (p : Page) : Bool :=
  p.views.map (·.width) == [390, 390, 1440] && p.views.map (·.height) == [844, 844, 900] &&
  p.views.all View.usable

def Page.accessOK (p : Page) : Bool :=
  p.access.map (·.mode) == ["mobile-light", "mobile-dark", "desktop-light", "desktop-dark"] &&
  p.access.all AccessibilitySample.clean &&
  p.access.all fun sample =>
    sample.gallery.length == (if p.route == "/" || p.route == "/fr/" then 14 else 0) &&
    sample.gallery.all fun label => label.visible && label.contrastMilli ≥ 4500

/-- Two of the three runs must reach 99. Pages with a large picture sit between 99 and 100 on a
shared machine, so asking for 100 tests the machine (docs/adr/0006-accept-99-for-speed.md). -/
def steadyScores (scores : List Nat) : Bool := (scores.filter (· ≥ 99)).length ≥ 2

def Page.speedOK (p : Page) : Bool :=
  p.runs.length == 3 && p.runs.all (fun r => r.withinBudget p.route) &&
  steadyScores (p.runs.map (·.performance))

def exactInventory (expected observed : List String) : Bool :=
  !expected.isEmpty && expected == observed && expected.eraseDups == expected

def translated (paths : List String) : Bool :=
  paths.all fun p => paths.contains (if p.startsWith "/fr/" then (p.drop 3).toString else "/fr" ++ p)

/-- Physical HTML served by Workers, including the error document of each language and legacy specimens. -/
def htmlCovered (routes files : List String) : Bool :=
  let expected := routes.map (· ++ "index.html") ++
    ["/404.html", "/fr/404.html", "/fonts/specimen.html", "/fonts/specimen-fr.html"]
  expected.length == files.length && files.eraseDups == files && expected.all files.contains

structure Redirect where
  source : String
  target : String
  status : Nat
  deriving BEq, Repr

def redirectPolicy (actual : List Redirect) (routes : List String) : Bool :=
  let pairs := [("/pricing", "/live-usb/"), ("/pricing/", "/live-usb/"),
                ("/fr/pricing", "/fr/live-usb/"), ("/fr/pricing/", "/fr/live-usb/"),
                ("/fonts/specimen", "/typeface/"), ("/fonts/specimen.html", "/typeface/"),
                ("/fonts/specimen-fr", "/fr/typeface/"), ("/fonts/specimen-fr.html", "/fr/typeface/")]
  actual.length == pairs.length &&
    pairs.all fun (a, b) => routes.contains b && actual.contains ⟨a, b, 301⟩

/-- Crawler files: everything may be crawled, and the sitemap lists exactly the indexable pages. -/
def crawlable (robots sitemap feed routes : List String) : Bool :=
  let wanted := (routes.filter discoverable).map ("https://beonux.com" ++ ·)
  robots == ["User-agent: *", "Sitemap: https://beonux.com/sitemap.xml"] &&
  sitemap.length == wanted.length && wanted.all sitemap.contains && sitemap.eraseDups == sitemap &&
  !feed.isEmpty && feed.all sitemap.contains

theorem hidden_prose_rejected (r : Reader) (p route : String) :
    ({r with hiddenProse := [p]} : Reader).complete route = false := by simp [Reader.complete]

theorem link_heavy_block_rejected (r : Reader) (b route : String) :
    ({r with linkHeavy := [b]} : Reader).complete route = false := by simp [Reader.complete]

theorem undescribed_image_rejected (d : Discovery) (i route : String) :
    ({d with imagesWithoutAlt := [i]} : Discovery).valid route = false := by simp [Discovery.valid]

theorem missing_tagline_rejected (s : Section) :
    ({s with taglineWords := 0} : Section).crisp = false := by simp [Section.crisp]

theorem accessibility_violation_rejected (s : AccessibilitySample) (v : String) :
    ({s with violations := [v]} : AccessibilitySample).clean = false := by
  simp [AccessibilitySample.clean]

theorem missing_speed_samples_rejected (p : Page) :
    ({p with runs := []} : Page).speedOK = false := by simp [Page.speedOK]

theorem golden_millionth_bracket :
    1618033 * 1618033 < 1000000 * 1618033 + 1000000000000 ∧
    1000000 * 1618034 + 1000000000000 < 1618034 * 1618034 := by decide +kernel

example : canonicalPath "/fr/pricing/" = "/fr/live-usb/" := by decide +kernel
example : pairedColumns 1440 [10000, 16180] = true := by decide +kernel
example : pairedColumns 1440 [10000, 10000] = false := by decide +kernel
example : outlined [1, 2, 3, 3, 2] = true := by decide +kernel
example : outlined [1, 3] = false := by decide +kernel
example : outlined [1, 2, 1] = false := by decide +kernel
example : isoDate "2026-12-26" = true := by decide +kernel
example : isoDate "26 December" = false := by decide +kernel
example : unsupportedTypes.contains "SoftwareApplication" = true := by decide +kernel
example : crawlable ["User-agent: *", "Disallow: /"] [] [] ["/"] = false := by decide +kernel
example : steadyScores [99, 95, 99] = true := by decide +kernel
example : steadyScores [100, 98, 98] = false := by decide +kernel
example : exactInventory ["/", "/fr/"] ["/"] = false := by decide +kernel
end BeonuxSiteProofs.Website
