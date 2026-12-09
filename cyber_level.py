"""NSM's national cyber risk level (nasjonalt cyberrisikonivå), shown at the top of every page.

This is NOT live data. NSM has no open API for the level, and GitHub Pages cannot
fetch nsm.no from the browser. So the value is copied by hand from NSM's own
announcement, together with the date and a link, and must be updated when NSM
changes the level.

check_cyber_level.py reads NSM's news feed every third day (a GitHub Action).
If there is no new announcement it sets CHECKED to that day; if there is one,
it opens an issue and the level is changed here by hand.
"""

# NSM's five levels, lowest first. NSM describes MODERAT as the normal state.
SCALE = ["Svært lavt", "Lavt", "Moderat", "Høyt", "Ekstremt høyt"]

CURRENT = "Høyt"                  # must be one of SCALE
SET_ON = "27.10.2026"             # the date NSM raised the level
CHECKED = "07.12.2026"            # last compared with NSM (set by check_cyber_level.py)
SOURCE_URL = "https://nsm.no/aktuelt/nsm-hever-det-nasjonale-cyberrisikonivaet-til-hoyt"

# The measures NSM highlights in that announcement ("21 relevante tiltak fra NSMs
# grunnprinsipper"), copied by hand like the level. They are measure ids from
# nsm_measures.py: all 15 in NSM's priority group 1, plus 6 from group 2.
# The Tiltak page marks them and can show only these. When NSM changes the level,
# check the new announcement and update or empty this list.
MEASURES = [
    "1.2.3", "1.2.4", "1.3.3", "2.1.2", "2.1.9", "2.2.1", "2.2.3", "2.3.1", "2.3.2", "2.3.3",
    "2.3.7", "2.4.1", "2.5.1", "2.6.4", "2.6.5", "2.6.7", "2.9.1", "2.9.3", "3.2.3", "3.2.4",
    "4.1.1",
]


def for_template():
    """Everything base.html needs to draw the banner and its 5-step scale."""
    position = SCALE.index(CURRENT)   # fails loudly if CURRENT is misspelt
    return {
        "scale": SCALE,
        "current": CURRENT,
        "position": position,
        # Above MODERAT (the normal state) the banner uses warning colours.
        "elevated": position > SCALE.index("Moderat"),
        "set_on": SET_ON,
        "checked": CHECKED,
        "source_url": SOURCE_URL,
        "measures": MEASURES,
    }
