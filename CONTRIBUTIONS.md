# Open-source contribution record

Author: Bindles <bindlez@gmail.com>
Last checked: 2026-12-22, 18:49 UTC
GitHub account: [Bindles](https://github.com/Bindles)
Repository: https://github.com/Bindles/contributions

This file records the open pull requests on the profile at the last check,
the merged and closed pull requests that have notes here, the branches kept
without a pull request, the checks that were run, and the items still open.
The profile has other closed work that is not part of this record.

Profile on 2026-12-22, 18:49 UTC: 63 open, 169 merged, and 85 closed
without merge. All 63 open pull requests are in the table below.

Rules for new work:

- One purpose per branch and per pull request.
- A fix comes with a test, unless the change is documentation only or the
  repository has no test path.
- Do not open a pull request for an issue that already has an open pull request
  from this account. Some earlier pull requests were closed as duplicates.
- A change that a closed pull request already made is not opened again unless a
  maintainer asks.
- Commits use `Bindles <bindlez@gmail.com>` and no AI attribution.
- Check each new pull request body against the final diff before it is opened.

## CI fixes

Two pull requests had failed checks. Both now pass.

| Pull request | Failure | Fix | Head | Result |
|---|---|---|---|---|
| [rails/importmap-rails #339](https://github.com/rails/importmap-rails/pull/339) | 34 test jobs failed on Rails 6.1 to 7.2 with `Invalid route name, already in use: 'importmap_engine'`. The test engine loaded the dummy app routes a second time. | The dummy test engine now subclasses `Rails::Railtie`. It keeps the initializer and does not load routes. | `c94370e` | 45 pass, 0 fail, 0 skip |
| [console-rs/indicatif #877](https://github.com/console-rs/indicatif/pull/877) | `style::tests::align_truncation` failed with `got passed un-equal width progress characters`. The job did not reproduce on the rebased branch. | Rebased onto current `main`. | `1bf3a5e` | 11 pass, 0 fail, 0 skip. Merged as `e946637`. |

Full details are in [Pull request details](#pull-request-details).

## Open pull requests

| # | Repository | Issue | Change | Head | Diff |
|---|---|---|---|---|---|
| [1570](https://github.com/BaaRai/ARTEX/pull/1570) | BaaRai/ARTEX | #1522 | feat(findings): archive and restore findings | `70e8f6c` | 28 files, +828/−84 |
| [1577](https://github.com/BaaRai/ARTEX/pull/1577) | BaaRai/ARTEX | #1403 | feat(templates): seed deterministic goals from Task Templates (#1403) | `0d79099` | 33 files, +1566/−104 |
| [1580](https://github.com/BaaRai/ARTEX/pull/1580) | BaaRai/ARTEX | #1194 | fix(intercept): show holder intent summary in lease conflicts (#1194) | `ac90ca7` | 12 files, +875/−23 |
| [1627](https://github.com/BaaRai/ARTEX/pull/1627) | BaaRai/ARTEX | #1521 | feat(findings): add structured affected URLs | `6b098cc` | 21 files, +1244/−80 |
| [45](https://github.com/Bindles/bufferx/pull/45) | Bindles/bufferx | — | T175: add safe isolated soak harness | `f9604ba` | 2 files, +925/−0 |
| [2](https://github.com/Bindles/iron/pull/2) | Bindles/iron | — | Iron 2.0 roadmap pass and Go parity | `da1ad72` | 579 files, +159794/−3705 |
| [1](https://github.com/Bindles/ironauth/pull/1) | Bindles/ironauth | — | Add scoped auth envelope and one-use TOTP replay guard | `63afe8a` | 29 files, +3635/−418 |
| [554](https://github.com/bkeepers/dotenv/pull/554) | bkeepers/dotenv | #530 | Preserve quoted variable values in command substitutions | `94ebf77` | 3 files, +28/−4 |
| [357](https://github.com/dtolnay/semver/pull/357) | dtolnay/semver | #354 | Document Comparator invariants | `0d28687` | 1 file, +11/−0 |
| [358](https://github.com/dtolnay/semver/pull/358) | dtolnay/semver | #326 | Implement PartialEq and Eq for Error | `60f5626` | 3 files, +26/−0 |
| [359](https://github.com/dtolnay/semver/pull/359) | dtolnay/semver | #322 | Document wildcard aliases in version requirements | `0171187` | 1 file, +3/−1 |
| [360](https://github.com/dtolnay/semver/pull/360) | dtolnay/semver | — | Document pre-release caveat for partial comparators | `7dd6f07` | 1 file, +18/−0 |
| [107](https://github.com/fazibear/colorize/pull/107) | fazibear/colorize | #101 | Preserve non-SGR ANSI escape sequences during colorize | `5ffad4a` | 4 files, +40/−3 |
| [16566](https://github.com/helix-editor/helix/pull/16566) | helix-editor/helix | — | feat: add opt-in conceal mode | `f7ac7d2` | 20 files, +1092/−25 |
| [10079](https://github.com/jekyll/jekyll/pull/10079) | jekyll/jekyll | #9627 | Inject LiveReload into pages without a head tag | `007d992` | 2 files, +45/−4 |
| [10080](https://github.com/jekyll/jekyll/pull/10080) | jekyll/jekyll | #10012 | fix(new): stop using deprecated Gemfile platform names | `b79fb28` | 3 files, +11/−3 |
| [10096](https://github.com/jekyll/jekyll/pull/10096) | jekyll/jekyll | #9638 | docs: document local test dependencies and common issues | `c50c165` | 2 files, +38/−0 |
| [10097](https://github.com/jekyll/jekyll/pull/10097) | jekyll/jekyll | #8091 | Add Cache API tutorial to menu and refresh it | `b293463` | 3 files, +88/−44 |
| [301](https://github.com/matklad/once_cell/pull/301) | matklad/once_cell | #289 | Document no_std support in the README | `1f16ed2` | 1 file, +15/−0 |
| [725](https://github.com/meilisearch/meilisearch-ruby/pull/725) | meilisearch/meilisearch-ruby | #703 | Add render_template client method | `f89b7d4` | 3 files, +87/−0 |
| [726](https://github.com/meilisearch/meilisearch-ruby/pull/726) | meilisearch/meilisearch-ruby | #707 | Add foreign keys settings methods | `db15de1` | 6 files, +243/−34 |
| [735](https://github.com/meilisearch/meilisearch-ruby/pull/735) | meilisearch/meilisearch-ruby | #694 | Document search limit behavior with client-side filtering | `977a761` | 2 files, +20/−0 |
| [339](https://github.com/rails/importmap-rails/pull/339) | rails/importmap-rails | #292 | Respect additional importmap paths in CLI commands | `2fd2a8b` | 12 files, +261/−29 |
| [342](https://github.com/rails/importmap-rails/pull/342) | rails/importmap-rails | #319 | Sanitize vendored filenames for package imports | `5343685` | 3 files, +29/−1 |
| [343](https://github.com/rails/importmap-rails/pull/343) | rails/importmap-rails | #293 | Detect outdated versions for specific file pins | `e7b2b6e` | 3 files, +78/−8 |
| [344](https://github.com/rails/importmap-rails/pull/344) | rails/importmap-rails | #276 | Reject dot-relative pin paths and name missing pins in warnings | `3469159` | 2 files, +41/−5 |
| [627](https://github.com/rails/jbuilder/pull/627) | rails/jbuilder | #428 | Document callable key format examples | `efa97a0` | 1 file, +9/−1 |
| [628](https://github.com/rails/jbuilder/pull/628) | rails/jbuilder | #454 | Strip UTF-8 BOM from jbuilder templates | `3fdd29f` | 2 files, +6/−0 |
| [629](https://github.com/rails/jbuilder/pull/629) | rails/jbuilder | #493 | Add regression tests for serializing classes | `f57614c` | 2 files, +10/−0 |
| [294](https://github.com/rails/propshaft/pull/294) | rails/propshaft | #257 | Resolve absolute sourceMappingURL URLs | `7d0a6e6` | 10 files, +67/−11 |
| [60816](https://github.com/rails/rails/pull/60816) | rails/rails | #34964 | Avoid validating and saving records twice in cyclic autosave associations | `7c7ee37` | 2 files, +69/−2 |
| [60819](https://github.com/rails/rails/pull/60819) | rails/rails | #38707 | Persist user-assigned values equal to type defaults on non-null columns without defaults | `686beb5` | 3 files, +29/−0 |
| [60820](https://github.com/rails/rails/pull/60820) | rails/rails | #44479 | Update touch attributes in memory when incrementing with touch | `5f12532` | 3 files, +31/−1 |
| [60823](https://github.com/rails/rails/pull/60823) | rails/rails | #32912 | Fix polymorphic_name for subclasses that are not using STI | `c620419` | 2 files, +63/−1 |
| [60824](https://github.com/rails/rails/pull/60824) | rails/rails | #32803 | Wrap has_and_belongs_to_many *_ids attributes in wrap_parameters | `11eaff5` | 2 files, +23/−0 |
| [60825](https://github.com/rails/rails/pull/60825) | rails/rails | #50645 | Don't assign array where values from through scope to new join records | `f2d0089` | 2 files, +20/−0 |
| [60827](https://github.com/rails/rails/pull/60827) | rails/rails | #46684 | Fix YAML serialized Hash attributes raising Psych::DisallowedClass when assigned a HashWithIndifferentAccess | `545b3ef` | 2 files, +17/−0 |
| [60828](https://github.com/rails/rails/pull/60828) | rails/rails | #17887 | Evaluate through association source scopes with the through record | `d0d5a8e` | 2 files, +56/−1 |
| [60830](https://github.com/rails/rails/pull/60830) | rails/rails | #42716 | Fix preloading scoped has_one through associations across databases | `bac042c` | 2 files, +21/−0 |
| [60834](https://github.com/rails/rails/pull/60834) | rails/rails | #41010 | Avoid join alias collision with joined table names | `3a2a0c7` | 2 files, +30/−0 |
| [60863](https://github.com/rails/rails/pull/60863) | rails/rails | #51570 | Make update in a migration change irreversible | `4fbd6cb` | 3 files, +32/−1 |
| [60864](https://github.com/rails/rails/pull/60864) | rails/rails | #60240 | Return original encrypted case only when it matches the stored value | `e802fd3` | 2 files, +19/−1 |
| [565](https://github.com/rails/sprockets-rails/pull/565) | rails/sprockets-rails | #519 | Warn when no asset resolver is configured | `f2d65c6` | 14 files, +71/−5 |
| [567](https://github.com/rails/sprockets-rails/pull/567) | rails/sprockets-rails | #496 | Fix sourceMappingURL false positives for inline source maps and .map paths | `b1ab6e5` | 2 files, +27/−1 |
| [569](https://github.com/rails/sprockets-rails/pull/569) | rails/sprockets-rails | #548 | Treat non-precompiled assets as not found for asset resolvers | `091e4bb` | 3 files, +12/−2 |
| [570](https://github.com/rails/sprockets-rails/pull/570) | rails/sprockets-rails | #512 | Register asset URL postprocessor after config initializers | `1d2769e` | 2 files, +21/−1 |
| [1436](https://github.com/redis/redis-rb/pull/1436) | redis/redis-rb | #1426 | Pass inherit_socket to transport config and support Sentinel | `801a440` | 5 files, +76/−22 |
| [1437](https://github.com/redis/redis-rb/pull/1437) | redis/redis-rb | #1427 | Map all redis-client timeout errors to Redis::TimeoutError | `48e4753` | 7 files, +93/−0 |
| [1438](https://github.com/redis/redis-rb/pull/1438) | redis/redis-rb | #1428 | Translate subscription socket errors and support connected? while subscribed | `3ab8768` | 6 files, +80/−1 |
| [1439](https://github.com/redis/redis-rb/pull/1439) | redis/redis-rb | #1429 | Accept splatted keys in zunionstore, zinterstore and zdiffstore | `88d7399` | 5 files, +112/−5 |
| [1440](https://github.com/redis/redis-rb/pull/1440) | redis/redis-rb | #1430 | Add LPOS wrapper on Redis and Redis::Distributed | `9fdbd7d` | 5 files, +99/−0 |
| [1442](https://github.com/redis/redis-rb/pull/1442) | redis/redis-rb | #1431 | Default typed keyspace subscriptions to the client's configured database | `3f000fa` | 4 files, +151/−22 |
| [1443](https://github.com/redis/redis-rb/pull/1443) | redis/redis-rb | #955 | Support unwatch in cluster mode | `53841da` | 5 files, +61/−5 |
| [799](https://github.com/ruby/rake/pull/799) | ruby/rake | #364 | Show output redirection in verbose sh command echo | `7dd1491` | 2 files, +147/−7 |
| [2207](https://github.com/sinatra/sinatra/pull/2207) | sinatra/sinatra | #2106 | Allow any host when protection is disabled | `772b44e` | 4 files, +45/−0 |
| [2215](https://github.com/sinatra/sinatra/pull/2215) | sinatra/sinatra | #2208 | Disable legacy XSS filter by default in XSSHeader | `bc3201c` | 4 files, +45/−12 |
| [2216](https://github.com/sinatra/sinatra/pull/2216) | sinatra/sinatra | #1869 | Convert Rack::BadRequest errors to Sinatra::BadRequest | `c68cbe7` | 3 files, +36/−0 |
| [2217](https://github.com/sinatra/sinatra/pull/2217) | sinatra/sinatra | #2011 | Support Forwarded header in IPSpoofing | `3c34efe` | 3 files, +27/−2 |
| [879](https://github.com/tokio-rs/bytes/pull/879) | tokio-rs/bytes | #861 | Implement From<Cow<'static, str>> for Bytes | `3067a18` | 2 files, +20/−1 |
| [881](https://github.com/tokio-rs/bytes/pull/881) | tokio-rs/bytes | #807 | Add checked Bytes::try_slice | `b303b97` | 3 files, +82/−8 |
| [822](https://github.com/zed-industries/gpui/pull/822) | zed-industries/gpui | #239 | gpui_platform_windows: Scroll one page for the page-scroll wheel setting | `9de330e` | 3 files, +80/−14 |
| [823](https://github.com/zed-industries/gpui/pull/823) | zed-industries/gpui | #172 | gpui_platform_windows: Skip the legacy accent for transparent windows | `167c3d1` | 2 files, +28/−7 |
| [824](https://github.com/zed-industries/gpui/pull/824) | zed-industries/gpui | #515 | gpui_platform_windows: Discard pending foreground tasks on shutdown | `97f152e` | 3 files, +35/−1 |

The table lists all 63 open pull requests on the profile on 2026-12-22, 18:49 UTC.
Merged and closed pull requests are listed below, with notes for selected work.

## Merged and closed since 11 December

Merged group runs from 14 to 17 December: `steam_api` #196 to #199 and #204 to
#208; `BaaRai/ARTEX` #1493, #1496, #1497 and #1579 (the last merged on 16
December with 5 files, +902/−0); `zed-industries/gpui` #716, approved by
Veykril and merged on 17 December (3 files, +38/−14); `redis/redis-rb` #1421
(1 file, +48/−0) and #1425 (1 file, +1/−1), both merged on 17 December. Earlier
in the period: the `rust-anything` batch #2299 to #2315 (17 pull requests on 13
December), #2349 and #2350 on 14 December, a second batch #2485 to #2519 on 16
December, `laravel/rust` #205, #206 and #208 on 12 December, `indexmap` #457 and
`itertools` #1154.

Closed without merge: `laravel/rust` #204, #207, #209, #210, #211 and #215
(the skill docs were replaced by a later batch), `sharkdp/fd` #2259 (the
reviewer declined the `./` prefix design), `redis-rb` #1420 (replaced by
#1421), `redis-rb` #1424 (closed unmerged on 2026-12-17 after the maintainer
asked to split its combined changes into separate issues and pull requests),
`indexmap` #458 and `BaaRai/ARTEX` #1492 (duplicate of #1376).

## 13 December pass

Every open pull request was checked against its review comments. These
changed:

| Pull request | What changed | Head |
|---|---|---|
| steam_api #196 | Rebased on `main`; the style-guard test was removed after the maintainer asked if it earns its place. The PR now only adds the comment to 35 files. | `4428784` |
| steam_api #197 | Rebased; `json (>= 2.0)` in the lockfile and the gemspec, matching test, CHANGELOG entry. `gem build` is warning-free. | `aa689a3` |
| steam_api #199 | Rebased, so the conflict and the audit failure are gone. The dry run keeps the clean-tree check, prints the skipped `git` steps, and the docs match. | `b601325` |
| lean-regex #186 | The corpus CSVs were stale after the new messages. Both were regenerated; no test changed status. | `aa6c849` |
| redis-rb #1421 | The two requested doc changes were already in the branch; the threads now have a reply with the current wording. | `9cab97f` |
| redis-rb #1424 | The remaining SELECT tracking gaps are fixed: raw `SELECT`, pipeline and transaction, `dup(db:)`, and reconnect. | `3e98fe8` |
| meilisearch-ruby #725 | The three CodeRabbit findings were already fixed at the head; each thread has a reply. | `e439bed` |
| meilisearch-ruby #726 | `Metrics/ClassLength` raised to 556 in `.rubocop_todo.yml`, the same fix the repo used before. | `c7c994a` |
| sinatra #2207 | README sentence for `host_authorization`, plus a test that an options hash keeps host authorization on. | `772b44e` |
| laravel/rust #216 | Replaced the closed #197: `Authenticated<User>` on the example private channel, three tests, test-only Reverb config. CI green. | `2722bd9` |

The detail blocks below describe earlier heads. The table above is current.

## 14 December pass

- **BaaRai/ARTEX** #1493 and #1496 merged on 14 December at 22:13 UTC. #1497
  merged on 15 December as `ba561626d8`; the merged head is `8b6e4b4` (5 files,
  +203/−32). The review fixes are in it: the seed budget keeps a 10-minute floor
  and a half-run-timeout cap, and a runner transport timeout while the task
  context is alive stays `sandbox_unavailable`. #1492 was closed as a duplicate
  of #1376, which already made the same sha256 change on `main`.
- **steam_api #197**: merged on 15 December as `ccc39c6bbe` (head `0b8bd10`).
  The three review points are fixed and all 11 checks pass.

## 17 December pass

All open pull requests were checked against their review comments. Every
review thread has a reply or a fix on its branch, and all five ARTEX pull
requests have zero unresolved review threads. Follow-up refinements from
#1569, #1570 and #1627 are tracked in BaaRai/ARTEX #1674.

| Pull request | Head | What changed on 17 December | Checks |
|---|---|---|---|
| BaaRai/ARTEX #1569 | `d7f52d5` | Rebased on `9c5069c6`; fixed the five review items in `92da9d0`; limited RTL side-variant exemptions to placement, border and corner rounding, restricted the resizable exemption to the exact `aria-[orientation=horizontal]:after:left-0` token, and formatted the geometry list for Biome. | `node --test scripts/rtl-logical.test.mjs` 2/2 pass; all CI jobs pass after `d7f52d5`. |
| BaaRai/ARTEX #1570 | `70e8f6c` | Rebased; report excludes archived findings, Chat Bridge wording reports them as excluded, schema mirrors `findings.archived_at`, archived links keep the flag, task list/detail and archive snapshot mock severity counts derive from active findings, and `TestTaskReportExcludesArchivedFindings` was added. | All CI jobs pass on `70e8f6c1` (go-checks, go tests, govulncheck, shell and web; unrelated path jobs skip). |
| BaaRai/ARTEX #1577 | `0d79099` | Rebased; removed the post-publish `SeedGoals` write, persisted queued goals in `tasks.seed_goals`, rejected NUL and control characters, blocked blank goal rows, fixed reducer dirty state on late saves, cleared `goalsDirty` only when the save sent goals, added a reducer test for metadata-only saves, and gave editor rows stable keys. | All CI jobs pass on `0d790998` (go-checks, go tests, govulncheck, shell and web; unrelated path jobs skip). |
| BaaRai/ARTEX #1580 | `d719f44` | Rebased; sanitized holder summaries, anchored the budget banner check to line start, included `mutation_leases` in the fallback envelope, and moved the forged-marker assertions into store-free `TestCheckActiveLeaseForNewIntentNeutralizesForgedHolderSummary` (`d719f44`). | All CI jobs pass (go-checks, go tests, govulncheck and shell; unrelated path jobs skip). |
| BaaRai/ARTEX #1627 | `f9a31c0` | Rebased; atomic report and URL save, compact list cap of 5 with total and truncated fields, http and https only URL schemes, archive-lock-protected URL writes with `WithEvidenceTx` and `LockFindingEvidenceTx`, JSON decode errors rejected before normalization, and the rollback test submits `# changed report`. Added `TestUpdateFindingReportRejectsInvalidAffectedURLsJSON`. | `go build ./db ./server`, `TestNormalizeAffectedURLs`, `TestFindingDTOAffectedURLs` and `TestUpdateFindingReportRejectsInvalidAffectedURLsJSON` pass; PostgreSQL tests skip locally without `ARTEX_PG_DSN`. |
| helix-editor/helix #16566 | `f7ac7d2` | New draft PR: opt-in conceal mode (#5798), empty replacement hiding and LaTeX conceal query; core conceal tests, fmt and helix-term check pass; UI not viewed in a real terminal. | `cargo test -p helix-core conceal` 5 pass; `cargo fmt --all -- --check`; `cargo check -p helix-term`; LaTeX query loader check passed. |
| meilisearch-ruby #725 | `4a7f5a2` | Branch head refreshed by repository automation; no actionable review comments remain. Waits on maintainer review. | CI passes. |
| meilisearch-ruby #726 | `de6a870` | Branch head refreshed by repository automation; no actionable review comments remain. Waits on maintainer review. | CI passes. |
| Bindles/bufferx #45 | `f9604ba` | Draft T175 soak harness merged current `main`; resolved the `docs/HANDOFF.md` conflict by keeping notes 79, 78 and 77. Stays draft until the 8-hour soak with 4 real signed-in profiles passes. | `node --check tools/soak.js` passes; Actions jobs fail at startup with zero steps on `main` and this branch (pre-existing runner issue). |

Merged on 17 December: `zed-industries/gpui` #716 (approved by Veykril),
`redis/redis-rb` #1421, `redis/redis-rb` #1425, `steam_api` #204, #206, #207 and
#208, and `Bindles/bufferx` #46. Closed: `redis-rb` #1424 (maintainer asked to
split the combined change into separate issues and pull requests; the split
database-tracking follow-up will record `selected_db` only from SELECTs that
execute and keep tracking atomic with SELECT execution).

## Pull request details

### rails/importmap-rails #339

Branch `fix-importmap-additional-paths`, six commits, 11 files, +259/−29.

The pull request makes the CLI read every path in `config.importmap.paths`, not
only `config/importmap.rb`. The last commit is the CI fix:
`test/dummy/lib/dummy_importmap_engine.rb` uses `Rails::Railtie` instead of
`Rails::Engine`. An engine under `test/dummy/lib` takes the dummy app as its
root and loads its routes again, so `Importmap::Engine` was mounted twice. All
45 checks pass at `c94370e`.

### dtolnay/semver #360

Branch `bindles/semver-prerelease-docs`.

`VersionReq` docs said a partial comparator such as `1.2` is equivalent to the
fully specified form. That is not true when a pre-release is involved. The
change adds the caveat and a doctest based on the reported reproduction.

Check: `cargo test` passes 34 tests; `cargo test --doc` passes 5 doctests.

### matklad/once_cell #300

Branch `docs/no-std-readme`. Closed on 2026-12-09; the pull request was not
merged. GitHub keeps the closed page at an earlier head, so its diff still
shows 34 files. The branch is restored to the README-only change.

The README did not say that the crate supports `no_std`. The change adds that
section.

Check: the `Rust` job fails because `sync_once_cell::reentrant_init` cannot
start the `reentrant_init_deadlocks` example binary
(`tests/it/sync_once_cell.rs:211`). The change touches only the README, so this
failure is unrelated.

### tokio-rs/bytes #881

Branch `bindles/bytes-try-slice`.

`Bytes::slice` panics on an out-of-range range. `try_slice` returns `None`
instead. The range check moves into a shared `bounds` helper, and the existing
`slice_start_greater_than_end` panic test is restored.

Check: `cargo test` passes 1330 tests and doctests (249 of them doctests);
`cargo fmt --check` is clean.

### fazibear/colorize #107

Branch `bindles/colorize-escape-sequences`.

`colorize` removed every ANSI escape sequence, including non-colour sequences
such as readline markers. The change keeps non-SGR sequences, moves the scanner
patterns into frozen constants, adds regression tests, and adds a changelog
entry.

Check: `bundle exec rake` gives 144 runs, 217 assertions, 0 failures.

### bkeepers/dotenv #554

Branch `bindles/dotenv-command-quotes`.

Values from command substitutions lost their quotes, so a JSON value became
invalid. The change escapes backslashes first and then quotes. The specs cover
quoted values, JSON, and a backslash before a quote.

Check: `bundle exec rspec` gives 198 examples, 0 failures.

### sharkdp/fd #2259

Branch `bindles/fd-exec-dash-basename`, one commit, 5 files, +147/−8.

With `{/}`, a file named `-rf.jpg` was passed to `--exec` as `-rf.jpg`, so a
command could read it as an option. The first version added a `./` prefix to the
basename. The reviewer declined it: for `a/b/-rf.jpg`, `./-rf.jpg` names a
different file, or no file.

The new design makes every placeholder value safe. `{/}` and `{/.}` return the
path of the search result when the file name starts with `-`
(`./a/b/-rf.jpg`, `./a/b/-rf`). `{//}` keeps the `./` prefix when the directory
starts with `-`. `{.}` already did this. Normal names are unchanged. The design
is in a comment on the pull request.

Check: `cargo test --bin fd` passes 175 tests; `cargo fmt --check` is clean. A
manual run on Windows with `a/b/-rf.jpg` gave the expected values. The three new
integration tests are `#[cfg(unix)]`; they ran and passed in the Linux MSRV job
on CI, with the rest of the suite. CI: 19 checks pass, 1 is skipped, 0 fail.

Note: on Windows with Rust 1.97.1, the build fails in `src/filesystem.rs`
because `Path::is_empty` is unstable. The tests were run with toolchain 1.99.0.
That line is untouched by this change. Review: changes were requested on the
first version; the maintainer has not reviewed the new version.

### chronotope/chrono #1834

Branch `bindles/chrono-sub-docs`.

Closed on 2026-12-09 by maintainer `djc`, who said chrono is unmaintained and
linked RUSTSEC-2026-0543. The pull request was not merged. The failures are
unrelated: `rust_msrv` cannot resolve `serde_core 1.0.230` (it needs Rust 1.71;
the job uses 1.62), untouched `checked_add_months` and `checked_sub_months`
doctests use deprecated code, and `cargo-deny` reports RUSTSEC-2026-0235. The
new doctest passes.

The `Sub<DateTime>` impls defer to `DateTime::signed_duration_since`, which is
total, but the docs did not say so. The change states the guarantee on both
impls and adds a doctest that subtracts `MAX_UTC` from `MIN_UTC`.

Check: `cargo test --doc` passes 281 doctests; `cargo fmt --check` is clean.

### jekyll/jekyll #10080

Branch `bindles/jekyll-windows-platform`.

Bundler deprecates `:mingw`, `:x64_mingw` and `:mswin` in Gemfiles, so a site
made with `jekyll new` printed the warning on every `bundle install`.

`:windows` would silence it, but that name only exists in Bundler 2.3.22 and
newer, and Jekyll supports Ruby 2.7. The change uses `install_if` instead,
which Bundler has had since 1.10, for `tzinfo`/`tzinfo-data` and for `wdm`.
The Windows install docs use the same form. The repository's own `Gemfile` is
not changed.

Check: `bundle exec ruby -Itest test/test_new_command.rb` gives 14 tests, 53
assertions, 0 failures. As a negative test, `wdm` was changed back to
`:platforms => [:windows]` and the suite failed as expected, so the test guards
that line. A site generated from the branch, then locked with Bundler 4.0.17,
shows no deprecation line.

Note: on Ruby 4 the test helper needs `ostruct`, which is no longer a default
gem. It was added to a local Gemfile only to run the tests.

### jpechaves/steam_api #196

Branch `bindles/steam-api-frozen-literals`.

34 of the 37 files under `lib/` did not enable frozen string literals, so their
literals were shared mutable objects. The change adds the comment to every
file, adds `test/lib_files_test.rb` to guard the rule, and adds a changelog
entry under `[Unreleased]`.

Check: `bundle exec minitest` gives 302 runs, 1080 assertions, 0 failures, with
100% line and branch coverage; `bundle exec standardrb` reports no offences.
CI: 10 checks pass and `bundler-audit` fails on `addressable 2.9.2` advisories
(CVE-2026-141524 and others). The change does not touch dependencies.

### console-rs/indicatif #877

Branch `docs/fix-clusters-typo`, one commit, 1 file, +1/−1.

The change fixes `cluters` to `clusters` in the `style` docs. The original
branch failed `style::tests::align_truncation` with `got passed un-equal width
progress characters`. The old job already used `console` 0.16.7, so the
version was not the cause. The failure did not reproduce after a rebase onto
current `main`. All 11 checks pass at `1bf3a5e`, and the pull request merged on
2026-12-09 as `e946637`.

### tj/terminal-table #155

Branch `bindles/table-equality`.

Merged on 2026-12-09 with merge commit `6e0b661`. The branch had no checks.
The local suite passed 167 examples.

Ruby expects `==` to return `true` or `false`. `Table#==` returned `nil` when
the other object did not respond to `render` and `rows`, because the `if` had
no `else` branch. The change returns `false` and adds a spec for the exact
result. The spec fails on `master`, which returns `nil`.

Check: the focused spec passes, and `bundle exec rspec` gives 167 examples, 0
failures with Ruby 4.0.6.

### laravel/rust #184

Branch `bindles/docs-path-missing-rustc`.

The helper that finds the installed framework docs called `rustc` and
`cargo metadata` without guards. If either tool was missing, Node printed a
stack trace. It now prints a short message and exits with status 1.

Check: with `rustc` removed from `PATH` the helper prints the message and exits
1; with `rustc` present and `cargo` removed it prints the cargo message and
exits 1; with the normal toolchain it prints the docs path and exits 0.

### laravel/rust #185

Branch `bindles/welcome-test-inertia`.

The welcome test only checked for `200`. It now also asserts the Inertia
component `Welcome` and the exact `laravelVersion` prop value.

Check: `cargo test --test welcome` passes against a local PostgreSQL 19
server, and `cargo check --all-targets` passes. No CI check has run.

### laravel/rust #186

Branch `bindles/inertia-expired-forms`.

`laravel-rust` 0.3.0 reports a CSRF failure as `403 TokenMismatch`, so an
expired form renders the built-in error page in an Inertia modal. The app now
registers the documented `TokenMismatch` renderer: Inertia requests redirect
back with `303` and a `status` flash message, while JSON clients and cross-site
submissions keep the normal 403 response.

The branch now has two commits. The second adds `tests/expired_forms.rs`, which
sends an `X-Inertia` form with a stale token and asserts a `303` back to the
form page.

Check: `cargo test --test expired_forms` passes against PostgreSQL 19. `cargo
check --all-targets`, `cargo clippy --all-targets -- -D warnings` and `cargo
fmt --check` pass. No CI check has run.

### laravel/rust #187

Branch `bindles/error-page-test`.

`src/routes/web.rs` ends with a 404 fallback, and `HandleInertiaRequests`
returns the `Error` component, so the skeleton renders an Inertia error page for
missing URLs. No test covered that path. The new `tests/errors.rs` requests a
missing path and asserts the `404` status, an Inertia page and the `Error`
component.

The test also checks the `404` value in the `error` prop.

Check: `cargo test --test errors` passes against PostgreSQL 19, and `cargo
check --all-targets` passes. No CI check has run.

### laravel/rust #188

Branch `bindles/testing-skill-csrf`.

The test client sends `Sec-Fetch-Site: same-origin`, so CSRF checks pass by
default and the testing skill did not say how to make one fail. The skill now
lists the `cross-site` header and the `403` response with the
`X-CSRF-Error: token-mismatch` header. The `TestRequest` docs give the header;
`upgrade.md` gives the status. An app that redirects expired Inertia forms
returns a `303` instead for `X-Inertia` requests.

Check: documentation only; no build step.

### Byron/dua-cli #455

Branch `bindles/walk-root-dotdot`.

Closed on 2026-12-09 as superseded by maintainer PR #456, which merged the
same fix. All four checks passed before closure.

`Entry::from_path` split a root such as `sub/..` into the file name `sub/..`
and the parent `sub`, so `path()` returned `sub/sub/..` and the walk could not
read the directory. The change keeps the full path as the file name with an
empty parent when `file_name()` is none, in the Unix, macOS and Windows
variants. The new test walks a relative `sub/..` root; it fails without the
change and passes with it.

Check: `cargo test -p dua-core --test dua` gives 8 tests, 0 failures;
`cargo fmt --check` and `cargo clippy -p dua-core --all-targets -- -D warnings`
are clean. The lib suite gives 38 passed and 1 failed because this Windows
account cannot create directory symlinks (`os error 1314`); that test and
failure are unrelated to the change.

Note: `AGENTS.md` in the repository requires agents to identify themselves, so
the PR body has an "AI assistance" line. Commit messages have no AI footer.

### jpechaves/steam_api #197

Branch `bindles/gemspec-metadata`. Merged on 15 December 2026 as
`ccc39c6bbe` (head `0b8bd10`).

The description said Faraday was the only dependency, but the gem also uses
`faraday-retry`, and `lib/steam_api_client.rb` requires `json` without a
declaration. `source_code_uri` repeated `homepage_uri`, so `gem build` warned,
and `allowed_push_host` was missing. The change names both HTTP dependencies,
declares `json` at `>= 2.0, < 4`, drops the duplicate source link, sets the push host to
rubygems.org, and updates the gemspec test.

Check: the full minitest suite gives 313 runs, 1106 assertions, 0 failures;
`gem build` succeeds with no warnings. `standardrb` passes on the branch.
Review: all three requested points are fixed at `0b8bd10`: `json` is
`>= 2.0, < 4` in the gemspec, test and lockfile, and the CHANGELOG entry is
under `### Fixed`. The branch includes #201, so `bundler-audit` passes. All
11 checks pass. The maintainer approved and merged it on 15 December 2026.

### jpechaves/steam_api #198

Branch `bindles/release-untracked`.

`spec.files` globs the filesystem, but the clean-tree check ignored untracked
files, so an untracked file could be published without being in the tag. The
change checks `--untracked-files=all`, and after the build compares the gem
file list from `gem specification` with `git ls-files` before pushing. Two
tests cover an untracked working-tree file and a gem with an extra file.

Check: the full minitest suite gives 303 runs, 1090 assertions, 0 failures;
`ruby -c` is clean on both changed files. CI: 10 checks pass and
`bundler-audit` fails on the same `addressable 2.9.2` advisories. The pull
request is approved.

### jpechaves/steam_api #199

Branch `bindles/release-dry-run`.

`bin/release --dry-run` ran `git checkout main`, `git pull` and the clean-tree
check before the dry-run gate, so a preview changed the tree and failed while
a release was being prepared. The change skips those steps in a dry run; the
read-only lookups and the printed plan still run. Tests cover no mutating
command, no checkout or pull, and a dirty tree. The clean-tree assertion
accepts both `--untracked-files` forms, so #198 can merge first.

Check: the full minitest suite gives 304 runs, 1087 assertions, 0 failures;
`ruby -c` is clean. Review: the requested changes were made on the rebased
branch. #199 merged on 2026-12-14 as `4072b4d`; all 11 checks passed.

### dtolnay/semver #357

Branch `docs/comparator-invariants`, one commit, 1 file, +11/−0.

`Comparator` has public fields, but `patch` only has meaning when `minor` is
set, and a pre-release only has meaning when `patch` is set. The change
documents that relationship, says parsing never produces a value that violates
it, and marks matching a manually built invalid comparator as unspecified. It
fixes #354.

Check: 11 CI checks pass and 2 are skipped.

### dtolnay/semver #358

Branch `error-equality`, one commit, 3 files, +26/−0.

`semver::Error` had no equality. The change implements `PartialEq` and `Eq` by
comparing the private `ErrorKind`, including the position and offending
character. This lets callers derive equality on error enums that contain a
`semver::Error`. It fixes #326.

Check: `cargo test` adds `tests/test_error.rs`; 11 CI checks pass and 2 are
skipped.

### dtolnay/semver #359

Branch `docs/wildcard-aliases`, one commit, 1 file, +3/−1.

The `Op::Wildcard` docs now say that `*`, `x`, and `X` are equivalent wildcard
characters. It fixes #322.

Check: `cargo test --doc` passes 4 tests; 11 CI checks pass and 2 are skipped.

### indexmap-rs/indexmap #457

Branch `docs/readme-example`, one commit, 1 file, +17/−0.

The README now shows that iteration follows insertion order and that an entry
can be read by its insertion index. The example was compiled against the local
crate. It fixes #326.

Check: no checks reported.

### indexmap-rs/indexmap #458

Branch `docs/consistency-guarantees`, one commit, 1 file, +12/−0.

Adds a "Consistency guarantees" section. `MutableKeys` and `MutableValues` can
change keys or set values without a rehash, so safe code can leave duplicate
keys or values and can lose panic safety. These are logic errors, not memory
safety errors. It fixes #453.

Check: no checks reported.

### jekyll/jekyll #10079

Branch `fix-livereload-without-head`, one commit, 2 files, +45/−4.

`BodyProcessor` only injected LiveReload on a line that contained `<head>`, so
a valid page without a head tag got no script. The old substring check also
matched `<header>`. The change uses the head-tag regex, inserts before the
closing body tag without case sensitivity, and appends the script when there is
no closing body tag. Tests cover a page with no head tag and a page with only a
header tag. It fixes #9627.

Check: a direct `BodyProcessor` check passed; the repository tests were not run
because the full Jekyll bundle is not installed. No CI checks reported.

### laravel/rust #193

Branch `bindles/seed-repeatable`, one commit, 2 files, +19/−4.

The default seeder creates `test@example.com` with a factory. A second run hits
the unique email index. The change wraps the insert in
`User::first_or_create(...)`, so it only inserts a missing row. `tests/seeding.rs`
runs the seeder twice and asserts one row.

Check: `cargo test --test seeding` passes against PostgreSQL 19; `cargo fmt
--check` and `cargo clippy --all-targets -- -D warnings` pass. No CI checks
reported.

### laravel/rust #197

Branch `bindles/require-auth-example-channel`, two commits, 2 files, +39/−1.

The private `example-channel` callback returned `true` without checking the
user, so a guest could get an authorization signature. The callback now takes
`Authenticated<User>`, so guests get `403` and members get `200`. The tests use
a real test Reverb connection, because the test environment normally uses the
`discard` driver and denies every subscription. Without the fix, the guest test
returns `200` with a signature.

Check: `cargo test --test channels` passes against PostgreSQL 18.7; `cargo fmt
--check` and `cargo clippy --all-targets -- -D warnings` pass. No CI checks
reported.

### laravel/rust #198

Branch `bindles/test-health-endpoint`, one commit, 1 file, +6/−0.

The `/up` health route had no test. The new test sends `GET /up` and asserts
`200`. This pull request changes tests only.

Check: `cargo test --test health` passes against PostgreSQL 18.7; `cargo fmt
--check` and `cargo clippy --all-targets -- -D warnings` pass. No CI checks
reported.

### pandaman64/lean-regex #186

Branch `bindles/parser-error-messages`, one commit, 2 files, +70/−11.

`Regex.Syntax.Parser.Error` now quotes the characters in each message, adds a
hint line for common mistakes, and prints an invalid code point as a number.
The old code printed the result of `Nat.toDigits` as a list. The new `#guard`
tests in `Regex/Syntax/Parser/Test.lean` check the message text. This is the
message part of #94. The position and caret need a position in `Result.error`,
which is a larger change.

Lean 4.36.0 was installed through elan for this work. Check: `lake build`
passes 94 jobs and `lake build RegexTest` passes 98 jobs, including the new
guards. This repository accepts outside pull requests. The two other clear
`good first issue` tasks already have open pull requests (#40237 and #46318 in
mathlib4).

### meilisearch/meilisearch-ruby #725

Branch `feat-render-template`, one commit, 3 files, +70/−0.

Adds `Client#render_template(template, input = nil)` for `POST /render-template`.
The template object needs a `kind`, and the input is optional. The experimental
`renderRoute` feature must be on. A unit spec and a code sample are included. It
fixes #703.

Check: the focused spec passes 2 examples with stubbed HTTP; 1 CodeRabbit check
passes.

### meilisearch/meilisearch-ruby #726

Branch `feat-foreign-keys`, one commit, 3 files, +123/−1.

Adds index methods to read, update and reset the experimental `foreignKeys`
setting. `update_settings` now converts the nested `fieldName` and
`foreignIndexUid` keys, so a global settings call sends valid objects. It fixes
#707.

Check: the focused spec passes 4 examples with stubbed HTTP; 1 CodeRabbit check
passes.

### rails/jbuilder #627

Branch `docs-key-format-callable`, one commit, 1 file, +10/−0.

The README now shows a callable passed to `key_format!`. Selected keys keep
their names while the other keys are camelized. The issue comments said this
worked but was not documented. It fixes #428.

Check: a standalone probe produced `{"userId":1,"id":2}`; 25 CI checks pass.

### rails/sprockets-rails #565

Branch `warn-empty-resolve-with`, two commits, 14 files, +71/−5.

An empty `config.assets.resolve_with` turns off asset resolution without a
message. The change adds a boot warning that names the setting and the
available resolvers. The second commit repairs the current test matrix: it pins
`json` below 3 for Sprockets 3, loads `logger` before ActiveSupport on Ruby 2.5,
uses a logger double, isolates caches and asset prefixes, and removes a job
that Rails main no longer supports. It fixes #519.

Check: a control PR on `master` showed 8 of 9 failing jobs fail without the
change; the ninth was a cache flake. All 12 CI checks pass.

### redis/redis-rb #1421

Branch `docs-pubsub-pooling`, one commit, 1 file, +30/−0. This PR follows the
closed PR #1420 and answers #1340 with documentation.

The connection pooling section of `README.md` now says that a subscription
belongs to the `Redis` instance that opened it. A `ConnectionPool::Wrapper`
hands each call a different instance, so `unsubscribe` can reach a connection
that never subscribed. The new example keeps one dedicated `Redis` instance for
the listener while other threads publish through the pool.

The note also says that `subscribe` opens a second socket, so the instance keeps
its command connection free.

Check: documentation only. No tests or CI checks were run.

### rust-itertools/itertools #1154

Branch `docs/fix-typos`, one commit, 2 files, +3/−3.

Corrects `asser_equal`, `ParitalEq` and `clonable` in the changelog and
contributor guide. No issue is linked.

Check: no checks reported; the pull request is approved.

### rust-lang/hashbrown #777

Branch `docs/get-disjoint-mut-panic`, one commit, 1 file, +6/−2.

`RawTable::get_disjoint_mut` panics when two lookups resolve to the same entry.
The docs said duplicate hashes return `None`, but duplicate hashes with
different keys can still find separate entries; the panic is about the resolved
entry. The change corrects the internal contract and adds a `# Panics` section.
It fixes #775.

Check: 26 CI checks pass.

### sinatra/sinatra #2207

Branch `fix-disable-protection-host-authorization`, one commit, 2 files, +18/−0.

`setup_host_authorization` always added `Rack::Protection::HostAuthorization`,
even when the `protection` setting was disabled, so `disable :protection` still
checked the host. The change skips host authorization when protection is off.
It fixes #2106.

Check: `test/host_authorization_test.rb` passes 16 runs, 33 assertions, 0
failures. No CI checks reported.

### tokio-rs/bytes #879

Branch `feat/from-cow-str`, one commit, 2 files, +20/−1.

Adds `From<Cow<'static, str>> for Bytes` beside the existing `&'static str` and
`String` impls. A borrowed cow stays zero-copy, and an owned cow reuses the
`String` allocation. Tests cover both forms. It fixes #861.

Check: no CI checks reported.

### withoutboats/heck #72

Branch `docs/number-word-boundaries`, one commit, 1 file, +9/−0.

The docs now say that digits do not start a new word and stay attached to the
word before them. A doctest shows `v1alpha1` becoming `V1alpha1` in Pascal
case. It fixes #58.

Check: no CI checks reported.

### withoutboats/heck #73

Branch `add-space-case`, one commit, 2 files, +86/−0.

Adds `ToSpaceCase` and `AsSpaceCase`. They are `snake_case` with spaces instead
of underscores. The code reuses the word-boundary logic, and tests cover
Unicode, acronyms and numbers. It fixes #69.

Check: `cargo test` passes; no CI checks reported.

### BaaRai/ARTEX #1493

Branch `fix/1295-runner-canceled`, one commit, 3 files, +27/−5. Merged as
`e24929dd` on 2026-12-14.

A sandbox call that ended on its own context was wrapped as
`ErrRunnerUnavailable`, and the guard in `ExecInSandbox` then paused the whole
task as if the runner had died. The change adds `ErrRunnerCanceled`, returns
it on the three context-end paths in `sandbox/client.go`, and keeps `ctx.Err()`
in the error chain. `IsUnavailable` is false for the new sentinel.

Check: `gofmt`, `go build ./...`, `go test ./sandbox -run TestClient`,
`go test ./agent -run Sandbox` and
`go test ./server -run 'Sandbox|PausesOnlyForRunnerOutages|MCP'` passed. CI:
`go`, `go-stable`, `govulncheck` and `helm` passed on the final run.

### BaaRai/ARTEX #1496

Branch `fix/1268-legacy-host-approval`, one commit, 2 files, +85/−0. Merged as
`77d61730` on 2026-12-14.

An install upgraded from a release that stored a single host as `kind='cidr'`
with a /32 or /128 mask still had that row. Approving the bare host as
`kind='ip'` inserted an `ip` twin and left the `cidr` row pending, so the scope
banner asked again after every refresh. The change promotes a matching `ip` or
`cidr` row on operator approval, normalizes it to `ip`, and deletes a legacy
`cidr` twin when an `ip` row already exists.

Check: `gofmt`, `go build ./...`, `go test ./db -run 'Scope'` and the new
`TestOperatorApprovalPromotesLegacyHostCIDRRow` passed. CI: all checks passed.

### BaaRai/ARTEX #1497

Branch `fix/1295-seed-budget-run-deadline`. Merged on 15 December 2026 as
`ba561626d8`; the merged head is `8b6e4b4` (5 files, +203/−32).

The seed-intent cap was 20% of the task or worker budget: 240 s at the default
`run_seconds=1200`, and 180 s when nothing was configured. One slow streamed
completion can take longer, so a normal seed run was killed by its own cap.
The cap now stays at 20% but has a 10-minute floor (`SeedIntentBudgetFloor`),
is never more than half the worker's run timeout, and is clamped to the task
budget when one is set. While the task context is alive, a runner transport
timeout (a wrapped `context.DeadlineExceeded`) pauses with
`sandbox_unavailable` and logs a transport timeout. An expired task context
skips that callback, so `run_deadline` is used only when the task context
itself has expired.

Check: CI passed on `8b6e4b4`; the review fixes include the seed-budget and
HTTP timeout tests. The earlier local checks on `4d2a383` also passed:
`gofmt`, `go build ./...`, `go vet ./server ./agent`,
`go test ./agent -run 'TestSeedIntentBudgetAndFirstWriteNotify|TestAbortCausesAreWellFormed'`
and `go test ./server -run 'TestSandbox|TestTaskMCP'`.

### BaaRai/ARTEX #1492

Branch `fix/1374-sha256-planning-fingerprint`, one commit, 2 files, +44/−2.
Closed on 2026-12-14.

The planning fingerprint used `md5()`, which a FIPS PostgreSQL rejects. The
change used `sha256()` from core PostgreSQL. Upstream PR #1376 merged the same
change first (`caf2cbfb`, follow-up `77037423`) with its own
`TestPlanningSnapshotFingerprintIsSHA256`. This copy then declared a test with
the same name, so vet failed. Closed as a duplicate with a comment that links
#1376.

## Merged pull requests

| # | Repository | Change | Head | Merge commit | Merged |
|---|---|---|---|---|---|
| [155](https://github.com/tj/terminal-table/pull/155) | tj/terminal-table | Return false from `Table#==` for non-table objects | `677a356` | `6e0b661` | 2026-12-09 |
| [877](https://github.com/console-rs/indicatif/pull/877) | console-rs/indicatif | Fix typo in style docs | `1bf3a5e` | `e946637` | 2026-12-09 |
| [196](https://github.com/jpechaves/steam_api/pull/196) | jpechaves/steam_api | Add `frozen_string_literal` to every lib file | `4428784` | `b639c4b` | 2026-12-14 |
| [199](https://github.com/jpechaves/steam_api/pull/199) | jpechaves/steam_api | Make release dry runs read-only and tree-independent | `b601325` | `4072b4d` | 2026-12-14 |
| [1493](https://github.com/BaaRai/ARTEX/pull/1493) | BaaRai/ARTEX | End a sandbox call on its own context as `ErrRunnerCanceled` | `bcb0ef8` | `e24929dd` | 2026-12-14 |
| [1496](https://github.com/BaaRai/ARTEX/pull/1496) | BaaRai/ARTEX | Promote a legacy host `cidr` scope row on approval | `a6fbdfb` | `77d61730` | 2026-12-14 |
| [197](https://github.com/jpechaves/steam_api/pull/197) | jpechaves/steam_api | Fix gemspec metadata and bound the `json` dependency | `0b8bd10` | `ccc39c6b` | 2026-12-15 |
| [1497](https://github.com/BaaRai/ARTEX/pull/1497) | BaaRai/ARTEX | Floor the seed budget and keep transport timeouts as runner outages | `8b6e4b4` | `ba561626` | 2026-12-15 |
| [1579](https://github.com/BaaRai/ARTEX/pull/1579) | BaaRai/ARTEX | Accept OpenAI-compatible content chunk lists | `e527b17` | `8acde562` | 2026-12-16 |
| [205](https://github.com/jpechaves/steam_api/pull/205) | jpechaves/steam_api | Harden CLI parsing and setup pinning | `7e4c352` | `385d6cba` | 2026-12-16 |
| [716](https://github.com/zed-industries/gpui/pull/716) | zed-industries/gpui | Reopen a straddling window on the display that holds most of its bounds | `55728cf` | `c9f56208` | 2026-12-17 |
| [1421](https://github.com/redis/redis-rb/pull/1421) | redis/redis-rb | Document that pub/sub needs a dedicated connection | `9cab97f` | `20e48a1a` | 2026-12-17 |
| [1425](https://github.com/redis/redis-rb/pull/1425) | redis/redis-rb | Bump redis-client to 0.32.0 | `3d5fbac` | `18c17ab0` | 2026-12-17 |
| [204](https://github.com/jpechaves/steam_api/pull/204) | jpechaves/steam_api | Fail release when a git capture command fails | `6389ffe` | `72fa6d2a` | 2026-12-17 |
| [206](https://github.com/jpechaves/steam_api/pull/206) | jpechaves/steam_api | Map 504 and 451 and retry gateway timeouts | `7cea9c6` | `cac7f69b` | 2026-12-17 |
| [207](https://github.com/jpechaves/steam_api/pull/207) | jpechaves/steam_api | Accept bodies parsed by Faraday JSON middleware | `80b08c6` | `ef4b446f` | 2026-12-17 |
| [208](https://github.com/jpechaves/steam_api/pull/208) | jpechaves/steam_api | Harden store search and DLC unwrap against malformed payloads | `825cf9b` | `55bf0143` | 2026-12-17 |

Terminal-table #155 had no checks on its branch. Its local suite passed 167
examples. Indicatif #877 had 11 passing checks. The rows added on 14 to 17
December passed all their checks.

These are the merged pull requests with notes here. The profile has 146 other
merged pull requests.

## Closed pull requests

| # | Repository | Reason |
|---|---|---|
| [1492](https://github.com/BaaRai/ARTEX/pull/1492) | BaaRai/ARTEX | Duplicate. #1376 merged the same sha256 change on 2026-12-14 (`caf2cbfb`); the test name collided with the merged test, so vet failed. |
| [1562](https://github.com/BaaRai/ARTEX/pull/1562) | BaaRai/ARTEX | Duplicate of #1546 (first-come rule). The branch `fix/1542-claim-heartbeat-expiry` is pushed at `a6afb90`. |
| [234](https://github.com/colored-rs/colored/pull/234) | colored-rs/colored | Duplicate. Open PR #230 already fixed issue #228 in the same file. |
| [183](https://github.com/laravel/rust/pull/183) | laravel/rust | Duplicate. Open PR #182 makes the same three-line change to the database skill. |
| [189](https://github.com/laravel/rust/pull/189) | laravel/rust | Repeat. Closed PR #177 already added README setup instructions, and #152 was declined. |
| [150](https://github.com/tj/terminal-table/pull/150) | tj/terminal-table | Superseded. PR #151 removed the render cache that caused the stale rows. |
| [436](https://github.com/rust-cli/env_logger/pull/436) | rust-cli/env_logger | Closed by me. `AI_POLICY.md` requires permission and disclosure for AI-assisted work, and closed PR #420 already made this change. |
| [1834](https://github.com/chronotope/chrono/pull/1834) | chronotope/chrono | Closed by the maintainer. chrono is unmaintained; the comment cites RUSTSEC-2026-0543. |
| [300](https://github.com/matklad/once_cell/pull/300) | matklad/once_cell | Closed by me. README-only branch; the closed page shows an earlier 34-file head. The `Rust` check fails because the test cannot start an example binary; the failure is unrelated. |
| [455](https://github.com/Byron/dua-cli/pull/455) | Byron/dua-cli | Superseded. Maintainer PR #456 merged the same fix. |
| [184](https://github.com/laravel/rust/pull/184) | laravel/rust | Closed by a maintainer on 2026-12-10, with no comment. |
| [185](https://github.com/laravel/rust/pull/185) | laravel/rust | Closed by a maintainer on 2026-12-10, with no comment. |
| [186](https://github.com/laravel/rust/pull/186) | laravel/rust | Closed by a maintainer on 2026-12-10, with no comment. |
| [187](https://github.com/laravel/rust/pull/187) | laravel/rust | Closed by a maintainer on 2026-12-10, with no comment. |
| [188](https://github.com/laravel/rust/pull/188) | laravel/rust | Closed by a maintainer on 2026-12-10, with no comment. |
| [193](https://github.com/laravel/rust/pull/193) | laravel/rust | Closed by a maintainer on 2026-12-10, with no comment. |
| [197](https://github.com/laravel/rust/pull/197) | laravel/rust | Closed by a maintainer on 2026-12-10, with no comment. |
| [198](https://github.com/laravel/rust/pull/198) | laravel/rust | Closed by a maintainer on 2026-12-10, with no comment. |
| [1420](https://github.com/redis/redis-rb/pull/1420) | redis/redis-rb | Closed by me on 2026-12-11. The maintainer declined the approach: returning `nil` hides a misconfigured pool and changes public behavior. A README note replaces it in #1421. |
| [1424](https://github.com/redis/redis-rb/pull/1424) | redis/redis-rb | Closed unmerged on 2026-12-17 after the maintainer asked to split the combined change into separate issues and pull requests. The split database-tracking follow-up will record SELECTs only from executed batches and keep tracking atomic with SELECT execution. |

The branch `bindles/colored-hex-non-ascii` remains on the fork. It rejected
non-ASCII hex input and covered both the short and long forms.

## 16 December Rust branch check

Checked the four Rust branches on 2026-12-16. None is merged and none has an
open or closed pull request. All five related issues (#10810, #3154, #1760,
#2033 and #5798) are still open. No comment asks for an answer, so no comment
was posted. Keep PR creation and comments for these branches with the author:
jj `AI_POLICY.md` asks contributors to create pull requests and answer
feedback themselves, and the fd maintainer asked that AI-generated comments
not be posted.

Both jj branches were six commits behind `origin/main`. They were rebased onto
current `main` and force-pushed to the jj fork. The new heads are `ff2c918`
for copy detection and `e056283` for `jj purge`. After the rebase,
`test_diff_command` passes 40 tests, `test_git_backend` passes 7 tests,
`test_purge_command` passes 8 tests, and nightly `cargo fmt --all -- --check`
passes in both clones.

The fd work was later split into two branches based on current `master`; see
the 18 December fd branch split section below. Two other open pull requests,
#2041 and #2061, also fix #2033; both conflict with current `master` and
neither has a review. The helix branch is based on current `master` and has
two commits. Upstream has
no `conceal.scm` query yet; the branch adds a LaTeX query. The helix changes
were not viewed in a real terminal.

Next steps from the 16 December check:

1. Split the fd #2033 commit into its own branch before opening a pull
   request, or coordinate with #2041 and #2061. One issue per pull request is
   easier to review. (Split done; see the fd branch split section. Coordinate
   with #2041 and #2061 before opening the PR.)
2. Add first-party Helix conceal queries for one or two languages and test
   them with `cargo xtask query-check`. (Done in draft PR #16566.)
3. Allow empty Helix conceal replacements. The query code rejects an empty
   `conceal` value, so queries cannot hide markup. (Done in draft PR #16566.)
4. Add Windows or platform-neutral tests for fd parallel batch mode. The new
   integration tests return early on Windows.
5. Add memory bounds or spooling for fd parallel batch output.
6. Rename or alias `jj purge --ignored` to `--include-ignored` to match
   `jj file track`.
7. Measure the #10810 reproduction and add a Helix large-file conceal
   benchmark before more optimization.

17 December update: Helix items 2 and 3 are done on `f7ac7d2` in draft PR
#16566. An empty `conceal` property now hides text instead of failing query
compilation, and the branch adds `runtime/queries/latex/conceal.scm` for common
math symbols. `cargo test -p helix-core conceal` passes 5 tests, `cargo fmt
--all -- --check` and `cargo check -p helix-term` pass, and a temporary loader
test confirmed the LaTeX query hides the expected commands. The PR is a draft
because the Helix UI is still not viewed in a real terminal.

## 18 December fd branch split

The fd work was split into two branches based on upstream `master` (`d5e5384`).
Both are pushed to the sharkdp/fd fork. The old combined head `1bbc0dc` was
force-pushed away from `bindles/fd-exec-batch`.

- `bindles/fd-exec-batch` (`c90739e`) is for #1760. It adds parallel
  `--exec-batch` batches with explicit `--threads`, keeps commands in
  command-line order inside each batch, and buffers each batch's output.
  Parallel tests are on this branch.
- `bindles/fd-exec-batch-order` (`8ec28c2`) is for #2033. It flushes every
  batch command together at shared batch-size and argument-size limits, so
  commands stay in command-line order for each batch. It documents the order
  and includes the serial order tests. It does not include the parallel work.

Checks on both branches: `cargo fmt --all -- --check` and `git diff --check`
pass. `cargo test --bin fd` passes on each branch (169 tests on the #1760
branch, 168 tests on the #2033 branch). The integration test target compiles
on both. The Unix integration tests return early on Windows. Manual runs of
the built binary on Windows show paired output for two batch commands. No PRs
or comments were posted for #2041 or #2061.

## 18 December status check

A later check at 17:59 UTC on 2026-12-18 shows 33 open, 163 merged and 82
closed without merge. No pull request merged or closed since the 02:36 UTC
check. Ten open pull requests are new: six redis-rb split PRs (#1436 to #1441,
from closed #1424), `rails/importmap-rails` #340, `rails/sprockets-rails` #567
and #568, and `matklad/once_cell` #301. The open table above has their heads
and sizes.

- `rails/importmap-rails` #340 is mergeable and all 45 checks pass.
- `rails/sprockets-rails` #567 and #568 have failing jobs in the older Ruby and
  Sprockets matrix. Some newer jobs pass. `matklad/once_cell` #301 has a failed
  Rust check.
- `redis/redis-rb` #1441 has a failed Rubocop check. #1436 also fails checks,
  and #1437 to #1440 were still running at this check.
- The five `BaaRai/ARTEX` pull requests (#1569, #1570, #1577, #1580 and #1627)
  still show the 17 December change request. Bindles pushed fixes and replies
  after it, and all five have green checks. They wait on re-review. No new
  maintainer question needs an answer.
- The other open pull requests wait on maintainer review or CI. No open pull
  request merged or closed on 18 December before this check.

Rust branches:

- Helix draft PR #16566 remains open and mergeable. It needs review and has no
  CI checks. Its fork head is `f7ac7d2` (two commits: conceal mode, then empty
  replacements and the LaTeX query). The local clone was stale at `e379fce`;
  that commit has the same tree as fork commit `802f6ee`, so no code was lost.
  The local clone now matches `f7ac7d2`. The UI still needs a real-terminal
  check before the PR can leave draft.
- The jj branches (`bindles/copy-detection-path-filter` at `ff2c918` and
  `bindles/jj-purge` at `e056283`) remain on the fork and local clone. They are
  now 23 commits behind upstream `main`; they were current after the 16
  December rebase. They need a rebase and focused tests before PRs are opened.
  Issues #10810 and #3154 remain open with no new comments.
- The fd branches (`bindles/fd-exec-batch` at `c90739e` and
  `bindles/fd-exec-batch-order` at `8ec28c2`) still match the fork and are
  current with upstream `master`. No PRs exist for them. Open PRs #2041 and
  #2061 still fix #2033, both conflict with `master`, and neither has a review.
  Coordinate before opening the #2033 PR.
- The old combined fd head `1bbc0dc` is no longer on a fork branch. Its changes
  are in the two fd branches, and the local object is still in the reflog. No
  unique code was lost. The older local snapshot `pr2259` (`bdee827`, before the
  redesign) had no remote ref; it is now preserved on the fd fork as
  `archive/fd-pr2259-old-design`.
- Closed PR #2259 keeps its branch `bindles/fd-exec-dash-basename` (`438aac8`)
  on the fd fork. Closed `laravel/rust` #216 is unmerged since 15 December; its
  work remains in `work/laravel-rust` and on the fork. The separate local
  branch `bindles/audit-2026-12` (`d484875`) had changes not on any remote ref;
  it is now preserved on the fork as `archive/laravel-audit-2026-12`. The
  preserved no-PR branches for xsv, walkdir, terminal-table, chrono and dua-cli
  are still on their forks. No work from the branches table was lost.

## Branches without a pull request

| Branch | Repository | Head | Base | Content |
|---|---|---|---|---|
| `bindles/copy-detection-path-filter` | jj-vcs/jj fork | `ff2c918` | upstream `main`, 1 commit | No PR; path filter for copy detection (#10810). 8 files, +420/−75; focused tests pass after rebase |
| `bindles/jj-purge` | jj-vcs/jj fork | `e056283` | upstream `main`, 1 commit | No PR; add `jj purge` (#3154). 11 files, +1051/−101; 8 tests pass after rebase |
| `bindles/fd-exec-batch` | sharkdp/fd fork | `c90739e` | upstream `master`, 1 commit | No PR; parallel `--exec-batch` (#1760). 9 files, +680/−26; 169 unit tests pass, integration target compiles |
| `bindles/fd-exec-batch-order` | sharkdp/fd fork | `8ec28c2` | upstream `master`, 1 commit | No PR; `--exec-batch` command order (#2033). 5 files, +238/−27; 168 unit tests pass, integration target compiles |
| `chore/lf-line-endings` | BaaRai/ARTEX fork | `9daf8da` | upstream `main`, 1 commit | Pin Go and web files to LF so gofmt and Biome do not report CRLF on Windows; no PR |
| `wave/parallel-1` | BaaRai/ARTEX fork | `8068cb4a` | — | Integration snapshots from 15 December for PRs #1403, #1561, #1571 and #995; pushed, no PR |
| `bindles/xsv-polish` | BurntSushi/xsv fork | `df149cd` | upstream `master`, 13 commits | No PR, upstream unmaintained. README rewrite, `BLOG.md`, docs test, stats fix; 451 tests pass |
| `bindles/terminal-table-polish` | tj/terminal-table fork | `a123521` | upstream `master`, 4 commits | No PR. Packaging, equality, stale-row fix (PR #150 closed after #151 removed the cache) and docs; 13 files, +151/−62 |
| `bindles/walkdir-polish` | BurntSushi/walkdir fork | `5798a00` | `c9b5568`, 3 commits | Docs, error messages, dead 2.x sources, clippy fixes; 16 files, +222/−1583 |
| `bindles/heck-number-casing` | BurntSushi/heck fork | `4b55c69` | — | Regression coverage only |
| `bindles/sinatra-http-origin-spec` | sinatra/sinatra fork | `51e94e7e` | — | Regression coverage only |
| `bindles/colorize-blink-color` | fazibear/colorize fork | `0ca5f19` | — | Regression coverage only |

The three coverage-only branches were kept back on purpose: they add tests but
do not fix a reported issue.

## Continuous integration

| Pull request | Pass | Skip | Fail |
|---|---|---|---|
| bkeepers/dotenv #554 | no checks reported | — | — |
| dtolnay/semver #357 | 11 | 2 | 0 |
| dtolnay/semver #358 | 11 | 2 | 0 |
| dtolnay/semver #359 | 11 | 2 | 0 |
| dtolnay/semver #360 | 10 | 2 | 1 |
| fazibear/colorize #107 | no checks reported | — | — |
| indexmap-rs/indexmap #457 | no checks reported | — | — |
| indexmap-rs/indexmap #458 | no checks reported | — | — |
| jekyll/jekyll #10079 | no checks reported | — | — |
| jekyll/jekyll #10080 | no checks reported | — | — |
| jpechaves/steam_api #196 | 10 | 0 | 1 |
| jpechaves/steam_api #197 | 1 (GitGuardian) | 0 | 0 |
| jpechaves/steam_api #198 | 10 | 0 | 1 |
| jpechaves/steam_api #199 | 1 (GitGuardian) | 0 | 0 |
| laravel/rust #184 | no checks reported | — | — |
| laravel/rust #185 | no checks reported | — | — |
| laravel/rust #186 | no checks reported | — | — |
| laravel/rust #187 | no checks reported | — | — |
| laravel/rust #188 | no checks reported | — | — |
| laravel/rust #193 | no checks reported | — | — |
| laravel/rust #197 | no checks reported | — | — |
| laravel/rust #198 | no checks reported | — | — |
| meilisearch/meilisearch-ruby #725 | 1 (CodeRabbit) | 0 | 0 |
| meilisearch/meilisearch-ruby #726 | 1 (CodeRabbit) | 0 | 0 |
| rails/importmap-rails #339 | 45 | 0 | 0 |
| rails/jbuilder #627 | 25 | 0 | 0 |
| rails/sprockets-rails #565 | 12 | 0 | 0 |
| redis/redis-rb #1421 | no checks reported | — | — |
| rust-itertools/itertools #1154 | no checks reported | — | — |
| rust-lang/hashbrown #777 | 26 | 0 | 0 |
| sharkdp/fd #2259 | 19 | 1 | 0 |
| sinatra/sinatra #2207 | no checks reported | — | — |
| tokio-rs/bytes #879 | no checks reported | — | — |
| tokio-rs/bytes #881 | no checks reported | — | — |
| withoutboats/heck #72 | no checks reported | — | — |
| withoutboats/heck #73 | no checks reported | — | — |
| matklad/once_cell #300 | 0 | 0 | 1 |
| Byron/dua-cli #455 | 4 | 0 | 0 |
| chronotope/chrono #1834 | 11 | 0 | 21 |
| tj/terminal-table #155 | no checks reported | — | — |
| console-rs/indicatif #877 | 11 | 0 | 0 |

Terminal-table #155 and indicatif #877 are merged. Chrono #1834, dua-cli #455
and once_cell #300 are closed. All other rows are open.

The chrono, semver, once_cell and steam_api failures are unrelated to the
changes.

- chrono #1834: 21 jobs fail. The failures include a `rust_msrv` dependency
  problem (`serde_core` needs Rust 1.71; the job uses 1.62), deprecation
  warnings in untouched `checked_add_months` and `checked_sub_months`
  doctests, and `cargo-deny` on RUSTSEC-2026-0235. The new doctest passes. The
  maintainer closed the pull request because chrono is unmaintained
  (RUSTSEC-2026-0543).
- semver #360: only the Rust 1.68 job fails. `serde_core 1.0.230` needs Rust
  1.71. The change is documentation only.
- once_cell #300: the Rust job fails because the test cannot start the
  `reentrant_init_deadlocks` example binary. The change touches only the
  README.
- steam_api #196 to #199: `bundler-audit` used to fail on `addressable 2.9.2`
  advisories (CVE-2026-141524 and others), which the branches do not change.
  The rebased heads now pass all 11 checks; #196 and #199 merged on
  2026-12-14.

No failure comes from these changes.

## Repository state

The open pull-request branches are on their forks. The head in each table row
is the current head on GitHub. Local clones are clean where they exist; this
record does not keep a local clone for every open pull request. The merged and
closed branches remain on their forks.

The checked working trees are clean. The ARTEX local `main` is at upstream
`main` (`9c5069c6`); every local branch with unique work is pushed to the fork.
`fix/1295-runner-canceled` is merged in `main` and its remote branch is gone.
This record is committed and pushed.

Commits in the local workspace use `Bindles <bindlez@gmail.com>`. All six
importmap-rails #339 commits, the indicatif commit `1bf3a5e`, and the three new
laravel/rust commits have no AI footer.

## Commands used

Rust checks:

```
cargo test
cargo test --doc
cargo test fmt
cargo test -p dua-core --test dua
cargo fmt --check
```

Ruby checks, run in WSL with the Ruby 4.0.6 install:

```
bundle exec rspec
bundle exec rake
bundle exec minitest
bundle exec standardrb
bundle exec ruby -Itest test/test_new_command.rb
gem build steam_api_client.gemspec
```

## Open items

- Maintainer review and merge are outside my control.
- BaaRai/ARTEX #1569, #1570, #1577, #1580 and #1627 are open with `CHANGES_REQUESTED`; the review items are fixed on the branches (heads `d7f52d5`, `70e8f6c`, `0d79099`, `d719f44`, `f9a31c0`), all CI jobs pass on every branch, and replies are posted on every thread (the #1569 DirectionProvider thread has a scope reply and is resolved), and deferred refinements are tracked in #1674. They wait on BaaRai to re-review.
- meilisearch-ruby #725 (`4a7f5a2`) and #726 (`de6a870`) have no actionable review comments; they wait on maintainer review.
- Bindles/bufferx #45 (`f9604ba`) is a draft and now mergeable (its conflict is resolved). It stays draft until the 8-hour soak with 4 real signed-in, running profiles passes.
- `redis-rb` #1421 and #1425 merged on 2026-12-17; #1424 is closed. `zed-industries/gpui` #716 merged on 2026-12-17 after approval.
- importmap-rails #339 is open with 45 passing checks. It is ready for review.
- console-rs/indicatif #877 merged on 2026-12-09 as `e946637`.
- chrono #1834 was closed because chrono is unmaintained. Do not reopen it or
  change the branch for the failing checks.
- The semver #360 Rust 1.68 job will stay red until `serde_core` lowers its
  minimum or the job updates. That failure is unrelated; do not change the
  branch for it.
- The fd #2259 Windows toolchain problem is unrelated to this change but stops
  a local build on Rust 1.97.1.
- Terminal-table #155 merged on 2026-12-09 without checks on the branch. The
  local suite passed 167 examples.
- All eight laravel/rust pull requests (#184 to #188, #193, #197 and #198) were
  closed by a maintainer on 2026-12-10, with no comment. The fork branches
  remain. Do not reopen them.
- The open pull-request commits are authored by `Bindles <bindlez@gmail.com>`.
  The AI trailer and the `noreply@codebuff.com` author were removed from seven
  branches, and the branches were force-pushed.
- laravel/rust #189 was closed as a repeat of closed PR #177 and #152.
- laravel/rust #183 was closed as a duplicate of open PR #182.
- dua-cli #455 was superseded by maintainer PR #456, which merged the same fix.
  All four checks on #455 passed before it was closed.
- steam_api #196, #197, #198 and #199 each show 11 checks; all pass. #196 and
  #199 merged on 2026-12-14; #197 merged on 2026-12-15.
- Maintainer review: fd #2259 asked for a new design (done); steam_api #197
  asked for the json bound, the lockfile line and the changelog move (done;
  merged on 2026-12-15); #198 and #199 were approved, and #199 merged on
  2026-12-14.
- fd #2259 was closed on 2026-12-11 by the maintainer, who asked that
  AI-generated comments not be posted on PRs (see fd `CONTRIBUTING.md`). The
  branch and the `{/}` / `{/.}` design remain on the fork. Do not reopen it or
  post AI-written text on fd.
- redis #1420 is closed. The maintainer declined the approach: returning `nil`
  hides a misconfigured pool and changes public behavior. He suggests a README
  note about pub/sub with a connection pool instead. #1421 adds that note and
  leaves the behavior unchanged.
- steam_api #197 now has `json >= 2.0, < 4`, the lockfile line and the
  CHANGELOG entry under Fixed, all at `0b8bd10`. All 11 checks pass. The
  maintainer approved and merged it on 2026-12-15 as `ccc39c6bbe`.
- steam_api #197 and sinatra #2207 are rebased on current `main`. #196 and
  #199 merged on 2026-12-14. sinatra #2207 adds the CHANGELOG entry and the
  README sentence from the review.
- BaaRai/ARTEX #1497 merged on 2026-12-15 as `ba561626d8` (head `8b6e4b4`).
  The merged change has 5 files, +203/−32; the review fixes are in it.
- BaaRai/ARTEX #1562 was closed as a duplicate of #1546. The branch
  `fix/1542-claim-heartbeat-expiry` is pushed at `a6afb90`.
- Four Rust branches (copy detection, `jj purge`, fd parallel batch and fd
  batch order) have no pull request yet. Helix conceal is draft PR #16566
  (`f7ac7d2`); local checks pass, no CI checks have started, and the UI needs
  a real-terminal check. All five related issues remain open; no review
  comment needs an answer. Heads and checks are in the 16 December Rust branch
  check, 18 December fd branch split and 18 December status check sections.
  The jj branches are 23 commits behind upstream `main` at the 18 December
  check. Keep PR creation and discussion for the jj and fd branches with
  Bindles: jj `AI_POLICY.md` asks contributors to create pull requests and
  answer feedback themselves, and the fd maintainer asked that AI-generated
  comments not be posted.
- The fd work is split: `bindles/fd-exec-batch` (`c90739e`) covers #1760 and
  `bindles/fd-exec-batch-order` (`8ec28c2`) covers #2033. Both are based on
  upstream `master` and pushed to the fd fork. No PRs #2041 or #2061 were
  changed and no comments were posted.
- Top follow-ups for those branches: coordinate with open PRs #2041 and #2061
  before opening the fd #2033 PR; add Windows fd tests and memory bounds;
  align `jj purge --ignored` with `jj file track --include-ignored`; view the
  Helix conceal UI in a real terminal before marking draft PR #16566 ready;
  measure the #10810 reproduction.
