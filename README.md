# Open-source contribution record

Pull requests I sent to libraries I use. The full record — every open pull
request with its branch, diff size, the checks I ran and the result — is in
[CONTRIBUTIONS.md](CONTRIBUTIONS.md).

**38 merged pull requests.**

## Best evidence

| Pull request | What changed | Size | State |
|---|---|---|---|
| [BaaRai/ARTEX #1496](https://github.com/BaaRai/ARTEX/pull/1496) | A single host stored as a `cidr` /32 or /128 row is promoted on operator approval, normalized to `ip`, and a legacy twin is removed. | 2 files, +85/−0 | merged |
| [rails/importmap-rails #339](https://github.com/rails/importmap-rails/pull/339) | The CLI now reads every path in `config.importmap.paths`, not only `config/importmap.rb`. Also fixed a test engine that mounted routes twice, which failed 34 CI jobs. | 11 files, +259/−29 | open, all 45 checks pass |
| [tokio-rs/bytes #881](https://github.com/tokio-rs/bytes/pull/881) | Added `Bytes::try_slice`, which returns `None` where `slice` panics. The range check moved into one shared helper and the old panic test was restored. | 3 files, +82/−8 | open, 1,330 tests pass |
| [erkamyaman/rust-anything #1784](https://github.com/erkamyaman/rust-anything/pull/1784) | The analyzer now names the switch that a Java, Kotlin or Ruby shadow reads. | 3 files, +91/−9 | merged after review |
| [erkamyaman/rust-anything #1541](https://github.com/erkamyaman/rust-anything/pull/1541) | The analyzer now sees a call with a space before its parenthesis. | 5 files, +116/−10 | merged after review |
| [console-rs/console #321](https://github.com/console-rs/console/pull/321) | An empty `NO_COLOR` is now treated as inactive, as the spec says. | 3 files, +28/−2 | merged |

## The rest of the record

- **Merged:** the `rust-anything` batch #2299 to #2315 (17 pull requests on
  13 December), #2349 and #2350 on 14 December, `laravel/rust` #205, #206 and
  #208, `indexmap` #457, `itertools` #1154, `steam_api` #196, #198 and #199,
  `BaaRai/ARTEX` #1493 and #1496, plus the earlier `rust-anything` #1541,
  #1542 and #1784, `console` #321, `terminal-table` #155 and three
  documentation fixes in `indicatif`, `dialoguer` and `crossterm`.
- **Open:** listed in
  [CONTRIBUTIONS.md](CONTRIBUTIONS.md#open-pull-requests). The strongest are
  `BaaRai/ARTEX` #1497 (seed-budget floor and run-deadline pause cause),
  `rails/importmap-rails` #339 and `tokio-rs/bytes` #881 above,
  `jpechaves/steam_api` #197 (gemspec and JSON bound),
  `redis/redis-rb` #1424 (fork safety, timeouts, pub/sub errors),
  `bkeepers/dotenv` #554 (quoted values in a command substitution) and
  `laravel/rust` #216 (a guest could subscribe to the example private
  channel).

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
migrations, ERB views, sessions and CSRF. About 1,500 test functions. The test
job is green. Two other workflows are red as of 13 December 2026: the browser
gate and the supply chain scan. See the
[workflow page](https://github.com/Bindles/iron/actions).
