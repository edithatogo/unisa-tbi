# Dependency maintenance qualification

## 17 December 2026 assessment

This records a proposed retirement of the six-line weekly GitHub Actions
Dependabot configuration from source
`3a16873945c4bbb5252b10d59d46dfce64509546`. The complete source tree is
`afd379e76dac345c428aceb5e68a748ad6ea468b`, with 141 entries and no truncation.
The proposal changes only that configuration and this record. Its retirement
scope is the former Actions updater and the supported, version-addressable
declarations observed below. Fresh native checks and normal receiving review
remain required; the prepared deletion does not establish reception.

The received [onboarding #4](https://github.com/edithatogo/unisa-tbi/pull/4)
inherits `github>edithatogo/renovate-config`. The unchanged local configuration
enables the pre-commit manager and requires independent review for every
dependency proposal, with both automerge controls disabled.

## Observed hosted coverage

[Dashboard #11](https://github.com/edithatogo/unisa-tbi/issues/11), updated at
`2026-12-17T00:50:10Z` after onboarding was received, reports 28 declarations
across five files and four managers. Its complete body has no warning or error
sections.

| Manager | Source matched to the dashboard |
| --- | --- |
| GitHub Actions | `step-security/harden-runner v2`, `actions/checkout v7.0.1` at its immutable revision, and the Ubuntu 24.04 runner in the privacy workflow |
| HTML | Three cdnjs assets in each of `case.html` and `interpret.html`: Moment 2.22.2 and the JavaScript/CSS assets for Tempus Dominus Bootstrap 4 version 5.0.1 |
| pip requirements | All 16 declarations in `requirements.txt`, preserving each existing constraint |
| pre-commit | All three external hook revisions: Gitleaks v8.30.1, mirrors-eslint v10.8.0 and pre-commit-hooks v6.0.0 |

The old Dependabot configuration covered GitHub Actions only. Both ordinary
action references in that scope are detected. The third `uses` reference is the
shared privacy composite at `985503bc8eae58e7d6ef36a6e5427d0077e0193c`.
Its [central maintenance contract](https://github.com/edithatogo/repository-standards/blob/f5ddb9438ee5fcd2583fb256549cc3a477a1d3af/docs/privacy-secrets-standard.md)
requires behavioral tests, hash-lock review, a canary and explicit consumer-pin
updates. This is an existing qualified manual-maintenance boundary; a synthetic
moving-branch annotation is not added.

A complete current open-PR read found only the separate security proposal #6
and no Dependabot PRs. No PR was closed, superseded or merged as part of this
assessment, and no historical removal chronology is inferred.

## Existing maintenance limitations

The following existing dependencies are absent from that hosted inventory.
Their absence does not establish an intentional manual owner or complete
dependency coverage.

| Source | Exact reference | Observed limitation |
| --- | --- | --- |
| `src/ui/templates/layout.html` | `https://stackpath.bootstrapcdn.com/bootstrap/4.5.0/css/bootstrap.min.css` | Versioned stylesheet with an existing `sha384` SRI attribute; outside the HTML manager's supported cdnjs host |
| `src/ui/templates/layout.html` | `https://code.jquery.com/jquery-3.5.1.slim.min.js` | Versioned script with an existing `sha384` SRI attribute; outside the supported cdnjs host |
| `src/ui/templates/layout.html` | `https://cdn.jsdelivr.net/npm/popper.js@1.16.0/dist/umd/popper.min.js` | Versioned script with an existing `sha384` SRI attribute; this host is not handled by the HTML manager |
| `src/ui/templates/layout.html` | `https://stackpath.bootstrapcdn.com/bootstrap/4.5.0/js/bootstrap.min.js` | Versioned script with an existing `sha384` SRI attribute; outside the supported cdnjs host |
| `src/ui/templates/layout.html` | `https://fonts.googleapis.com/icon?family=Material+Icons` | No version or integrity digest is authored for this external stylesheet |
| `Dockerfile` | `FROM python` | No authored tag or digest; Docker resolves an omitted tag as `latest`. No Docker declaration appears in the observed dashboard |

The [official HTML-manager documentation](https://docs.renovatebot.com/modules/manager/html/)
and [45.36.0 extractor source](https://github.com/renovatebot/renovate/blob/45.36.0/lib/modules/manager/html/extract.ts)
confirm cdnjs support and SRI handling. The four versioned omissions are a host
support limitation, not a refusal to handle SRI. Updating a URL without its
corresponding integrity value would not preserve the browser's integrity
contract. A different manager, CDN source or dependency policy requires its own
qualified change; none is introduced here. Docker's
[documented omitted-tag behavior](https://docs.docker.com/reference/dockerfile/#from)
does not establish a tested or immutable Python runtime for this application.

Ordinary Renovate handling explains the untagged image's omission. The Docker
manager extracts `python` without a current version or digest. With the normal
`pinDigests: false` default and no consumer/shared override, lookup returns no
updates or warnings and the `invalid-value` skip reason. The
[45.36.0 lookup source](https://github.com/renovatebot/renovate/blob/45.36.0/lib/workers/repository/process/lookup/index.ts)
implements this no-value branch, and its
[dashboard renderer](https://github.com/renovatebot/renovate/blob/45.36.0/lib/workers/repository/package-files.ts)
removes skipped declarations and empty files/managers. A local 44.166.0
extract-and-lookup check reproduced that result without requesting an image or
changing the Dockerfile. This is the expected floating-input limitation, not a
missing supported version declaration or a hosted configuration error.

`CONTRIBUTING.md` requires focused changes, actual validation evidence and the
existing review process; the Renovate configuration requires independent review
of dependency changes. The reviewed contribution guidance, README and source
configuration define no dedicated CDN/font/base-image update cadence, assigned
maintenance owner or manual qualification receipt for these six uncovered
references. The README
documents building and running a container, which does not qualify ongoing
base-image maintenance. These six baseline limitations remain open for separate
maintenance qualification. They are not labelled as intentional manual-owner
exceptions, and this bounded retirement does not claim complete application
dependency coverage.

## Validation boundary

The application, requirements, hooks, workflow, HTML assets and all data/model
code remain byte-identical to the receiving source. This assessment neither
executes data-dependent tests nor accesses PECARN data, Neptune services,
deployed applications or patient information. It makes no model, clinical,
runtime or release acceptance claim.

Source inventory, exact declaration matching, strict configuration validation,
the floating-image lookup check and documentation-link review passed for this
proposal. The local validator was Renovate 44.166.0, with its optional native
RE2 binding unavailable and its RegExp fallback warning retained. Fresh native
privacy checks and the normal current-head review and merge requirements still
apply; prior onboarding success is dated evidence.
