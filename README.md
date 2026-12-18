# Open-source contribution record

Pull requests I sent to libraries I use. The record lists the open pull
requests with their issue, head commit and diff, and gives notes and check
results for the pull requests written up below. It is in
[CONTRIBUTIONS.md](CONTRIBUTIONS.md).

**33 open, 163 merged pull requests** (last check: 2026-12-18, 17:59 UTC).

## Best evidence

| Pull request | What changed | Size | State |
|---|---|---|---|
| [BaaRai/ARTEX #1496](https://github.com/BaaRai/ARTEX/pull/1496) | A single host stored as a `cidr` /32 or /128 row is promoted on operator approval, normalized to `ip`, and a legacy twin is removed. | 2 files, +85/−0 | merged |
| [BaaRai/ARTEX #1497](https://github.com/BaaRai/ARTEX/pull/1497) | Seed intents now get a 10-minute floor, a half-run-timeout cap and a task-budget clamp; a live task context logs runner transport timeouts as `sandbox_unavailable` instead of `run_deadline`. | 5 files, +203/−32 | merged after review |
| [jpechaves/steam_api #197](https://github.com/jpechaves/steam_api/pull/197) | Fixed the gemspec description and duplicate metadata, declared `json >= 2.0, < 4`, and moved the CHANGELOG entry under Fixed. | 4 files, +13/−4 | merged after review |
| [zed-industries/gpui #716](https://github.com/zed-industries/gpui/pull/716) | Reopens a window that straddles two displays on the display that holds most of its saved bounds, so a dragged window returns to the correct screen. | 3 files, +38/−14 | merged after review |
| [redis/redis-rb #1421](https://github.com/redis/redis-rb/pull/1421) | Documents that pub/sub needs a dedicated connection, with a subscriber example that waits for the subscription acknowledgement before publishing or unsubscribing. | 1 file, +48/−0 | merged after review |
| [rails/importmap-rails #339](https://github.com/rails/importmap-rails/pull/339) | The CLI now reads every path in `config.importmap.paths`, not only `config/importmap.rb`. Also fixed a test engine that mounted routes twice, which failed 34 CI jobs. | 11 files, +259/−29 | open, all 45 checks pass |
| [tokio-rs/bytes #881](https://github.com/tokio-rs/bytes/pull/881) | Added `Bytes::try_slice`, which returns `None` where `slice` panics. The range check moved into one shared helper and the old panic test was restored. | 3 files, +82/−8 | open, 1,330 tests pass |
| [erkamyaman/rust-anything #1784](https://github.com/erkamyaman/rust-anything/pull/1784) | The analyzer now names the switch that a Java, Kotlin or Ruby shadow reads. | 3 files, +91/−9 | merged after review |
| [erkamyaman/rust-anything #1541](https://github.com/erkamyaman/rust-anything/pull/1541) | The analyzer now sees a call with a space before its parenthesis. | 5 files, +116/−10 | merged after review |
| [console-rs/console #321](https://github.com/console-rs/console/pull/321) | An empty `NO_COLOR` is now treated as inactive, as the spec says. | 3 files, +28/−2 | merged |

## The rest of the record

- **Merged:** `zed-industries/gpui` #716, `redis/redis-rb` #1421 and #1425,
  `jpechaves/steam_api` #196 to #199 and #204 to #208, `BaaRai/ARTEX` #1493,
  #1496, #1497 and #1579; the `rust-anything` batches #2299 to #2315
  (17 pull requests on 13 December), #2349 and #2350 on 14 December, and
  #2485 to #2519 on 16 December; `laravel/rust` #205, #206 and #208;
  `indexmap` #457; `itertools` #1154; plus the earlier `rust-anything` #1541,
  #1542 and #1784, `console` #321, `terminal-table` #155 and three
  documentation fixes in `indicatif`, `dialoguer` and `crossterm`.
- **Open:** the 33 pull requests open at the 17:59 UTC check are listed in
  [CONTRIBUTIONS.md](CONTRIBUTIONS.md#open-pull-requests). The strongest are
  `rails/importmap-rails` #339 and `tokio-rs/bytes` #881 above,
  `sinatra/sinatra` #2207 (allow any host when host protection is disabled),
  `bkeepers/dotenv` #554 (quoted values in a command substitution), and five
  `BaaRai/ARTEX` pull requests under review: #1569 (RTL logical CSS), #1570
  (finding archive), #1577 (template goals), #1580 (lease holder intent
  summary) and #1627 (structured affected URLs). The last review fixes were
  pushed on 17 and 18 December, all five have green CI, and they await re-review.
  Also open: draft `helix-editor/helix` #16566 (opt-in conceal mode; local
  tests pass, no CI checks yet, UI not yet viewed in a terminal). Ten pull
  requests opened on 18 December: six redis-rb split PRs (#1436 to #1441),
  `rails/importmap-rails` #340 (all 45 checks pass), `rails/sprockets-rails`
  #567 and #568, and `matklad/once_cell` #301. Several new PRs still have
  failing or running checks.

## Refresh

Run `python scripts/update_contributions.py` from the repository root with an
authenticated `gh` CLI. It updates the counts, timestamp and open pull request
table from live GitHub data. Selected-work notes are edited by hand.

## Rules I follow

- One purpose per branch and per pull request.
- A fix comes with a test that fails before the change, unless the change is
  documentation only.
- No pull request for an issue that already has one open from this account.
- Every check in `CONTRIBUTIONS.md` was run on the head commit of its branch.
- When a maintainer asks for a change, I answer in that pull request.

## What I build

[`iron`](https://github.com/Bindles/iron) — a backend framework in Rust on tokio
and axum, with resource routing, controllers, an ActiveRecord-shaped ORM,
migrations, ERB views, sessions and CSRF. The README records 3,971 tests and
doc examples in 145 suites (14 December 2026), and the test job is green. See
the [workflow page](https://github.com/Bindles/iron/actions).
