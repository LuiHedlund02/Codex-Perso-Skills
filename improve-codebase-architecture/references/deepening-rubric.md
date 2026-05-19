# Deepening Rubric

Use this rubric to evaluate whether a refactor is an architecture improvement rather than a rearrangement.

## Dependency Categories

In-process:
Pure computation, in-memory state, parsing, formatting, validation, orchestration without I/O. Usually deepenable directly. Merge shallow modules or hide them behind one deeper interface, then test behavior through that interface.

Local-substitutable:
Dependencies with reliable local stand-ins, such as an in-memory filesystem, local database, PGLite, fake queue, or test server. Deepenable when the stand-in can run in the normal test suite. Keep the stand-in as an internal testing adapter when possible.

Remote-owned:
Internal services across network, queue, or process seams. Define a port at the seam only when there is meaningful variation, usually production transport plus in-memory or test adapter. Keep orchestration in one deep module when that improves locality.

True external:
Third-party systems such as payment processors, email providers, identity providers, analytics platforms, or external APIs. Inject the dependency behind a narrow interface and test with a mock or fake adapter. Avoid exposing vendor vocabulary across the codebase unless the domain truly depends on it.

## Candidate Signals

Good deepening candidate:

- One behavior requires understanding many shallow modules.
- Callers repeat ordering, validation, error handling, authorization, retry, or mapping logic.
- Tests mock internals instead of proving behavior through a stable interface.
- A domain concept exists, but code names and seams do not match it.
- Bugs recur because the same decision is duplicated across call sites.
- AI agents or maintainers need to open many files before making a safe change.

Weak candidate:

- The proposal is mostly naming, formatting, or folder movement.
- The only evidence is that a file is large.
- A new interface would have only one adapter and no real variation.
- The refactor would hide important domain decisions or make behavior harder to inspect.
- Existing ADRs deliberately chose the current shape and current friction is minor.

## Evaluation Questions

- What interface facts must callers currently know?
- Which facts could move behind a deeper module?
- What behavior becomes easier to test through the interface?
- Which callers would get leverage from the new depth?
- Where would bugs and changes become more local?
- Which dependency category applies?
- What existing tests become obsolete once interface-level tests exist?
- Which ADRs or domain terms constrain the move?

## Testing Strategy

- Replace shallow-module tests with interface-level behavior tests when those tests become redundant.
- Keep tests focused on observable behavior through the interface.
- Use local stand-ins or adapters when dependencies cross I/O seams.
- Do not test past the interface unless the module shape is wrong or the seam is still too shallow.
- Preserve targeted regression tests for bugs that motivated the deepening.

## Ranking

Prefer candidates with:

- High leverage across several callers or workflows.
- Strong locality gains for future changes.
- Clear test simplification.
- Concrete file evidence.
- Low or bounded migration risk.
- Natural handoff into tracer-bullet refactor slices.
