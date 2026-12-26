# Language reference

Status: **smoke** means a minimal program ran in a test environment on 2026-12-26; this is not a test of the skill or ecosystem. **doc** means guidance only. Unlisted languages are handled by researching official documentation. Confirm current tool names and versions before use.

| Language | Toolchain | Packages | Test | Lint or format | Status |
|---|---|---|---|---|---|
| Python | CPython, PyPy | pip, uv, Poetry | pytest | ruff | smoke |
| JavaScript | Node.js, Deno, Bun, browsers | npm, pnpm, yarn | Vitest, Jest, Playwright | ESLint, Prettier | smoke |
| TypeScript | tsc, Node.js, Deno, Bun | npm, pnpm | Vitest, Jest | typescript-eslint | smoke |
| Java | JDK | Maven, Gradle | JUnit | Checkstyle, SpotBugs | smoke |
| Kotlin | kotlinc, JDK | Gradle | JUnit, Kotest | ktlint, detekt | doc |
| Swift | Xcode, swiftc | Swift Package Manager | XCTest, Swift Testing | SwiftLint | doc |
| Objective-C | Clang, Xcode | CocoaPods, SPM | XCTest | clang-format | doc |
| Dart | Dart SDK, Flutter | pub | dart test, flutter test | dart analyze | doc |
| C | GCC, Clang, MSVC | vcpkg, Conan | Unity, CTest | clang-tidy | smoke |
| C++ | GCC, Clang, MSVC, CMake | vcpkg, Conan | GoogleTest, Catch2 | clang-tidy | smoke |
| C# | .NET SDK | NuGet | xUnit, NUnit | dotnet format | doc |
| F# | .NET SDK | NuGet | Expecto | Fantomas | doc |
| VB.NET | .NET SDK | NuGet | MSTest | .NET analyzers | doc |
| Go | go | Go modules | go test | go vet, golangci-lint | doc |
| Rust | rustc, cargo | cargo | cargo test | clippy, rustfmt | doc |
| Ruby | CRuby | Bundler, gem | RSpec, minitest | RuboCop | doc |
| PHP | PHP | Composer | PHPUnit, Pest | PHPStan | doc |
| Perl | perl | CPAN | prove | Perl::Critic | smoke |
| R | R | CRAN, renv | testthat | lintr | doc |
| Julia | julia | Pkg | Test | JuliaFormatter | doc |
| MATLAB | MATLAB (commercial) | Add-Ons | matlab.unittest | Code Analyzer | doc |
| Octave | GNU Octave | pkg | built-in test | none common | doc |
| Fortran | gfortran | fpm | test-drive | fprettify | doc |
| Scala | scalac | sbt, Mill | MUnit, ScalaTest | scalafmt | doc |
| Groovy | groovy | Gradle | Spock | CodeNarc | doc |
| Clojure | Clojure CLI | deps.edn, Leiningen | clojure.test | clj-kondo | doc |
| Elixir | elixir | Mix, Hex | ExUnit | Credo | doc |
| Erlang | erl | rebar3 | EUnit | elvis | doc |
| Haskell | GHC | Cabal, Stack | Hspec | HLint | doc |
| OCaml | ocaml | opam, dune | Alcotest | ocamlformat | doc |
| Lua | Lua, LuaJIT | LuaRocks | busted | luacheck, StyLua | doc |
| Zig | zig | build.zig.zon | zig test | zig fmt | doc |
| Nim | nim | nimble | unittest | nimpretty | doc |
| Crystal | crystal | shards | spec | ameba | doc |
| D | dmd, ldc | dub | unittest blocks | D-Scanner | doc |
| V | v | vpm | v test | v fmt | doc |
| Odin | odin | vendored folders | odin test | odin check | doc |
| Bash | bash | system packages | bats | ShellCheck, shfmt | smoke |
| Zsh | zsh | plugin managers | zunit | zsh -n | doc |
| Fish | fish | fisher | fishtape | fish_indent | doc |
| PowerShell | pwsh | PowerShell Gallery | Pester | PSScriptAnalyzer | doc |
| Batch | cmd.exe | none | manual | manual review | doc |
| SQL | SQLite, PostgreSQL, MySQL | none | pgTAP, fixtures | SQLFluff | smoke |
| PL/SQL | Oracle Database | none | utPLSQL | SQL Developer | doc |
| T-SQL | SQL Server | none | tSQLt | SQLFluff | doc |
| HTML | browsers | none | Playwright | HTMLHint | doc |
| CSS | browsers | npm | visual regression | Stylelint | doc |
| SCSS and Sass | Dart Sass | npm | compile check | Stylelint | doc |
| Solidity | solc, Foundry, Hardhat | npm, forge | forge test | Slither, solhint | doc |
| Vyper | vyper | pip | Ape, Titanoboa | compiler checks | doc |
| Move | Sui or Aptos CLI | Move.toml | move test | move prover | doc |
| Assembly | NASM, GAS, ARM and AVR tools | none | emulator tests | manual review | doc |
| WebAssembly | wat2wasm, Wasmtime | language dependent | host tests | wasm-validate | doc |
| Verilog | Icarus, Verilator | FuseSoC | cocotb | Verilator lint | doc |
| SystemVerilog | Verilator, vendor tools | FuseSoC | UVM, cocotb | Verible | doc |
| VHDL | GHDL | FuseSoC | VUnit | VSG | doc |
| Arduino | arduino-cli | Library Manager | hardware tests | compiler warnings | doc |
| Prolog | SWI-Prolog | packs | PlUnit | built-in warnings | doc |
| Common Lisp | SBCL | Quicklisp | FiveAM | SBCL warnings | doc |
| Scheme | Guile, Chez | implementation specific | SRFI 64 | manual | doc |
| Racket | racket | raco pkg | rackunit | raco fmt | doc |
| LaTeX | TeX Live | tlmgr | build log | chktex | doc |
| Typst | typst | Typst Universe | compile check | typstyle | doc |
| Markdown | any renderer | none | link check | markdownlint | doc |
| Scratch | Scratch editor | extensions | run project | manual | doc |
| Blockly | Blockly library | npm | generated-code tests | manual | doc |
| GDScript | Godot | Asset Library | GUT | gdlint | doc |
| GLSL, HLSL, WGSL | glslang, DXC, naga | none | render tests | validator | doc |
| CUDA and OpenCL | nvcc, OpenCL SDK | vendor | unit tests | compiler warnings | doc |
| HCL (Terraform) | terraform, OpenTofu | registry | terraform test | tflint | doc |
| Nix | nix | flakes | nix flake check | statix | doc |
| Dockerfile and Compose | Docker, Podman | registries | container tests | hadolint | doc |
| YAML for Kubernetes and Ansible | kubectl, ansible | Helm, Galaxy | Molecule | kubeconform, ansible-lint | doc |
| COBOL | GnuCOBOL, IBM | copybooks | COBOL Check | compiler checks | doc |
| Ada | GNAT | Alire | AUnit | GNATcheck | doc |
| Pascal and Delphi | Free Pascal, Delphi | OPM, GetIt | FPCUnit, DUnitX | compiler hints | doc |
| ABAP | SAP system | abapGit | ABAP Unit | ATC | doc |
| Apex | Salesforce CLI | unlocked packages | Apex tests | PMD | doc |
| Wolfram Language | Wolfram Engine | paclets | VerificationTest | manual | doc |
| SAS and Stata | commercial runtimes | built-in, SSC | assertion scripts | manual | doc |

## Frameworks and platforms
| Area | Examples |
|---|---|
| Web frontend | React, Next.js, Vue, Nuxt, Angular, Svelte, Astro |
| Backend | Express, NestJS, FastAPI, Django, Flask, Spring Boot, ASP.NET Core, Rails, Laravel, Gin, Axum |
| Mobile and desktop | Jetpack Compose, SwiftUI, Flutter, React Native, Tauri, Electron, Qt, .NET MAUI |
| Games | Godot, Unity, Unreal, Bevy, Phaser |
| Data and AI | NumPy, pandas, PyTorch, TensorFlow, scikit-learn, Spark |

## For any project
Read manifests and lock files first. Use the project's build system. Debug from a minimal reproduction, profile before optimising, lint and test before delivery, and get approval before deploying.
