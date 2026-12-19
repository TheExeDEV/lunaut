# Changelog

## [Unreleased]

## [0.2.9] - 2026-12-19

### Changed

- Sync to upstream Luau 0.751

## [0.2.8] - 2026-12-16

### Fixed

- Alias paths in `.luaurc` expand `~`, `$HOME` and `${HOME}` and resolve symlinks, so projects set up by `lute setup --with-luaurc` resolve `@aliases` like they do in `luau-lsp`

## [0.2.7] - 2026-12-12

### Changed

- Sync to upstream Luau 0.750

## [0.2.6] - 2026-12-05

### Changed

- Sync to upstream Luau 0.749

## [0.2.5] - 2026-11-26

### Added

- `--!ignore strict`, `nonstrict`, `nocheck` or `nolint`: a file directive only lunaut reads, so a file can be checked strictly in the editor while Roblox Studio and other tools see a different line such as `--!nocheck`. Several `--!ignore` lines add up, and without them the usual directives and `.luaurc` apply
- `--!noerror` hides every error and warning of a file

### Fixed

- A module with `--!nocheck` returns `any` to the files that require it with the new solver too, as it already did with the old one

## [0.2.4] - 2026-11-25

### Changed

- Sync to upstream Luau 0.748

## [0.2.2] - 2026-11-25

### Added

- With `lunaut.inlayHints.parameterTypes`, a `...` without an annotation gets a type hint too. Luau types such a `...` as `any`, so the hint is built from the calls of the function in the same file (`sum(1, 2)` gives `...: number`, mixed calls give a union) and is left out when there are none. Double-clicking it writes the annotation into the signature

### Fixed

- The extension build no longer pulls in the vulnerable `minimatch` 10 and `glob` 13: `@vscode/vsce` 4, with `minimatch` 11 forced for it; releases package with Node 22
- The CI and macOS workflows run with a read-only token

## [0.2.1] - 2026-11-25

### Added

- Definition files can carry every property of a `lunaut.definitions` entry as a comment line: `--!priority N`, `--!show_as_module true`, `--!show_description_message "text"` (the `message`) and `--!show_module_name_message "name"` (the `name`). Settings still win, and `--!lunaut_show_as_module` keeps working
- `lunaut.completion.imports.packageInternals` (off by default): also offer the modules inside crater packages that have a root module

### Fixed

- Auto-imports offer a crater package (a folder with `.crater-package` or `.crater-vendor`) as one module when it has an `init.luau`, like `vide` or `collections`, instead of every module inside it. A package without a root module, such as a library of modules, still offers its modules

## [0.2.0] - 2026-11-25

### Added

- The installer sets up Zed by itself: each release carries `lunaut-zed.tar.gz`, the built extension with its Luau grammar, and the installer unpacks it into Zed's extensions folder. Before, it only told you to look for Lunaut in Zed's extension list, where it is not listed yet. A dev extension linked there is left alone
- `lunaut.completion.imports.ignoreGlobs` (default `["**/_Index/**"]`, `luau-lsp.completion.imports.ignoreGlobs` works too): files that are never offered as auto-imports

### Fixed

- Auto-imports offer modules from `Packages`, `DevPackages`, `ServerPackages` and every other folder of the Rojo project, even when `lunaut.ignoreGlobs` excludes them, by reading the `ModuleScript`s of the sourcemap and loading the `$path` folders of `lunaut.rojo.projectFile`. Package internals under `_Index` stay hidden
- Auto-imported services show the class icon and modules the module icon, as in luau-lsp

### Removed

- Neovim and Helix support: the installer no longer offers them, and `editors/neovim` and `editors/helix` are gone. The uninstaller still removes the Neovim config installed by older versions

## [0.1.9] - 2026-11-23

### Added

