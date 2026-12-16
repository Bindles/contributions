# Open-source contribution record

Author: Bindles <bindlez@gmail.com>
Last checked: 2026-12-16, 06:43 UTC
GitHub account: [Bindles](https://github.com/Bindles)
Repository: https://github.com/Bindles/contributions

This file records the open pull requests on the profile at the last check,
the merged and closed pull requests that have notes here, the branches kept
without a pull request, the checks that were run, and the items still open.
The profile has other closed work that is not part of this record.

Profile on 2026-12-16, 06:43 UTC: 99 open, 82 merged, and 58 closed
without merge. All 99 open pull requests are in the table below.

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
| [1561](https://github.com/BaaRai/ARTEX/pull/1561) | BaaRai/ARTEX | #1221 | fix(intercept): skip request body data when extracting targets | `36a90e3` | 5 files, +396/−4 |
| [1569](https://github.com/BaaRai/ARTEX/pull/1569) | BaaRai/ARTEX | #1527 | fix(web): use logical CSS utilities for RTL support | `cb402a0` | 92 files, +510/−366 |
| [1570](https://github.com/BaaRai/ARTEX/pull/1570) | BaaRai/ARTEX | #1522 | feat(findings): archive and restore findings | `c4fce23` | 26 files, +743/−75 |
| [1576](https://github.com/BaaRai/ARTEX/pull/1576) | BaaRai/ARTEX | #995 | feat(browser): add opt-in headed shared-browser mode (#995) | `8811309` | 19 files, +271/−11 |
| [1577](https://github.com/BaaRai/ARTEX/pull/1577) | BaaRai/ARTEX | #1403 | feat(templates): seed deterministic goals from Task Templates (#1403) | `81fcf47` | 30 files, +1285/−80 |
| [1579](https://github.com/BaaRai/ARTEX/pull/1579) | BaaRai/ARTEX | #1412 | fix(agent): accept OpenAI-compatible content chunk lists (#1412) | `e527b17` | 5 files, +902/−0 |
| [1580](https://github.com/BaaRai/ARTEX/pull/1580) | BaaRai/ARTEX | #1194 | fix(intercept): show holder intent summary in lease conflicts (#1194) | `381facb` | 9 files, +396/−22 |
| [43](https://github.com/Bindles/bufferx/pull/43) | Bindles/bufferx | — | T176: responsive panel and keyboard focus | `971ab2a` | 9 files, +130/−46 |
| [554](https://github.com/bkeepers/dotenv/pull/554) | bkeepers/dotenv | #530 | Preserve quoted variable values in command substitutions | `94ebf77` | 3 files, +28/−4 |
| [357](https://github.com/dtolnay/semver/pull/357) | dtolnay/semver | #354 | Document Comparator invariants | `0d28687` | 1 file, +11/−0 |
| [358](https://github.com/dtolnay/semver/pull/358) | dtolnay/semver | #326 | Implement PartialEq and Eq for Error | `60f5626` | 3 files, +26/−0 |
| [359](https://github.com/dtolnay/semver/pull/359) | dtolnay/semver | #322 | Document wildcard aliases in version requirements | `0171187` | 1 file, +3/−1 |
| [360](https://github.com/dtolnay/semver/pull/360) | dtolnay/semver | — | Document pre-release caveat for partial comparators | `7dd6f07` | 1 file, +18/−0 |
| [2423](https://github.com/erkamyaman/rust-anything/pull/2423) | erkamyaman/rust-anything | — | test: register gate_junit suite in contributor guide and test areas | `ca39c32` | 2 files, +3/−1 |
| [2424](https://github.com/erkamyaman/rust-anything/pull/2424) | erkamyaman/rust-anything | — | fix(ruby): export inline module_function definitions and one-line group gems | `ecd62ad` | 1 file, +144/−17 |
| [2425](https://github.com/erkamyaman/rust-anything/pull/2425) | erkamyaman/rust-anything | — | fix(java): ignore comments and whitespace in import specifiers | `f19f2a5` | 1 file, +45/−7 |
| [2426](https://github.com/erkamyaman/rust-anything/pull/2426) | erkamyaman/rust-anything | — | fix(c): resolve returned pointers to their actual parameter | `ddba502` | 1 file, +168/−15 |
| [2427](https://github.com/erkamyaman/rust-anything/pull/2427) | erkamyaman/rust-anything | — | fix(kotlin): recognize *Tests.kt files and parse Android imports | `6cad6c2` | 2 files, +63/−7 |
| [2428](https://github.com/erkamyaman/rust-anything/pull/2428) | erkamyaman/rust-anything | — | fix(csharp): ignore formatting around member calls and qualified types | `67b687d` | 1 file, +77/−16 |
| [2429](https://github.com/erkamyaman/rust-anything/pull/2429) | erkamyaman/rust-anything | — | fix(php): keep functions whose defaults change in the wrapper | `d130768` | 1 file, +137/−22 |
| [2430](https://github.com/erkamyaman/rust-anything/pull/2430) | erkamyaman/rust-anything | — | fix(mismatch): read only real number markers as numbers | `b2c0885` | 1 file, +43/−6 |
| [2431](https://github.com/erkamyaman/rust-anything/pull/2431) | erkamyaman/rust-anything | — | fix(reports): validate saved known-failure progress and truncate history commits safely | `8073fff` | 2 files, +105/−2 |
| [2432](https://github.com/erkamyaman/rust-anything/pull/2432) | erkamyaman/rust-anything | — | fix(python-obligations): read variables inside nested shell defaults | `61af188` | 1 file, +25/−7 |
| [2433](https://github.com/erkamyaman/rust-anything/pull/2433) | erkamyaman/rust-anything | — | fix(python): ignore unbound module segments in type-alias shadowing | `4e44d59` | 1 file, +46/−5 |
| [2434](https://github.com/erkamyaman/rust-anything/pull/2434) | erkamyaman/rust-anything | — | fix(ts): track destructured module state and Object generic JSDoc maps | `ab3e982` | 2 files, +28/−5 |
| [2435](https://github.com/erkamyaman/rust-anything/pull/2435) | erkamyaman/rust-anything | — | fix(obligations): keep erased type-only imports out of runtime checks | `3b5767b` | 5 files, +58/−26 |
| [2441](https://github.com/erkamyaman/rust-anything/pull/2441) | erkamyaman/rust-anything | — | fix(lift): wrap only top-level JS function declarations | `07518d2` | 1 file, +63/−5 |
| [2442](https://github.com/erkamyaman/rust-anything/pull/2442) | erkamyaman/rust-anything | — | fix(app-capture): publish case config only after case files move | `016e722` | 1 file, +36/−4 |
| [2443](https://github.com/erkamyaman/rust-anything/pull/2443) | erkamyaman/rust-anything | — | fix(coverage): reject fractional Python float markers | `62dfafd` | 2 files, +20/−1 |
| [2444](https://github.com/erkamyaman/rust-anything/pull/2444) | erkamyaman/rust-anything | — | fix(mcp): validate app_record stderr and error_bodies before recording | `6b32357` | 1 file, +56/−2 |
| [2445](https://github.com/erkamyaman/rust-anything/pull/2445) | erkamyaman/rust-anything | — | fix(effects): blank nested Swift block comments to the outer end | `1d52f2d` | 1 file, +12/−5 |
| [2446](https://github.com/erkamyaman/rust-anything/pull/2446) | erkamyaman/rust-anything | — | fix(http): reject conflicting Content-Length request headers | `f36a445` | 1 file, +32/−3 |
| [2450](https://github.com/erkamyaman/rust-anything/pull/2450) | erkamyaman/rust-anything | — | fix(analyze): resolve root directory imports to index files | `f60938d` | 1 file, +13/−1 |
| [2451](https://github.com/erkamyaman/rust-anything/pull/2451) | erkamyaman/rust-anything | — | fix(ruby-codegen): avoid shadow local names that match parameters | `ae4e700` | 1 file, +121/−22 |
| [2452](https://github.com/erkamyaman/rust-anything/pull/2452) | erkamyaman/rust-anything | — | fix(python-codegen): keep string defaults that use the other quote | `9a59942` | 1 file, +19/−3 |
| [2453](https://github.com/erkamyaman/rust-anything/pull/2453) | erkamyaman/rust-anything | — | fix(process): stop waiting on stdin when a descendant holds it | `8118da3` | 1 file, +53/−0 |
| [2454](https://github.com/erkamyaman/rust-anything/pull/2454) | erkamyaman/rust-anything | — | fix(whole-app): ignore entry-point words in comments and strings | `dadd484` | 1 file, +38/−3 |
| [2455](https://github.com/erkamyaman/rust-anything/pull/2455) | erkamyaman/rust-anything | — | fix(csharp-codegen): unescape method names in driver targets | `1a8b45f` | 1 file, +54/−1 |
| [2474](https://github.com/erkamyaman/rust-anything/pull/2474) | erkamyaman/rust-anything | — | fix(java-codegen): avoid generated locals that match method parameters | `7ec6ac9` | 1 file, +180/−45 |
| [2475](https://github.com/erkamyaman/rust-anything/pull/2475) | erkamyaman/rust-anything | — | fix(explain): ignore commented-out functions in brief signatures | `bcafd5b` | 1 file, +116/−6 |
| [2476](https://github.com/erkamyaman/rust-anything/pull/2476) | erkamyaman/rust-anything | — | fix(bridge): keep string literals and keys when substituting type parameters | `cbf6078` | 1 file, +97/−6 |
| [2477](https://github.com/erkamyaman/rust-anything/pull/2477) | erkamyaman/rust-anything | — | fix(php-codegen): validate marker-shaped values before decoding | `b1a7757` | 1 file, +32/−5 |
| [2478](https://github.com/erkamyaman/rust-anything/pull/2478) | erkamyaman/rust-anything | — | fix(mutation): skip qualified test attributes | `cbf5c7d` | 2 files, +18/−1 |
| [2479](https://github.com/erkamyaman/rust-anything/pull/2479) | erkamyaman/rust-anything | — | fix(sourcemap): treat URL schemes case-insensitively | `ac1e930` | 1 file, +55/−6 |
| [2485](https://github.com/erkamyaman/rust-anything/pull/2485) | erkamyaman/rust-anything | — | fix(python-harness): decode dataclass init=False and derived fields | `09af3ea` | 1 file, +21/−1 |
| [2486](https://github.com/erkamyaman/rust-anything/pull/2486) | erkamyaman/rust-anything | — | fix(go-codegen): keep wire schema names distinct for case-only exports | `22a270b` | 1 file, +47/−1 |
| [2487](https://github.com/erkamyaman/rust-anything/pull/2487) | erkamyaman/rust-anything | — | fix(swift-codegen): keep unsigned range in shorthand dictionaries | `9c252fe` | 1 file, +48/−0 |
| [2488](https://github.com/erkamyaman/rust-anything/pull/2488) | erkamyaman/rust-anything | — | fix(c-codegen): escape struct tags that are Rust keywords | `77f1227` | 1 file, +62/−6 |
| [2489](https://github.com/erkamyaman/rust-anything/pull/2489) | erkamyaman/rust-anything | — | fix(powershell-codegen): require exact marker values when decoding | `a2a1479` | 1 file, +28/−9 |
| [2493](https://github.com/erkamyaman/rust-anything/pull/2493) | erkamyaman/rust-anything | — | fix(profile): keep sources under library-named checkout folders | `68902c6` | 1 file, +35/−8 |
| [2494](https://github.com/erkamyaman/rust-anything/pull/2494) | erkamyaman/rust-anything | — | fix(nested): decode short base64 JSON payloads | `027d742` | 1 file, +44/−1 |
| [2495](https://github.com/erkamyaman/rust-anything/pull/2495) | erkamyaman/rust-anything | — | fix(fuzz): require tuple values to match the declared length | `3cc3268` | 1 file, +14/−3 |
| [2496](https://github.com/erkamyaman/rust-anything/pull/2496) | erkamyaman/rust-anything | — | fix(anneal): pass request and receipt paths relative to the crate | `da7c076` | 1 file, +21/−2 |
| [2497](https://github.com/erkamyaman/rust-anything/pull/2497) | erkamyaman/rust-anything | — | fix(tswire): keep runtime helper JS names apart from exports | `dcff51c` | 1 file, +138/−8 |
| [2498](https://github.com/erkamyaman/rust-anything/pull/2498) | erkamyaman/rust-anything | — | fix(gate): recognize leading-dot floats in original number scans | `07b8bf1` | 1 file, +28/−2 |
| [2499](https://github.com/erkamyaman/rust-anything/pull/2499) | erkamyaman/rust-anything | — | fix(batch): keep escaped quotes in Ruby parameter defaults | `1441322` | 1 file, +18/−7 |
| [2500](https://github.com/erkamyaman/rust-anything/pull/2500) | erkamyaman/rust-anything | — | fix(delivery): count the real envelope when outlining objects | `573b359` | 1 file, +25/−1 |
| [2501](https://github.com/erkamyaman/rust-anything/pull/2501) | erkamyaman/rust-anything | — | fix(package): reject version ranges when pinning the original CLI | `e2faa6c` | 1 file, +14/−4 |
| [2502](https://github.com/erkamyaman/rust-anything/pull/2502) | erkamyaman/rust-anything | — | fix(stdlib-copies): parse Python imports with trailing comments | `d6b0895` | 1 file, +23/−3 |
| [2503](https://github.com/erkamyaman/rust-anything/pull/2503) | erkamyaman/rust-anything | — | fix(front-door): ignore comment markers inside literals when keeping helper modules | `9565447` | 1 file, +117/−1 |
| [2504](https://github.com/erkamyaman/rust-anything/pull/2504) | erkamyaman/rust-anything | — | fix(risks): detect TS regex literals after arrows and array openers | `bf4563b` | 1 file, +3/−1 |
| [2505](https://github.com/erkamyaman/rust-anything/pull/2505) | erkamyaman/rust-anything | — | fix(android): rank final SDK and NDK releases above release candidates | `af74176` | 2 files, +52/−14 |
| [2506](https://github.com/erkamyaman/rust-anything/pull/2506) | erkamyaman/rust-anything | — | fix(batch): sanitize non-alphanumeric export names for batch types | `2df09f3` | 1 file, +29/−6 |
| [2507](https://github.com/erkamyaman/rust-anything/pull/2507) | erkamyaman/rust-anything | — | fix(spec): ignore longer macro names in placeholder scan | `b8e00dc` | 1 file, +39/−1 |
| [2508](https://github.com/erkamyaman/rust-anything/pull/2508) | erkamyaman/rust-anything | — | fix(tolerance): recognize leading-dot floats in output lines | `71b4528` | 1 file, +26/−5 |
| [2509](https://github.com/erkamyaman/rust-anything/pull/2509) | erkamyaman/rust-anything | — | fix(setup): write through symlinks with missing targets | `7ef2a70` | 1 file, +61/−2 |
| [2510](https://github.com/erkamyaman/rust-anything/pull/2510) | erkamyaman/rust-anything | — | fix(shadow): ignore comments and literals when detecting default exports | `5d8396c` | 1 file, +112/−1 |
| [2513](https://github.com/erkamyaman/rust-anything/pull/2513) | erkamyaman/rust-anything | — | fix(csharp-harness): check only the current platform's library | `b1d184b` | 1 file, +34/−8 |
| [2514](https://github.com/erkamyaman/rust-anything/pull/2514) | erkamyaman/rust-anything | — | fix(obligations): use cooked template text for shell expansion | `d2dafd1` | 1 file, +33/−1 |
| [2515](https://github.com/erkamyaman/rust-anything/pull/2515) | erkamyaman/rust-anything | — | fix(doctor): report missing skill files as outdated | `d3c5fc2` | 1 file, +16/−4 |
| [2516](https://github.com/erkamyaman/rust-anything/pull/2516) | erkamyaman/rust-anything | — | fix(python-obligations): follow parser factories returning constructors | `8005da7` | 1 file, +37/−3 |
| [2517](https://github.com/erkamyaman/rust-anything/pull/2517) | erkamyaman/rust-anything | — | fix(ts-obligations): expand chained yargs alias groups to a fixed point | `9779ab3` | 1 file, +32/−3 |
| [2518](https://github.com/erkamyaman/rust-anything/pull/2518) | erkamyaman/rust-anything | — | fix(ts-exports): ignore declare fields when blocking classes | `f380789` | 1 file, +13/−1 |
| [2519](https://github.com/erkamyaman/rust-anything/pull/2519) | erkamyaman/rust-anything | — | test(fuzz): make Ctrl-C recovery test stable under load | `1f379d5` | 1 file, +132/−11 |
| [107](https://github.com/fazibear/colorize/pull/107) | fazibear/colorize | #101 | Preserve non-SGR ANSI escape sequences during colorize | `5ffad4a` | 4 files, +40/−3 |
| [10079](https://github.com/jekyll/jekyll/pull/10079) | jekyll/jekyll | #9627 | Inject LiveReload into pages without a head tag | `007d992` | 2 files, +45/−4 |
| [10080](https://github.com/jekyll/jekyll/pull/10080) | jekyll/jekyll | #10012 | fix(new): stop using deprecated Gemfile platform names | `b79fb28` | 3 files, +11/−3 |
| [202](https://github.com/jpechaves/steam_api/pull/202) | jpechaves/steam_api | #143 | fix(config): redact the API token in Configuration#to_h | `da0c3c4` | 3 files, +27/−1 |
| [203](https://github.com/jpechaves/steam_api/pull/203) | jpechaves/steam_api | #146 | fix(errors): keep ApiError messages encoding-safe and bounded | `49e8578` | 3 files, +27/−4 |
| [204](https://github.com/jpechaves/steam_api/pull/204) | jpechaves/steam_api | #175 | fix(release): fail when a git capture command fails | `b4b2c7a` | 2 files, +60/−5 |
| [205](https://github.com/jpechaves/steam_api/pull/205) | jpechaves/steam_api | #187 | fix(bin): harden CLI parsing and setup pinning | `7e4c352` | 9 files, +315/−32 |
| [206](https://github.com/jpechaves/steam_api/pull/206) | jpechaves/steam_api | #152 | fix(errors): map 504 and 451 and retry gateway timeouts | `70dfdb0` | 7 files, +36/−14 |
| [207](https://github.com/jpechaves/steam_api/pull/207) | jpechaves/steam_api | #149 | fix(response): accept bodies parsed by Faraday JSON middleware | `ed23a01` | 5 files, +38/−2 |
| [208](https://github.com/jpechaves/steam_api/pull/208) | jpechaves/steam_api | #145 | fix(models): harden store search and DLC unwrap against malformed payloads | `ea1a341` | 4 files, +55/−3 |
| [209](https://github.com/jpechaves/steam_api/pull/209) | jpechaves/steam_api | #193 | docs: repair contributor orientation and CoC contact | `5e88bb9` | 2 files, +9/−5 |
| [210](https://github.com/jpechaves/steam_api/pull/210) | jpechaves/steam_api | #194 | chore: add repo hygiene config and Rake tasks | `96b58a5` | 8 files, +39/−4 |
| [211](https://github.com/jpechaves/steam_api/pull/211) | jpechaves/steam_api | #192 | docs(model): expose Model.fields and keep the manual in sync | `be7dd0c` | 6 files, +357/−11 |
| [725](https://github.com/meilisearch/meilisearch-ruby/pull/725) | meilisearch/meilisearch-ruby | #703 | Add render_template client method | `e439bed` | 3 files, +70/−0 |
| [726](https://github.com/meilisearch/meilisearch-ruby/pull/726) | meilisearch/meilisearch-ruby | #707 | Add foreign keys settings methods | `93add67` | 5 files, +177/−34 |
| [186](https://github.com/pandaman64/lean-regex/pull/186) | pandaman64/lean-regex | — | Improve parser error messages | `aa6c849` | 4 files, +786/−573 |
| [339](https://github.com/rails/importmap-rails/pull/339) | rails/importmap-rails | #292 | Respect additional importmap paths in CLI commands | `c94370e` | 11 files, +259/−29 |
| [627](https://github.com/rails/jbuilder/pull/627) | rails/jbuilder | #428 | Document callable key format examples | `d214a7d` | 1 file, +10/−0 |
| [565](https://github.com/rails/sprockets-rails/pull/565) | rails/sprockets-rails | #519 | Warn when no asset resolver is configured | `f2d65c6` | 14 files, +71/−5 |
| [1421](https://github.com/redis/redis-rb/pull/1421) | redis/redis-rb | — | Document that pub/sub needs a dedicated connection | `9cab97f` | 1 file, +48/−0 |
| [1424](https://github.com/redis/redis-rb/pull/1424) | redis/redis-rb | — | Fix fork safety, timeout classes, pub/sub errors and command gaps | `3e98fe8` | 13 files, +545/−33 |
| [777](https://github.com/rust-lang/hashbrown/pull/777) | rust-lang/hashbrown | #775 | Document panic in get_disjoint_mut | `ffba150` | 1 file, +6/−2 |
| [2207](https://github.com/sinatra/sinatra/pull/2207) | sinatra/sinatra | #2106 | Allow any host when protection is disabled | `772b44e` | 4 files, +45/−0 |
| [879](https://github.com/tokio-rs/bytes/pull/879) | tokio-rs/bytes | #861 | Implement From<Cow<'static, str>> for Bytes | `3067a18` | 2 files, +20/−1 |
| [881](https://github.com/tokio-rs/bytes/pull/881) | tokio-rs/bytes | #807 | Add checked Bytes::try_slice | `b303b97` | 3 files, +82/−8 |

The table lists all 99 open pull requests on the profile on
2026-12-16, 06:43 UTC.
Merged and closed pull requests are listed below.

On 15 December 2026, BaaRai/ARTEX #1497 merged as `ba561626d8` and
jpechaves/steam_api #197 merged as `ccc39c6bbe`.

GitHub shows changes requested on `BaaRai/ARTEX` #1561;
`jpechaves/steam_api` #204, #206 and #211; and `redis/redis-rb` #1421.
The other open pull requests have no review decision, or they need review.

## Merged and closed since 11 December

Merged: 30 tracked pull requests. The `rust-anything` batch (#2299 to #2315,
17 pull requests) landed on 13 December, and #2349 and #2350 landed on 14
December. `laravel/rust` #205, #206 and #208 landed on 12 December.
`indexmap` #457 and `itertools` #1154 also merged. `steam_api` #196 and #199
and `BaaRai/ARTEX` #1493 and #1496 merged on 14 December. `steam_api` #197 and
`BaaRai/ARTEX` #1497 merged on 15 December.

Closed without merge: `laravel/rust` #204, #207, #209, #210, #211 and #215
(the skill docs were replaced by a later batch), `sharkdp/fd` #2259 (the
reviewer declined the `./` prefix design), `redis-rb` #1420 (replaced by
#1424), `indexmap` #458 and `BaaRai/ARTEX` #1492 (duplicate of #1376).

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

Terminal-table #155 had no checks on its branch. Its local suite passed 167
examples. Indicatif #877 had 11 passing checks. The six rows added on 14 and
15 December passed all their checks.

These are the merged pull requests with notes here. The profile has 74 other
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

The branch `bindles/colored-hex-non-ascii` remains on the fork. It rejected
non-ASCII hex input and covered both the short and long forms.

## 16 December Rust branch check

Checked the four Rust branches on 2026-12-16. None is merged and none has an
open or closed pull request. All five related issues (#10810, #3154, #1760,
#2033 and #5798) are still open. No comment asks for an answer, so no comment
was posted.

Both jj branches were six commits behind `origin/main`. They were rebased onto
current `main` and force-pushed to the jj fork. The new heads are `ff2c918`
for copy detection and `e056283` for `jj purge`. After the rebase,
`test_diff_command` passes 40 tests, `test_git_backend` passes 7 tests,
`test_purge_command` passes 8 tests, and nightly `cargo fmt --all -- --check`
passes in both clones.

The fd branch is based on current `master` and still has two commits. It fixes
both #1760 and #2033. Two other open pull requests, #2041 and #2061, also fix
#2033; both conflict with current `master` and neither has a review. The
helix branch is based on current `master` and has one commit. No language
ships a `conceal.scm` query yet, so users need a local query file to see
conceal at work. The helix changes were not viewed in a real terminal.

Next steps, in order:

1. Split the fd #2033 commit into its own branch before opening a pull
   request, or coordinate with #2041 and #2061. One issue per pull request is
   easier to review.
2. Add first-party Helix conceal queries for one or two languages and test
   them with `cargo xtask query-check`.
3. Allow empty Helix conceal replacements. The query code rejects an empty
   `conceal` value, so queries cannot hide markup.
4. Add Windows or platform-neutral tests for fd parallel batch mode. The new
   integration tests return early on Windows.
5. Add memory bounds or spooling for fd parallel batch output.
6. Rename or alias `jj purge --ignored` to `--include-ignored` to match
   `jj file track`.
7. Measure the #10810 reproduction and add a Helix large-file conceal
   benchmark before more optimization.

## Branches without a pull request

| Branch | Repository | Head | Base | Content |
|---|---|---|---|---|
| `bindles/copy-detection-path-filter` | jj-vcs/jj fork | `ff2c918` | upstream `main`, 1 commit | No PR; path filter for copy detection (#10810). 8 files, +420/−75; focused tests pass after rebase |
| `bindles/jj-purge` | jj-vcs/jj fork | `e056283` | upstream `main`, 1 commit | No PR; add `jj purge` (#3154). 11 files, +1051/−101; 8 tests pass after rebase |
| `bindles/fd-exec-batch` | sharkdp/fd fork | `1bbc0dc` | upstream `master`, 2 commits | No PR; parallel `--exec-batch` (#1760) and ordered batch commands (#2033). 9 files, +731/−34 |
| `bindles/helix-conceal` | helix-editor/helix fork | `e379fce` | upstream `master`, 1 commit | No PR; conceal mode (#5798). 18 files, +862/−25; UI not viewed in a terminal |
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
`main` (`e9d4217e`); every local branch with unique work is pushed to the fork.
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
- fd #2259 has a new design on 2026-12-11: `{/}` and `{/.}` use the path when
  the file name starts with `-`. The design is posted as a PR comment, and the
  code is pushed. It waits for the maintainer.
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
- The four Rust branches (copy detection, `jj purge`, fd parallel batch and
  helix conceal) have no pull request yet. All five related issues remain
  open; no review comment needs an answer. Heads and checks are in the
  16 December Rust branch check section.
- Top follow-ups for those branches: split fd #2033 from #1760 because open
  PRs #2041 and #2061 cover #2033; add Helix conceal queries and empty
  replacements; add Windows fd tests; align `jj purge --ignored` with
  `jj file track --include-ignored`.
