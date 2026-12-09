# Open-source contribution record

Author: Bindles <bindles2@gmail.com>
Last checked: 2026-12-09
GitHub account: [Bindles](https://github.com/Bindles)
Repository: https://github.com/Bindles/contributions

This file records every contribution made by Bindles: the open pull
requests, the closed duplicate, the branches kept without a pull request, the
checks that were run, and the items still open.

Rules used for all work:

- One issue per branch and per pull request.
- A fix comes with a test, unless the change is documentation only.
- No pull request is opened for an issue that already has an open pull request.
- Commits use `Bindles <bindles2@gmail.com>` and no AI attribution.
- Every pull request body is checked against the final diff.

## Open pull requests

| # | Repository | Issue | Change | Head | Diff |
|---|---|---|---|---|---|
| [360](https://github.com/dtolnay/semver/pull/360) | dtolnay/semver | #350 | Document the pre-release caveat for partial comparators | `e8521a1` | 1 file, +18/−0 |
| [881](https://github.com/tokio-rs/bytes/pull/881) | tokio-rs/bytes | #807 | Add checked `Bytes::try_slice` | `d7817d8` | 3 files, +82/−8 |
| [107](https://github.com/fazibear/colorize/pull/107) | fazibear/colorize | #101 | Keep non-SGR ANSI escape sequences during colorize | `b8b574a` | 4 files, +40/−3 |
| [554](https://github.com/bkeepers/dotenv/pull/554) | bkeepers/dotenv | #530 | Preserve quoted values in command substitutions | `f180734` | 3 files, +28/−4 |
| [2259](https://github.com/sharkdp/fd/pull/2259) | sharkdp/fd | #2256 | Prefix `./` to a dash basename in `{/}` | `2c059a7` | 2 files, +20/−1 |
| [1834](https://github.com/chronotope/chrono/pull/1834) | chronotope/chrono | #1758 | Document that subtracting `DateTime` values cannot overflow | `504dcbc` | 1 file, +18/−0 |
| [10080](https://github.com/jekyll/jekyll/pull/10080) | jekyll/jekyll | #10012 | Stop using deprecated Gemfile platform names | `3008892` | 3 files, +11/−3 |
| [196](https://github.com/jpechaves/steam_api/pull/196) | jpechaves/steam_api | #160 | Add `frozen_string_literal` to every lib file | `a8bf43e` | 36 files, +88/−0 |
| [150](https://github.com/tj/terminal-table/pull/150) | tj/terminal-table | — | Invalidate rendered rows when a table changes | `1f521fb` | 3 files, +106/−2 |

All nine are open, mergeable, non-draft, and have one commit each. None has a
review or a comment yet.

## Pull request details

### dtolnay/semver #360

Branch `bindles/semver-prerelease-docs`.

`VersionReq` docs said a partial comparator such as `1.2` is equivalent to the
fully specified form. That is not true when a pre-release is involved. The
change adds the caveat and a doctest based on the reported reproduction.

Check: `cargo test` passes 34 tests; `cargo test --doc` passes 5 doctests.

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

### tj/terminal-table #150

Branch `bindles/terminal-table-stale-render`.

`elaborate_rows` replaced `@rows` with its buffer, and `render` read the table
back from `@rows`. After the first render, new rows, headings, a title or a
border change did not reset the elaboration, so the old output stayed. The
change keeps the buffer in `@elaborated_rows`, leaves the caller's rows in
`@rows`, and resets the elaborated flag from each setter and style callback.

Check: `bundle exec rspec` gives 140 examples, 0 failures. The six new specs
all fail on `master`.

Note: the branch `bindles/terminal-table-polish` holds the same fix plus
packaging and documentation work. Only the stale-render change is in this pull
request.

## Closed pull request

| # | Repository | Reason |
|---|---|---|
| [234](https://github.com/colored-rs/colored/pull/234) | colored-rs/colored | Duplicate. Open PR #230 already fixed issue #228 in the same file. |

The branch `bindles/colored-hex-non-ascii` remains on the fork. It rejected
non-ASCII hex input and covered both the short and long forms.

## Branches without a pull request

| Branch | Repository | Head | Base | Content |
|---|---|---|---|---|
| `bindles/xsv-polish` | BurntSushi/xsv fork | `df149cd` | upstream `master`, 13 commits | No PR, upstream unmaintained. README rewrite, `BLOG.md`, docs test, stats fix; 451 tests pass |
| `bindles/terminal-table-polish` | tj/terminal-table fork | `a123521` | upstream `master`, 4 commits | No PR. Packaging, equality, stale-row fix (now PR #150) and docs; 13 files, +151/−62 |
| `bindles/walkdir-polish` | BurntSushi/walkdir fork | `5798a00` | `c9b5568`, 3 commits | Docs, error messages, dead 2.x sources, clippy fixes; 16 files, +222/−1583 |
| `bindles/heck-number-casing` | BurntSushi/heck fork | `4b55c69` | — | Regression coverage only |
| `bindles/sinatra-http-origin-spec` | sinatra/sinatra fork | `51e94e7e` | — | Regression coverage only |
| `bindles/colorize-blink-color` | fazibear/colorize fork | `0ca5f19` | — | Regression coverage only |

The three coverage-only branches were kept back on purpose: they add tests but
do not fix a reported issue.

## Continuous integration

| Pull request | Pass | Skip | Fail |
|---|---|---|---|
| dtolnay/semver #360 | 10 | 2 | 1 |
| tokio-rs/bytes #881 | no checks reported | — | — |
| fazibear/colorize #107 | no checks reported | — | — |
| bkeepers/dotenv #554 | no checks reported | — | — |
| sharkdp/fd #2259 | 19 | 1 | 0 |
| chronotope/chrono #1834 | 11 | 0 | 21 |
| jekyll/jekyll #10080 | no checks reported | — | — |
| jpechaves/steam_api #196 | 1 (GitGuardian) | 0 | 0 |
| tj/terminal-table #150 | no checks reported | — | — |

The semver failure is the Rust 1.68 job: `serde_core 1.0.230` needs Rust 1.71.
That dependency issue is not caused by this change.

The chrono failures include `cargo-deny`, which also fails on other open chrono
pull requests. The `check-docs` job passes.

## Repository state

All branches listed above are pushed to their forks. For all nine pull
requests, local HEAD equals the fork branch and the pull request head.

All working trees are clean. No uncommitted change remains.

Commit author and committer on every branch: `Bindles
<bindles2@gmail.com>`. No commit message contains an AI footer.

## Commands used

Rust checks:

```
cargo test
cargo test --doc
cargo test fmt
cargo fmt --check
```

Ruby checks, run in WSL with the Ruby 4.0.6 install:

```
bundle exec rspec
bundle exec rake
bundle exec minitest
bundle exec standardrb
bundle exec ruby -Itest test/test_new_command.rb
```

## Open items

- Maintainer review and merge are outside my control. No pull request has a
  review yet.
- The semver #360 Rust 1.68 job will stay red until `serde_core` lowers its
  minimum or the job updates. Do not change that branch for it.
- The chrono #1834 failures need a decision from the maintainers, since the
  same jobs fail on other open pull requests.
- The fd #2259 Windows toolchain problem is unrelated to this change but stops
  a local build on Rust 1.97.1.
- Terminal-table #150 has no checks reported yet, so the workflow has not run
  on the branch.
