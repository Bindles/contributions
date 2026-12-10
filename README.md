# Open-source contribution record

Pull requests I sent to libraries I use. Each entry has the branch, the diff
size, the checks I ran and the result. The full record, with every open pull
request, is in [CONTRIBUTIONS.md](CONTRIBUTIONS.md).

**8 merged pull requests. 29 open for review.**

## Best evidence

| Pull request | What changed | Size | State |
|---|---|---|---|
| [rails/importmap-rails #339](https://github.com/rails/importmap-rails/pull/339) | The CLI now reads every path in `config.importmap.paths`, not only `config/importmap.rb`. Also fixed a test engine that mounted routes twice, which failed 34 CI jobs. | 11 files, +259/−29 | open, 45 checks pass |
| [tokio-rs/bytes #881](https://github.com/tokio-rs/bytes/pull/881) | Added `Bytes::try_slice`, which returns `None` where `slice` panics. The range check moved into one shared helper and the old panic test was restored. | 3 files, +82/−8 | open, 1,330 tests pass |
| [erkamyaman/rust-anything #1784](https://github.com/erkamyaman/rust-anything/pull/1784) | The analyzer now names the switch that a Java, Kotlin or Ruby shadow reads. | 3 files, +91/−9 | merged after review |
| [erkamyaman/rust-anything #1541](https://github.com/erkamyaman/rust-anything/pull/1541) | The analyzer now sees a call with a space before its parenthesis. | 5 files, +116/−10 | merged after review |
| [console-rs/console #321](https://github.com/console-rs/console/pull/321) | An empty `NO_COLOR` is now treated as inactive, as the spec says. | 3 files, +28/−2 | merged |

## Merged

| Repository | Pull request | What changed |
|---|---|---|
| erkamyaman/rust-anything | [#1541](https://github.com/erkamyaman/rust-anything/pull/1541) | See a call with a space before its parenthesis |
| erkamyaman/rust-anything | [#1542](https://github.com/erkamyaman/rust-anything/pull/1542) | Name the switch each language reads |
| erkamyaman/rust-anything | [#1784](https://github.com/erkamyaman/rust-anything/pull/1784) | Name the switch a Java, Kotlin or Ruby shadow reads |
| console-rs/console | [#321](https://github.com/console-rs/console/pull/321) | Treat an empty `NO_COLOR` as inactive |
| tj/terminal-table | [#155](https://github.com/tj/terminal-table/pull/155) | `Table#==` returns `false`, not `nil` |
| console-rs/indicatif | [#877](https://github.com/console-rs/indicatif/pull/877) | Typo in the style docs |
| console-rs/dialoguer | [#376](https://github.com/console-rs/dialoguer/pull/376) | Typo in the sort prompt docs |
| crossterm-rs/crossterm | [#1213](https://github.com/crossterm-rs/crossterm/pull/1213) | Typos in the changelog and test names |

## Open for review

The strongest of the open pull requests:

| Repository | Pull request | What changed | Size |
|---|---|---|---|
| rails/importmap-rails | [#339](https://github.com/rails/importmap-rails/pull/339) | Read every configured importmap path | 11 files, +259/−29 |
| tokio-rs/bytes | [#881](https://github.com/tokio-rs/bytes/pull/881) | Add checked `Bytes::try_slice` | 3 files, +82/−8 |
| jpechaves/steam_api | [#198](https://github.com/jpechaves/steam_api/pull/198) | Reject untracked files before releasing the gem | 2 files, +44/−6 |
| jpechaves/steam_api | [#199](https://github.com/jpechaves/steam_api/pull/199) | Keep release dry runs read-only | 2 files, +26/−8 |
| bkeepers/dotenv | [#554](https://github.com/bkeepers/dotenv/pull/554) | Keep quoted values in a command substitution | 3 files, +28/−4 |
| fazibear/colorize | [#107](https://github.com/fazibear/colorize/pull/107) | Keep non-colour ANSI sequences | 4 files, +40/−3 |
| jekyll/jekyll | [#10080](https://github.com/jekyll/jekyll/pull/10080) | Stop using deprecated Gemfile platform names | 3 files, +11/−3 |
| sharkdp/fd | [#2259](https://github.com/sharkdp/fd/pull/2259) | Prefix `./` to a dash basename in `{/}` | 2 files, +20/−1 |

The rest are in [CONTRIBUTIONS.md](CONTRIBUTIONS.md#open-pull-requests).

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
migrations, ERB views, sessions and CSRF. 2,086 tests and doc examples pass.
