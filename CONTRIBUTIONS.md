# Open-source contribution record

Author: Bindles <bindles2@gmail.com>
Last checked: 2026-12-09
GitHub account: [Bindles](https://github.com/Bindles)
Repository: https://github.com/Bindles/contributions

This file records every contribution made by Bindles: the open pull
requests, the closed pull requests, the branches kept without a pull request, the
checks that were run, and the items still open.

Rules used for all work:

- One issue per branch and per pull request.
- A fix comes with a test, unless the change is documentation only.
- No pull request is opened for an issue that already has an open pull request.
- A change that a closed pull request already made is not opened again unless a maintainer asks.
- Commits use `Bindles <bindles2@gmail.com>` and no AI attribution.
- Every pull request body is checked against the final diff.

## CI fixes

Two pull requests had failed checks. Both now pass.

| Pull request | Failure | Fix | Head | Result |
|---|---|---|---|---|
| [rails/importmap-rails #339](https://github.com/rails/importmap-rails/pull/339) | 34 test jobs failed on Rails 6.1 to 7.2 with `Invalid route name, already in use: 'importmap_engine'`. The test engine loaded the dummy app routes a second time. | The dummy test engine now subclasses `Rails::Railtie`. It keeps the initializer and does not load routes. | `3138488` | 45 pass, 0 fail, 0 skip |
| [console-rs/indicatif #877](https://github.com/console-rs/indicatif/pull/877) | `style::tests::align_truncation` failed with `got passed un-equal width progress characters`. The job did not reproduce on the rebased branch. | Rebased onto current `main`. | `1bf3a5e` | 11 pass, 0 fail, 0 skip. Merged as `e946637`. |

Full details are in [Pull request details](#pull-request-details).

## Open pull requests

| # | Repository | Issue | Change | Head | Diff |
|---|---|---|---|---|---|
| [339](https://github.com/rails/importmap-rails/pull/339) | rails/importmap-rails | #292 | Respect additional importmap paths in CLI commands | `3138488` | 11 files, +259/−29 |
| [360](https://github.com/dtolnay/semver/pull/360) | dtolnay/semver | #350 | Document the pre-release caveat for partial comparators | `e8521a1` | 1 file, +18/−0 |
| [881](https://github.com/tokio-rs/bytes/pull/881) | tokio-rs/bytes | #807 | Add checked `Bytes::try_slice` | `d7817d8` | 3 files, +82/−8 |
| [107](https://github.com/fazibear/colorize/pull/107) | fazibear/colorize | #101 | Keep non-SGR ANSI escape sequences during colorize | `b8b574a` | 4 files, +40/−3 |
| [554](https://github.com/bkeepers/dotenv/pull/554) | bkeepers/dotenv | #530 | Preserve quoted values in command substitutions | `f180734` | 3 files, +28/−4 |
| [2259](https://github.com/sharkdp/fd/pull/2259) | sharkdp/fd | #2256 | Prefix `./` to a dash basename in `{/}` | `2c059a7` | 2 files, +20/−1 |
| [10080](https://github.com/jekyll/jekyll/pull/10080) | jekyll/jekyll | #10012 | Stop using deprecated Gemfile platform names | `3008892` | 3 files, +11/−3 |
| [196](https://github.com/jpechaves/steam_api/pull/196) | jpechaves/steam_api | #160 | Add `frozen_string_literal` to every lib file | `a8bf43e` | 36 files, +88/−0 |
| [184](https://github.com/laravel/rust/pull/184) | laravel/rust | — | Handle missing Rust tools in the docs-path helper | `4f7e18f` | 1 file, +10/−1 |
| [185](https://github.com/laravel/rust/pull/185) | laravel/rust | — | Assert the welcome page component and version value | `1c3339c` | 1 file, +6/−1 |
| [186](https://github.com/laravel/rust/pull/186) | laravel/rust | — | Return Inertia forms to their page when the session expires | `5c27e10` | 1 file, +15/−0 |
| [187](https://github.com/laravel/rust/pull/187) | laravel/rust | — | Test the Inertia error page for missing routes | `9f81472` | 1 file, +11/−0 |
| [188](https://github.com/laravel/rust/pull/188) | laravel/rust | — | Document how to test a CSRF failure | `0b9b735` | 1 file, +1/−0 |
| [197](https://github.com/jpechaves/steam_api/pull/197) | jpechaves/steam_api | #191 | Fix gemspec metadata and declare its JSON dependency | `ce4b47d` | 2 files, +10/−4 |
| [198](https://github.com/jpechaves/steam_api/pull/198) | jpechaves/steam_api | #185 | Reject untracked files before releasing the gem | `ad4f8bc` | 2 files, +44/−6 |
| [199](https://github.com/jpechaves/steam_api/pull/199) | jpechaves/steam_api | #186 | Make release dry runs read-only and tree-independent | `656b2a4` | 2 files, +26/−8 |

The table lists the open pull requests tracked in this record. Merged and
closed pull requests are listed below.

## Pull request details

### rails/importmap-rails #339

Branch `fix-importmap-additional-paths`, six commits, 11 files, +259/−29.

The pull request makes the CLI read every path in `config.importmap.paths`, not
only `config/importmap.rb`. The last commit is the CI fix:
`test/dummy/lib/dummy_importmap_engine.rb` uses `Rails::Railtie` instead of
`Rails::Engine`. An engine under `test/dummy/lib` takes the dummy app as its
root and loads its routes again, so `Importmap::Engine` was mounted twice. All
45 checks pass at `3138488`.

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

Branch `bindles/fd-exec-dash-basename`.

With `{/}`, a file named `-rf.jpg` was passed to `--exec` as `-rf.jpg`, so a
command could read it as an option. `{}` already keeps the `./` prefix, and
`{/.}` does too through `remove_extension`. The change adds the prefix to the
`{/}` token only when the basename starts with a dash.

Check: `cargo test fmt` passes 21 tests; `cargo fmt --check` is clean.

Note: on Windows with Rust 1.97.1, `cargo build` fails in `src/filesystem.rs`
because `Path::is_empty` is unstable. That line is untouched by this change.
The tests were run with a temporary local edit to that line, which is not
committed.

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

Check: `cargo check --all-targets` passes. The HTTP test needs PostgreSQL, so
CI runs it.

### laravel/rust #186

Branch `bindles/inertia-expired-forms`.

`laravel-rust` 0.3.0 reports a CSRF failure as `403 TokenMismatch`, so an
expired form renders the built-in error page in an Inertia modal. The app now
registers the documented `TokenMismatch` renderer: Inertia visits redirect back
with `303` and a `status` flash message, while JSON clients and cross-site
submissions keep the normal 403 response.

Check: `cargo check --all-targets`, `cargo clippy --all-targets -- -D warnings`
and `cargo fmt --check` pass with Rust 1.99.0. The renderer is compile-checked
only: this machine has no PostgreSQL server, and the test client marks requests
same-origin, so a CSRF failure cannot occur in tests. CI runs the suite.

### laravel/rust #187

Branch `bindles/error-page-test`.

`src/routes/web.rs` ends with a 404 fallback, and `HandleInertiaRequests`
returns the `Error` component, so the skeleton renders an Inertia error page for
missing URLs. No test covered that path. The new `tests/errors.rs` requests a
missing path and asserts the `404` status, an Inertia page and the `Error`
component.

The test also checks the `404` value in the `error` prop.

Check: `cargo check --all-targets` and `cargo fmt --check` pass. The test needs
PostgreSQL, so CI runs it.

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

Branch `bindles/gemspec-metadata`.

The description said Faraday was the only dependency, but the gem also uses
`faraday-retry`, and `lib/steam_api_client.rb` requires `json` without a
declaration. `source_code_uri` repeated `homepage_uri`, so `gem build` warned,
and `allowed_push_host` was missing. The change names both HTTP dependencies,
declares `json`, drops the duplicate source link, sets the push host to
rubygems.org, and updates the gemspec test.

Check: the full minitest suite gives 302 runs, 1080 assertions, 0 failures;
`gem build` succeeds with no warnings. `standardrb` was not run locally.

### jpechaves/steam_api #198

Branch `bindles/release-untracked`.

`spec.files` globs the filesystem, but the clean-tree check ignored untracked
files, so an untracked file could be published without being in the tag. The
change checks `--untracked-files=all`, and after the build compares the gem
file list from `gem specification` with `git ls-files` before pushing. Two
tests cover an untracked working-tree file and a gem with an extra file.

Check: the full minitest suite gives 303 runs, 1090 assertions, 0 failures;
`ruby -c` is clean on both changed files.

### jpechaves/steam_api #199

Branch `bindles/release-dry-run`.

`bin/release --dry-run` ran `git checkout main`, `git pull` and the clean-tree
check before the dry-run gate, so a preview changed the tree and failed while
a release was being prepared. The change skips those steps in a dry run; the
read-only lookups and the printed plan still run. Tests cover no mutating
command, no checkout or pull, and a dirty tree. The clean-tree assertion
accepts both `--untracked-files` forms, so #198 can merge first.

Check: the full minitest suite gives 304 runs, 1087 assertions, 0 failures;
`ruby -c` is clean.

## Merged pull requests

| # | Repository | Change | Head | Merge commit | Merged |
|---|---|---|---|---|---|
| [155](https://github.com/tj/terminal-table/pull/155) | tj/terminal-table | Return false from `Table#==` for non-table objects | `677a356` | `6e0b661` | 2026-12-09 |
| [877](https://github.com/console-rs/indicatif/pull/877) | console-rs/indicatif | Fix typo in style docs | `1bf3a5e` | `e946637` | 2026-12-09 |

Terminal-table #155 had no checks on its branch. Its local suite passed 167
examples. Indicatif #877 had 11 passing checks.

## Closed pull requests

| # | Repository | Reason |
|---|---|---|
| [234](https://github.com/colored-rs/colored/pull/234) | colored-rs/colored | Duplicate. Open PR #230 already fixed issue #228 in the same file. |
| [183](https://github.com/laravel/rust/pull/183) | laravel/rust | Duplicate. Open PR #182 makes the same three-line change to the database skill. |
| [189](https://github.com/laravel/rust/pull/189) | laravel/rust | Repeat. Closed PR #177 already added README setup instructions, and #152 was declined. |
| [150](https://github.com/tj/terminal-table/pull/150) | tj/terminal-table | Superseded. PR #151 removed the render cache that caused the stale rows. |
| [436](https://github.com/rust-cli/env_logger/pull/436) | rust-cli/env_logger | Closed by me. `AI_POLICY.md` requires permission and disclosure for AI-assisted work, and closed PR #420 already made this change. |
| [1834](https://github.com/chronotope/chrono/pull/1834) | chronotope/chrono | Closed by the maintainer. chrono is unmaintained; the comment cites RUSTSEC-2026-0543. |
| [300](https://github.com/matklad/once_cell/pull/300) | matklad/once_cell | Closed by me. README-only change. The `Rust` check fails because the test cannot start an example binary; the failure is unrelated. |
| [455](https://github.com/Byron/dua-cli/pull/455) | Byron/dua-cli | Superseded. Maintainer PR #456 merged the same fix. |

The branch `bindles/colored-hex-non-ascii` remains on the fork. It rejected
non-ASCII hex input and covered both the short and long forms.

## Branches without a pull request

| Branch | Repository | Head | Base | Content |
|---|---|---|---|---|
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
| rails/importmap-rails #339 | 45 | 0 | 0 |
| dtolnay/semver #360 | 10 | 2 | 1 |
| matklad/once_cell #300 | 0 | 0 | 1 |
| tokio-rs/bytes #881 | no checks reported | — | — |
| fazibear/colorize #107 | no checks reported | — | — |
| bkeepers/dotenv #554 | no checks reported | — | — |
| sharkdp/fd #2259 | 19 | 1 | 0 |
| chronotope/chrono #1834 | 11 | 0 | 21 |
| jekyll/jekyll #10080 | no checks reported | — | — |
| jpechaves/steam_api #196 | 1 (GitGuardian) | 0 | 0 |
| tj/terminal-table #155 | no checks reported | — | — |
| laravel/rust #184 | no checks reported | — | — |
| laravel/rust #185 | no checks reported | — | — |
| laravel/rust #186 | no checks reported | — | — |
| laravel/rust #187 | no checks reported | — | — |
| laravel/rust #188 | no checks reported | — | — |
| Byron/dua-cli #455 | 4 | 0 | 0 |
| console-rs/indicatif #877 | 11 | 0 | 0 |
| jpechaves/steam_api #197 | 1 (GitGuardian) | 0 | 0 |
| jpechaves/steam_api #198 | 1 (GitGuardian) | 0 | 0 |
| jpechaves/steam_api #199 | 1 (GitGuardian) | 0 | 0 |

Terminal-table #155 and indicatif #877 are merged. Chrono #1834, dua-cli #455
and once_cell #300 are closed. All other rows are open.

The chrono, semver and once_cell failures are unrelated to the changes.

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

No failure comes from these changes.

## Repository state

All branches listed above are pushed to their forks. For every open pull
request, local HEAD equals the fork branch and the pull request head. The
merged and closed branches remain on their forks.

All working trees are clean. No uncommitted change remains.

Commit author and committer on every branch: `Bindles
<bindles2@gmail.com>`. The CI-fix commits `3138488` and `1bf3a5e` have no AI
footer. Five earlier commits on the importmap-rails #339 branch still do. They
were not rewritten to avoid another force-push and a full CI rerun.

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
- The five open laravel/rust pull requests (#184 to #188) have no checks
  reported yet. This is the first contribution from this account to that
  repository, so a maintainer may need to approve the workflow run.
- laravel/rust #189 was closed as a repeat of closed PR #177 and #152.
- laravel/rust #183 was closed as a duplicate of open PR #182.
- dua-cli #455 was superseded by maintainer PR #456, which merged the same fix.
  All four checks on #455 passed before it was closed.
- steam_api #197, #198 and #199 show only the GitGuardian check. The project CI
  may need approval for a new contributor.
