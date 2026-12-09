The Ringside page is at `outputs/index.html`: one file, and it loads real posters from TMDB's image host. The audit is clean. I looked at the first screen in a headless browser in light mode and ran the dark-mode capture without opening it. I did not check the posters against an offline fallback.

Brief: for someone deciding whether to install; they should try the app's own shelves and search and see what a score ring means; what only this app has is the ring on every poster.
Template avoided: dark hero, phone mockup, feature-card grid.
Kill-list: no device frame, no feature cards, no paragraphs over two sentences, no spec table.
Crux: the app's posters with their yellow score ring. The repo has no screenshots, so I used the TMDB poster paths in its test fixtures and preview code, loaded from TMDB's image host. A drawn title card covers any poster that fails to load.
Concept: "Ringside" is a front-row seat. The big poster is the one you pick from the real shelves, with its score ring filling to the actual score. The shelves are tabs and a search over the 59 sample titles in the fixtures. Rejected: a score-guessing game (the app has none); a boxing-ring conceit (the app has nothing to do with fighting).
Ten seconds: awe = a giant poster whose ring fills up; understanding = this week's trending movies, TV shows and people, with trailers and search, on iPhone and iPad.
Lines: "The best seat for what's trending." and "Every poster wears its score as a ring."
Facts: the four shelves, search across movies, TV shows and people, the ring scale of 0 to 10, in-card trailers, iOS 16.2 or later, iPhone and iPad, SwiftUI, and the exact TMDB credit line are all on the page. The repo holds no price, no App Store link and no author name, so none are on the page.
Left out on purpose: [Security details from the repo, left off the page, are withheld here.]
Floors: reduced motion turns off all transitions; there is no sound; the posters have alt text; the page follows light and dark mode.