- `lunaut.implicitSelf` (off by default): the implicit `self` of `function X:name() ... end` gets the type alias `X` when one without generics is in scope, as if it were `function X.name(self: X)`, with both solvers and in nested functions too. Only a plain name before `:` and a function closed with `end` count
- `lunaut.completion.imports.requireStyle` (`auto`, `alwaysRelative`, `alwaysAbsolute`, and `luau-lsp.completion.imports.requireStyle` works too) and `lunaut.completion.imports.aliasPath` (`shortest`, `longest`) decide how auto-imported `require` paths are written. Before, a file outside the folder got whichever `.luaurc` alias came first
- The Studio plugin can send only part of the place: **Settings** opens `ServerStorage.Lunaut_Settings`, a module with `include` and `exclude` lists of instances. Only included subtrees are sent and watched, excluded ones are skipped, and a broken module warns once and falls back to sending everything
- `lunaut update`: checks the latest release and installs it for this lunaut only, in its own folder, without touching editors or `PATH`. On Windows it moves the running `lunaut.exe` aside first, so a running language server does not block it. `--check` only reports, `--dry-run` prints what would run, `lunaut update 0.1.7` installs a given release, and copies that came with an editor extension are left to the extension
- The VS Code extension downloads a newer server from the GitHub releases in the background and offers to restart it (`lunaut.server.autoUpdate`, on by default; **Check for Server Updates** in the Lunaut menu), so a new Luau no longer waits for a Marketplace update
- A new Luau release becomes a lunaut release by itself: once the daily update builds and passes every test, it raises the version and starts the Release workflow
- Pull requests get a check for formatting, comments in C++, version changes, line endings, the installers and both editor extensions, and a coverage report on Codecov
- Issue templates for bug reports and feature requests, a security policy in `SECURITY.md`, and the lunaut logo in the README and as the VS Code extension icon
- `message` on a `lunaut.definitions` entry with `show_as_module`: completion shows it next to the module name instead of `definitions @name`, for example `{ "path": "types/database.d.luau", "name": "@fc_database", "show_as_module": true, "message": "Rows and tables of the funny-core database" }`

### Fixed

- Go to definition, the **Definitions** links in hover and the comment shown for a type such as `fc_reflection.func_member` from a `show_as_module` definition file point into that file, not into the file being edited, which also showed unrelated comments from the wrong file
- Signature help for a call with `:` skips the receiver even when the function type has no `self`, such as a field typed `(Account, number) -> ()`: `account:deposit(` now shows and highlights `number`

## [0.1.8] - 2026-11-22

### Added

- **Select Rojo Project** in the Lunaut menu and `Lunaut: Select Rojo Project`: lists every `*.project.json` in the workspace, marks the ones whose `$path` folders are missing and saves the choice in `lunaut.rojo.projectFile`

### Fixed

- A Rojo project in a subfolder, such as `bin/build.project.json`, gives a sourcemap whose paths start at the workspace root (`bin/core/init.luau`), not at the folder of the project
- Without `lunaut.rojo.projectFile` in the root, a project in the root wins over a `default.project.json` deeper down, and projects whose `$path` folders do not exist come last
- A project whose `$path` points nowhere, like `"$path": "src"` inside `src/default.project.json` (that is `src/src`), is reported with the path Rojo looked at instead of producing an empty sourcemap
- VS Code no longer runs `rojo sourcemap --watch` for a project in a subfolder, since it would write paths relative to that folder; the server regenerates the sourcemap instead

## [0.1.7] - 2026-11-22

### Added

- `lunaut.restartOnDefinitionChanges` (default `true`): turn it off and saving a `.d.luau` file no longer rebuilds the workspace, so you reload yourself with **Reload Definitions and FFlags** when the definitions are ready
- `--!lunaut_show_as_module true` or `false` at the top of a definition file does what `show_as_module` in settings does; the setting wins when both are given

### Fixed

