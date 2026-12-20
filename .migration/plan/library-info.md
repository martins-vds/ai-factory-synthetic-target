# Library information

## What this slice delivers

The characterized `/about` response remains unchanged, including its opening hours, lending policy, and contact information. The modernized browser page is served separately at `/ui/about/` using the Tailwind/daisyUI and pinned htmx assets introduced in `LL-01`.

## Anchors

- Source: `GET /about` serves a static page and intentionally has no path to a table; this is a non-data flow, not a graph-enricher gap.
- Target: preserve the characterized `GET /about` response exactly and serve the modernized page at `GET /ui/about/`; neither route accesses a table.

## Acceptance

- All characterized about-page information remains present and usable.
- The `/ui/about/` page follows the approved UI and asset-delivery pattern.
- Browser tests pass through `afs-run`.

## Ticket

- `LL-04` (`afs-migrator`): modernize the public library-information page.
- Blocked by: `LL-03` (shared route composition).

## Spec (amendment)

- `LI-01` (`afs-characterizer`): write the customer spec for `about.page` (`.migration/spec/library-info/`). The page
  has none yet, so its error paths and edge cases aren't defined at the end-to-end level. Record any exchange not
  already recorded into the new `about-edges.json`, then replay every exchange as a spec case.
- Blocked by: nothing (`LL-04` is done).

## Spec follow-ups (amendment)

LI-01's spec (draft PR #227, branch `local/LI-01`) records four answers the built target doesn't give yet, so
its gates can't pass on its own. The follow-ups are stacked on `local/LI-01`: each opens its PR against that
branch, and LI-01's PR merges to `main` once both are in.

- `LI-02` (`afs-characterizer`): mask the run-generated address in the OPTIONS replay case (ADR-0091), and
  change nothing else in the spec. Blocked by: `LI-01` (stacked on its branch).
- `LI-03` (`afs-migrator`): make the target pass every case in `about.page.yaml`, without changing the spec or
  the recordings. Blocked by: `LI-02` (dispatched once LI-02 is merged into `local/LI-01`).

## Shared files

`config/urls.py` extends the route composition introduced by earlier slices.
- `LI-04` (`afs-planner`): the acceptance gates for `LI-ACCEPT2` (run 50637317358) found five endpoints LI-03
  added, owned by no slice. List them in the slice's `entry_points.target`. Blocked by: `LI-03`.

## Response headers (amendment)

LI-AUDIT2 (#243, PR #248) found a surviving mutant on the About page's HEAD branch that no test can kill: tests
and spec cases compare status, media type and body, not the response headers (#247). These two tickets close
that gap. They are stacked like LI-02 and LI-03: LI-06 opens its PR against `local/LI-05`, and LI-05's PR merges
to `main` once LI-06 is in.

- `LI-05` (`afs-characterizer`): record the pinned legacy service's response headers for HEAD and GET on
  `/about` and `/about/`, and add the observable ones to the spec cases. Add new recorded exchanges; don't
  rewrite existing ones (ADR-0077). Blocked by: `LI-04`.
- `LI-06` (`afs-migrator`): make the target pass every case in `about.page.yaml`, with a test that fails on the
  surviving HEAD-branch mutant, without changing the spec or the recordings. Blocked by: `LI-05` (stacked on its
  branch).

