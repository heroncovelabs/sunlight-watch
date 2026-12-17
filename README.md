# sunlight-watch

Deterministic, source-anchored public-record diffing, comment-deadline tracking, and the 5-dimension **Public Record Accessibility Index** across local, county, state, and federal jurisdictions.

## Design principles

- **Measure public records, never political leaders.** Every metric evaluates objective document accessibility (machine readability, lead time before meetings, archival permanence, diffability, and machine-readable fee/contract/vote structure).
- **Source-anchored and deterministic.** Every diff links back to the exact official source URL, fetch timestamp, and SHA-256 content hash.
- **Zero runtime dependencies.** Pure Python standard library (`>=3.11`), MIT licensed.

## Initial pilot jurisdictions

- **Local & County:** Village of Tuxedo Park (NY), Town of Tuxedo (NY), Montauk / Town of East Hampton + Suffolk County (NY), Upper West Side / Manhattan CB7 + NYC City Council (NY), Town of Bluffton (SC), Jackson Hole / Town of Jackson + Teton County (WY).
- **State:** New York (`NY`), South Carolina (`SC`), Florida (`FL`), Wyoming (`WY`).
- **Federal:** Congressional districts (`NY-18`, `NY-01`, `NY-12`, `SC-01`, `WY-AL`), Federal Register / Regulations.gov (`RuleClock`), and USASpending.gov (`ContractTrail`).