- Definition files with `show_as_module` show up in type completion: `local car: b` offers `base`, and `base.` lists its types
- Types of a `show_as_module` file are reached only as `base.Vehicle`; a plain `Vehicle` is an unknown type instead of slipping past the module name. Definition files loaded after it can use `base.Vehicle` too

## [0.1.6] - 2026-11-21

### Fixed

- Your own `.d.luau` files can use every Roblox enum type, such as `Enum.KeyCode`, `Enum.UserInputState` or `Enum.ContextActionResult`; before, a definition file loaded after the Roblox types failed with `Unknown type 'Enum.KeyCode'`

### Changed

- The daily Luau update commits the new Luau version straight to `main` once the build and tests pass, instead of leaving an `auto/update-luau` branch for a pull request

## [0.1.5] - 2026-11-21

### Fixed

- Completing a child whose name is not a plain identifier, such as `Accessory (D4)`, inserts `rig["Accessory (D4)"]` instead of the broken `rig.Accessory (D4)`; quotes in the name are escaped and keywords such as `end` get brackets too

### Removed

- The quick fix that moved `@native` and `@[deprecated]` above a table field to the function, and the completion for attributes: Luau does not allow these attributes there, so the fix produced code that still did not compile

## [0.1.4] - 2026-11-21

### Added

- The Lunaut plugin for Roblox Studio (`LunautPlugin.rbxm` in every release): one **Lunaut** toolbar button opens a window with Start/Stop Sync, Send Once, Clear Editor, the port and Sync on Start, Silent Mode and Open on Start switches; it sends the instance tree of the open place to the editor, so instances that live only in Studio get types and completion. The installer can put it into Studio's plugin folder
- Rename and find references for type aliases, across modules through `require` (`types.Point`), and for globals across the workspace; built-in globals such as `print` are left alone
- A quick fix moves a misplaced attribute to its function: `@native` above `has_nodes = function()` becomes `has_nodes = @native function()`
- Completion for attributes after `@` and inside `@[ ... ]`: `native`, `deprecated` and a `deprecated { use, reason }` snippet
- A **Lunaut** button in the VS Code status bar opens a menu like Rojo's: server version, Install Roblox Studio Plugin, Studio sync on or off, Change Port, restart, reload, regenerate sourcemap, status, FFlags, definitions, docs and issues. It stays open while you use it and closes with Exit or Esc
- Zed and other editors get **Lunaut: Reload Workspace** and **Lunaut: Install Roblox Studio Plugin** in the code actions menu (`Ctrl+.`); the server downloads the plugin of its own version into Studio's plugin folder
- Definition files and FFlags reload without a restart: changing `lunaut.definitions`, FFlags or the Roblox security level, or saving a `.d.luau` file, rebuilds the workspace and keeps the open files

### Fixed

- A `require` of a file that does not exist is reported as `Unknown require` in non-strict files and with the new solver too, not only in `--!strict` files
- `lunaut analyze` uses less than half the memory (511 MB to 214 MB on a 220-file Roblox project): it no longer keeps the type graphs hover needs, nor the API documentation
- Zed block comments use `--[[ ]]`
- The server ignores a Studio plugin tree that has not changed, so Sync no longer keeps it busy re-checking open files
- VS Code applies on-type edits itself and puts the cursor in place, so `end` and `}` never leave the cursor on the wrong line
- The menu changes a setting where it is set (workspace or user), so Studio sync and the port toggle even when a project sets them


## [0.1.3] - 2026-11-21

### Added

