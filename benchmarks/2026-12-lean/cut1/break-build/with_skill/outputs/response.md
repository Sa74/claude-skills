The About page is at outputs/index.html. It is a single file with no network use. You pedal a bicycle along a street using a slider, and the facts appear as roadside signs.

Template avoided: a scrolling About page with a bio paragraph, a timeline and a stat row.
Kill-list: no paragraphs, no section headings, no vertical scroll, no stat counters, no card grid or timeline.
Concept: "A ride through town". The slider is the pedal: it moves the street and rolls both wheels by the real rolling distance. Rejected: a repair-tag pegboard (a card grid in disguise), and a "job ticket" résumé (a timeline in disguise).
The audience: about a minute dragging a slider, then pressing one button at the junction. The button toggles 100 dots, scaled from the injury figure, between before and after the redesign. 38 of them fade out in the after view.
Words: about 105 of a budget of 120. Units over two sentences: 0.
Facts: 10 of 10 present, nothing invented.
- Mira Haddad, mechanic turned planner, Rotterdam
- Spoke & Chain for 7 years
- Roughly 11,000 bikes, her own count
- University at 34
- TU Delft master's
- City of Rotterdam, cycle-lane design
- 14 junctions in 2025
- 38% fewer injuries in the first year, city report
- Saturday repairs for neighbours
- Arabic, Dutch, English
- mira@example.org
The 100 dots are labelled "scaled to 100 for illustration", so the 38% is shown as a proportion and no new data is implied.
Floors: reduced motion removes the only transitions (the dots fading and the lane strip appearing), and the street and wheels move only while you drag. No sound. The bike SVG has an aria-label, all text is real DOM text, and the slider is keyboard-operable. Colours use CSS variables with a dark-mode override.
Checked: one screenshot in a narrow Browser pane, after setting the slider to the junction and pressing the toggle. The scroll, wheel rotation and toggle ran, and the page was readable. I did not look at it at desktop width or in dark mode. The bike is small in the narrow view and the junction card is clipped at the left edge at that slider position.
Retelling: "Her About page is a bicycle you pedal through her life, and at the junction you press a button to make 38 of the 100 injuries disappear."
