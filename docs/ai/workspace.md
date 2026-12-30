# Shared workspace

Migration date: 2026-12-29 America/Chicago.

## Plan recorded before implementation

Preserve main at 07abd94dad15d68e6ceef7da3f2c20148cc3ae58 and its dated backup. Add shared agent instructions and a credential-free compiler/console check. Compile into a temporary directory; copy titles.txt there because the app writes it on exit. Do not change any Java source, sample data, dependencies or introduce Maven/Gradle. There are seven Java source files in package Project1 and no build tool.

## Research
- [Claude project instructions](https://code.claude.com/docs/en/memory): keep durable shared instructions and import them from CLAUDE.md.
- [Developer AGENTS.md discussion](https://github.com/anthropics/claude-code/issues/995): one shared instruction file avoids provider-specific drift.
- [Oracle javac](https://docs.oracle.com/en/java/javase/17/docs/specs/man/javac.html): compile related sources together and use -d for a separate class output directory.

## Continue

Install a JDK and Python 3. Run python scripts/agent-check.py (py on Windows). It compiles all sources and checks view/exit in a disposable copy; the tracked catalog remains unchanged. To work interactively, use a copied catalog working directory with compiled Project1 classes on the classpath. No hosted deployment is configured in the tracked tree.

## Validation

Passed on Linux with OpenJDK 21.0.13.1: seven source files compiled, catalog view and exit succeeded, and tracked titles.txt remained byte-identical. The host lacked a javac launcher but its jdk.compiler module worked; the script supports both forms. Windows and all menu paths are not claimed tested.

## Platform follow-up

`python scripts/menu-check.py` adds ten disposable console sessions covering searches, invalid input, book add/restart/remove, sort and restoration. It passed on Linux with the original catalog and all Java sources unchanged. A read-only Windows/Linux hosted matrix is included; its actual receipt is required before claiming Windows acceptance. See [the plan](platform-validation-2026-12-29.md). Historical year limits and untested periodical-add behavior remain unchanged.