- Typing `{` in a `"string"` now also adds the closing `}` and leaves the cursor between the braces: `` `hello {|}` `` (#7). `lunaut.format.closeInterpolation` turns the `}` off

### Fixed

- When `end` is inserted, the line with the cursor gets the indentation of the block body too, so editors that cannot indent an unfinished block (Zed) no longer leave the cursor at the start of the line
- VS Code keeps the cursor in place after any on-type edit, not only after `end`

## [0.1.2] - 2026-11-20

### Fixed

- An inserted `end` takes the indentation of the block it closes, so `for ... do` inside a function gets its `end` under the `for`, not at the function's level

## [0.1.1] - 2026-11-20

### Fixed

- The Zed extension runs the newest released server instead of whatever `lunaut` is on `PATH`, so an old copy from the installer no longer hides new versions; `PATH` is only a fallback when the download fails, and `lsp.lunaut.binary.path` still picks a server by hand
- The installer no longer puts the server on `PATH` for Zed, because the Zed extension downloads it

## [0.1.0] - 2026-11-20

### Added

- `end` is inserted in every editor through `textDocument/onTypeFormatting` on Enter: Zed, Neovim and Helix get it now, and VS Code uses the same path with the cursor kept on the new line
- `end` goes in front of text that follows the cursor: `foo(function()` + Enter gives `end)`, `, 2)` becomes `end, 2)`, and every block still open on the way out gets its own `end` at its own indentation
- `end` is also inserted when Enter is pressed after the last line of a block that has no `end` yet, not only right after `do`, `then` or `function()`
- Inlay hints respect `lunaut.inlayHints.typeHintMaxLength`: longer types are cut with `...`, the full type is in the tooltip, and a cut hint cannot be inserted
- Type display respects the `LuauTypeMaximumStringifierLength` and `LuauTableTypeMaximumStringifierLength` FFlags for the types it builds itself
- Tests for every setting that had none, and VS Code checks now run against the freshly built server

### Fixed

- `textDocument/documentSymbol` no longer fails in VS Code with "selectionRange must be contained in fullRange" while a line such as `const` is half typed (#4)
- An empty table `{}` is no longer shown as an unrelated empty alias such as `BatchDataStoreGetOptions` (#5)
- Inlay hints no longer overflow the stack on recursive types such as a metatable whose `__mul` returns the same metatable, which crashed the server
- A variable that already has a type annotation no longer gets a type hint that can be inserted again and again

### Changed

- Luau is a git submodule in `extern/luau` instead of a CMake download; clone with `--recursive`. The daily Luau update moves the submodule to the new tag together with `luau.version`, and CI checks that both match

## [0.0.9] - 2026-11-20

### Added

- `.lunaut-declare`: `lunaut init` writes a JSON file that tells other tools, crater first of all, that the project uses lunaut and what it supports: `api_version`, `lunaut_version`, feature versions, where settings live and which `luau-lsp.*` keys map to which `lunaut.*` keys, the exact format of `lunaut.definitions` and the commands with `--json`. The server adds missing keys on start and never renames or removes old ones; the file is hidden on Windows and is meant to be committed
- `lunaut declare [--json]` prints the same declaration for the installed lunaut, without a file in the project
- crater projects: package folders from `.crater-declare` (`sync.packages`, vendor folders, the `client`, `server` and `develop` folders) are added to `lunaut.ignoreGlobs`, so installed packages give no diagnostics
- `lunaut.definitions` also accepts a single path string
- The installer lists the editors it finds (VS Code, VS Code Insiders, Cursor, Windsurf, VSCodium, Zed, Neovim, Helix) and the terminal, and asks where to install lunaut; `LUNAUT_EDITORS` picks them without asking
- The uninstaller lists what it finds (the extension in each editor, the Zed extension and its downloaded servers, the Neovim config, the `lunaut` command, the download cache) and asks what to remove

### Changed

- The VS Code extension id is `theexe.lunaut-luau` because the Marketplace keeps the name `lunaut` reserved; its display name is Lunaut - Luau Language Server for the same reason

## [0.0.8] - 2026-11-19

### Added

- The Zed extension highlights Luau itself: grammar, highlighting, brackets, indentation and outline, so the separate Luau extension is no longer needed
- **Lunaut: Show Status** and **Lunaut: Regenerate Rojo Sourcemap** in the code actions menu of Zed, Neovim and other editors, through `workspace/executeCommand`

### Fixed

- Editors that pass `vscode` settings in `initializationOptions` are no longer mistaken for the VS Code extension, so inserting `end` works there

## [0.0.7] - 2026-11-19

### Added

- Zed extension in `editors/zed`: downloads the server for the platform from the latest release and runs it for Luau files

### Changed

- Roblox type definitions and API docs are downloaded from the `definitions` release of this repository, refreshed every day, instead of `luau-lsp.pages.dev`

### Fixed

- A Rojo project file in a subfolder (for example `game/default.project.json`) turns on Roblox mode and is used to generate the sourcemap
- `lunaut.rojo.executable` and `luau-lsp.sourcemap.rojoPath` given as a full path to the executable work instead of reporting that rojo is missing
- *Regenerate Rojo Sourcemap* shows the result or the reason it failed instead of opening an empty document

## [0.0.6] - 2026-11-19

### Fixed

- Method signatures no longer show empty generic lists such as `update<, , ...>`: unnamed generics are named `a`, `b`, ... and generics that only belong to `self` are hidden
- `game:GetService("Players")`, `part:Clone()` and `FindFirstChildWhichIsA` show the service or class type in hover and inlay hints instead of `Instance`
- A local narrowed by `if x == Enum.Item` checks keeps its declared type in hover and inlay hints, and every use of it gets the same semantic color
- A function returning a nested table such as `dummies.table` shows `{}` instead of the alias that contains the table

### Changed

- The VS Code extension is published as `theexe.lunaut`, and `lunaut.vsix` carries the server of every platform (Windows x64, Linux x64, macOS x64 and arm64) instead of only the Windows one; the extension starts the server for the machine it runs on
- Releases publish the extension to the VS Code Marketplace and Open VSX when the `VSCE_PAT` and `OVSX_PAT` secrets are set
- The `roblox` keyword is dropped from the extension because the Marketplace rejects it
- The type display code is split into `Core/TypeDisplay`, `TypeAliases`, `TypeComparer` and `TypeLookup`, and `textDocument/typeDefinition` lives in its own feature file
- clang-format no longer puts a return type on its own line

## [0.0.5] - 2026-11-18

### Added

- Go to declaration, type definition and implementation
- Go to definition for globals, extern type members and type names from `.d.luau` files
- `N references` code lenses above functions (`lunaut.codeLens.references`)
- Selection range, inline values for debuggers, monikers and type hierarchy for extern types
- Comments from any `.luau` file, including `.d.luau` definitions, in hover, completion and signature help, for functions, type declarations, intersections and table fields
- Completion items carry the comment above the field or function they insert
- Go to definition on type references, and the name in `type Name = ...` goes to the type declaration from the analyzer, not to its body
- Hover keeps the analyzer's alias name for named table types such as `LuaObject` or `Scheduler` instead of expanding the table
- Function hover keeps the annotated return alias, so `Line.new` is shown as `function library.new(wrap: string?): line` instead of an expanded, cyclic table
- Hover links named types to their definition, and `textDocument/typeDefinition` navigates to the alias declaration
- Signature help takes `@param` descriptions from the comment above the function
- Type statistics over `lunaut/typeStats` and `lunaut stats [paths] [--json]`: totals, origins, kinds, hierarchy and aliases
- Analyzer plugins: a versioned C ABI (`src/Lunaut/analyzer.h`) loads a custom Luau fork at runtime, supports the pre-0.743 and post-0.743 frontend APIs and reports incompatible plugins instead of crashing
- `lunaut.analyzer.enabled`, `lunaut.analyzer.path` and `lunaut.analyzer.diagnostics`
- `lunaut.completion.importKeyword`: insert auto-imports with `local` or `const`
- `lunaut.typeDisplay.aliases` and `lunaut.typeDisplay.refine`: turn off alias names or display simplification to get the analyzer's raw expanded types
- `lunaut.typeDisplay.unknownError`: display `*error-type*` as `unknown` in hovers and type hints, enabled by default
- `lunaut.inlayHints.autoRequire`: when an insertable hint refers to a type from another module, insert the missing `require` together with the `Module.type` annotation
- `lunaut.diagnostics.delay`: wait this many milliseconds after the last change before checking and publishing diagnostics, `1000` by default
- `"show_as_module": true` on a `lunaut.definitions` entry: display its types as if they came from a required module, for example `core.pointer`; the former `@core.pointer` spelling is still accepted in annotations

### Changed

- Syntax highlighting, brackets and indentation come from the luau-lsp grammar, so files look the same as with luau-lsp, and ```` ```luau ```` blocks in hovers are highlighted

### Fixed

- Malformed LSP params and exceptions while checking or publishing diagnostics are caught, so the server keeps running
- Hover on a table field shows `name: type` and its comment
- Hover on a value whose type is an intersection alias shows the alias name and its comment, including aliases from `.d.luau`
- Required modules keep the alias name from the module's annotated return (`service`, `scheduler`, `basis`, `obbvolume`, `luaobject`, ...) instead of an expanded or cyclic type, in both hover and inlay hints
- Annotated returns of generic aliases with defaults (`enumitem<T = enumobject?>`, `wrapper<T = number>`) keep the alias name too
- Loop variables over a function that returns a generic alias (`enumitem`, `marked`, ...) keep the alias name instead of an expanded, mutually recursive table
- Hover and inlay hints keep alias names for optional returns (`scheduler?`, `enumitem?`), local non-exported aliases (`net_event`), inline type arguments (`as<<scheduler>>`), casts and union or intersection values, instead of expanding the structural type
- Alias lookup prefers aliases from the type's own module, so structurally identical aliases from other files no longer win, while `textDocument/typeDefinition` still points at the right declaration
- Anonymous table annotations are shown as written (`{ iteminstance }`, `{ [iteminstance]: pointer }`) instead of a structural type with `tN` placeholders, in hover and inlay hints
- Alias lookup memoizes structural comparisons and filters candidates with a cheap shallow check, so inlay hints and hover on large files no longer spend seconds per variable
- Insertable inlay hints write visible raw table annotations (`{ iteminstance }`, `{ [string]: Service.scheduler }`) verbatim and skip aliases that are private to another module
- Definition files are stored with absolute paths, so hover links resolve for files opened outside the workspace root
- Reading input no longer flushes standard output concurrently with JSON-RPC writes, which corrupted frames and hung shutdown
- A union of the same alias represented as an intersection and as its merged table (for example `enumitem_shared_net_variant` from `variant or SharedNetVariant.Safe`) keeps the alias name instead of `alias | { ... }`
- Function types containing a variadic tail no longer render a doubled ellipsis such as `(......any)`
- Inlay return hints and function hovers render variadic tails through the alias-aware renderer, so `FuncDB:write` shows `...tval` instead of a structural `...argument | string | t1 where t1 = { ... }`
- Hover Definitions include every alias resolved while rendering, so a `const result = {}` inferred as `{observer_var}`, a `work_list | string` union, an intersection and `class.type` all link to their aliases
- Function hovers and function values add a Definition for the function itself
- Go to definition on a required module's function or method prefers its implementation (`Scheduler:whose()` goes to `Scheduler.luau`) and falls back to the type declaration, including intersection-typed owners
- Hovering a reserved word such as `local`, `const`, `if`, `return` or `end` shows nothing instead of a type
- Hovering the `function` keyword shows the normalized function type, with parameter and return aliases such as `line | string` instead of expanded structural tables
- Function hover normalizes parameter and return aliases the same way as locals, and hides inferred variadic tails that have no source `...`
- Primitive-like types never take a structural alias, so `any` no longer displays as `AdReward` and `string` as `ContentId`
- Defaulted generic aliases are compared through their defaults, so union aliases such as `observer_var` stay named instead of expanding to `(...) -> () | observer | thread`
- Inlay hints with a negated type are not offered as an insertable annotation, because `~` is not valid annotation syntax
- `show_as_module` annotations accept `Module.Type` and `@Module.Type`, and resolve to the same type as the bare global name
- Changes are debounced and changed modules are checked in one queued batch on up to eight threads, so an edit no longer rechecks the whole module synchronously for every keystroke

## [0.0.4] - 2026-11-16

### Changed

- Sync to upstream Luau 0.747

### Added

- `end` and `until` are inserted after Enter on a block opener, with a missing `then` or `do`
- Workspace symbols, document highlight, clickable `require` paths and call hierarchy
- Formatting with StyLua, and `{` in a string turns it into an interpolated string
- Quick fixes: sort imports, add type annotation, use string require in Rojo projects
- Diagnostics for the whole workspace with `lunaut.diagnostics.workspace`
- Roblox Studio companion plugin support (compatible with the luau-lsp plugin)
- The VS Code extension keeps `rojo sourcemap --watch` running
- Requests are queued and can be cancelled; diagnostics of dependents are published after the reply
- Configs for Neovim, Helix and Zed in `editors/`

### Fixed

- Build with Luau 0.743 and newer: `Luau::Frontend` now takes a `SolverMode` in its constructor, the old overload is gone

## [0.0.3] - 2026-11-06

### Changed

- Versions count up by 0.0.1 and carry over every ten: 0.0.9 is followed by 0.1.0, 0.9.9 by 1.0.0
- Earlier releases are renumbered: 0.1.0 is now 0.0.1, 0.2.0 is now 0.0.2
- The Release workflow can be started by hand to build any commit under any version

## [0.0.2] - 2026-11-06

### Added

- Inlay hints for variable types, parameter names, parameter types and return types, each with its own setting
- Documentation in hover, completion and signature help from the Roblox and Luau API docs and Moonwave comments
- Auto-imports of workspace modules and Roblox services in completion
- Semantic highlighting, quick fixes for lints and unknown globals, a `Color3` color picker and folding ranges with `--#region`
- `lunaut.documentationFiles` and `lunaut.disabledGlobals`
- luau-lsp settings (`luau-lsp.*`) are read as well, `lunaut.*` wins when both are set
- `LUNAUT_OFFLINE=1` turns off every download

### Changed

- Hover, completion details and signature help use the same format as luau-lsp

## [0.0.1] - 2026-11-05

### Added

- Language server over stdio: diagnostics, hover, completion, go to definition, document symbols, signature help
- Luau FFlags: enabled by default, synced with Roblox Studio, overrides from settings and the command line
- Definition files (`.d.luau`) with load priorities: settings, `--!priority` directive, globs and discovery
- Rojo: sourcemap requires (`script.Parent`, `game:GetService`, `WaitForChild`, `@self`, `@game`), instance types, sourcemap generation
- Roblox API definitions download and cache
- Roblox typing: `Instance.new`, `GetService`, `Clone`, `fromExisting`, `FindFirstChildWhichIsA` and friends, `IsA` refinement, `Enum.*` types
- `.config.luau` configs, `lunaut.baseLuaurc` and `lunaut.analyzeLuaFiles` settings
- Project settings from `.vscode/settings.json`, read by the server too (also by `lunaut analyze`)
- FFlag names and values validated and completed in `lunaut.fflags.override`
- Completion of aliases, folders and modules inside `require("...")`
- Hover shows `const x: T` for locals declared with `const`
- Find all references and rename across files for locals, module functions and table keys
- `lunaut analyze` and `lunaut flags` commands
- VS Code extension, installers, daily Luau update workflow
- Releases are built, tested and published automatically when the version changes

### Changed

- Sync to upstream Luau 0.742
