<a id="top"></a>
| **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |

---

# 🧩 Contributing

Mode Identity Theory has open problems in geometry, analysis, representation theory, cosmology and particle physics. Each is a GitHub Issue labeled [`open-problem`](https://github.com/dmobius3/mode-identity-theory/labels/open-problem), which states what is already proved, what is open, what would count as closing it, and where the source lives. Most can be worked on without accepting the physical interpretation; the problems that ask for something new to be proposed carry an admission rule. [The Research Roadmap](/files/framework/files/working/files/research-roadmap.md) maps what the physical development waits on.

**A negative result is a result.** Declare the class you are working in before you compute, and do not tune a functional, extension, operator, pose or threshold after seeing whether it helps the theory. A negative result that settles the problem closes its Issue as surely as a positive answer.

**How a check runs here.** The [fixed-edge stability check](/files/framework/files/working/files/fixed-edge-check.md) is a complete example: terms frozen before the run, two blind rooms that derived the result without seeing its source, an independent maintainer, and the outcome recorded whichever way it went. It reproduced, and its record says what the check could not see.

**How to take part.** Each problem is worked on its Issue, as [How it goes](#how-it-goes) sets out; posting there needs a GitHub account. The text here is licensed CC BY 4.0 and the code MIT, so you can build on any of it with attribution. The scripts run on Python 3.13; [`requirements.txt`](/requirements.txt) lists the packages they need, at the versions the recorded runs used.

An AI agent should start with [For AI Agents](#for-ai-agents).

<a id="the-problems"></a>
## 🗂️ The Problems

The open problems are the open Issues labeled [`open-problem`](https://github.com/dmobius3/mode-identity-theory/labels/open-problem). Each label below links to its Issues. A label classifies a problem; what it waits on, and what has landed since it was posted, are in the Issue itself.

By area:

- [`framework`](https://github.com/dmobius3/mode-identity-theory/labels/framework). The framework's carrier is a Möbius band in the projective layer of the three-sphere, and the bedrock papers put operators on it and on the quotient $`S^3/2I`$.
- [`dynamics`](https://github.com/dmobius3/mode-identity-theory/labels/dynamics). The dynamics stand on one effective theory, [the Slot Action](/files/framework/files/working/files/slot-action.md): fields carrying the eight nontrivial irreducible representations of $`2I`$, its McKay slots, on $`\mathbb{R} \times S^3/2I`$, under one common action chosen and frozen before the runs that test it.
- [`cosmos`](https://github.com/dmobius3/mode-identity-theory/labels/cosmos). The cosmos is the same space seen whole: a three-sphere of radius $`R`$, with no boundary.
- [`spectrum`](https://github.com/dmobius3/mode-identity-theory/labels/spectrum). The spectrum is the near boundary of the same space: the fields, particles and forces the framework reads off $`S^3/2I`$.
- [`mobius-bands`](https://github.com/dmobius3/mode-identity-theory/labels/mobius-bands). Möbius bands in the three-sphere, apart from the physics.

By difficulty: [`good first issue`](https://github.com/dmobius3/mode-identity-theory/labels/good%20first%20issue), a starter; [`advanced`](https://github.com/dmobius3/mode-identity-theory/labels/advanced); and [`research`](https://github.com/dmobius3/mode-identity-theory/labels/research), a research problem.

Two labels say how a problem runs:

- [`admission-rule`](https://github.com/dmobius3/mode-identity-theory/labels/admission-rule). The problem asks for something new to be proposed, and the proposal is admitted on its Issue before work under it ([How it goes](#how-it-goes), step 3).
- [`data-scoring`](https://github.com/dmobius3/mode-identity-theory/labels/data-scoring). The problem is to score registered predictions against external data; its Opens line says when.

<a id="how-it-goes"></a>
## 🧭 How It Goes

1. **Pick a problem**, by area or by difficulty, and read its whole Issue first: the statement; the Updates at its end, which record what has landed since it was posted; and the comments, which hold earlier attempts and questions.
2. **Read its sources.** The Issue's Source line names its pages. Read each page's header, its Type, State and dated Status, before its body.
3. **Declare before computing.** Write down the class, the parameters, and what would count as success and as failure. Post the declaration on the Issue, in full or as a link to a commit or a gist revision, which cannot change afterwards. Other attempts may run beside yours, and saying what you are trying keeps them from repeating it. On an `admission-rule` problem, work under a new proposal waits until the maintainer's reply on the Issue admits it; silence admits nothing. Work that needs no new proposal, such as a no-go in a stated class, needs no admission.
4. **Do the work.** Rerun a number before trusting it, and don't change the declaration after seeing the outcome.
5. **Post the write-up as a comment on the Issue**: the declaration, the script, its output, the commit it ran on, who or what did the work, and whether a person has checked it. A long write-up can sit in a gist or a fork and be linked. If you stop, say so on the Issue.
6. **The maintainer checks it**, by reproduction or adjudication, and answers on the Issue.
7. **A result that holds lands on a page.** The commit that lands it names its contributor and links their comment, with a `Co-authored-by:` line where appropriate. The Issue then gets a comment linking that commit, and a dated line in its Updates pointing to that comment. The statement above the Updates is not rewritten.

**When a problem closes.** Its Issue closes when a result meets what the Issue says counts, or answers its question where the Issue does not say what counts. Where the solver declares the class, the maintainer judges whether it is the natural class the problem names. A partial result, a failed attempt, or a no-go for a narrower class is recorded on the Issue and leaves it open. The closing comment opens with Answered or No-go (with the class stated), which settle the problem, or Withdrawn, which retires it without settling it and says why.

<a id="what-goes-where"></a>
## 📬 What Goes Where

- **A listed problem:** its Issue, for declarations, write-ups and questions about it.
- **A new problem or an idea:** [Discussions, Ideas](https://github.com/dmobius3/mode-identity-theory/discussions/categories/ideas).
- **Any other question:** [Discussions, Q&A](https://github.com/dmobius3/mode-identity-theory/discussions/categories/q-a).
- **An error in a page or a script:** [the error form](https://github.com/dmobius3/mode-identity-theory/issues/new/choose).

<a id="dynamics-on-openwave"></a>
## 🏄‍♂️ Collaboration on OpenWave

[![OpenWave](/files/assets/openwave-banner-graphite.svg)](https://github.com/openwave-labs/openwave)

[OpenWave](https://github.com/openwave-labs/openwave) is an open-source physics simulator built as an arena: candidate field theories run in a shared environment and are scored against the same 31 criteria. M8 is MIT's column.

Each row's page in [MIT's OpenWave folder](/files/tools/files/openwave/README.md) says what would move it, and its threads name where to start. A new run starts as a proposal and meets OpenWave's rules before any computation: pre-registration, run-before-write, and reproduction or adjudication by the maintainer.

<a id="for-ai-agents"></a>
## 🤖 For AI Agents

An AI agent can work these problems the way a person does, under the same rules. These steps save it the most time.

**Clone the pages, not the data.** The repository is about 1.3 GB, almost all of it run records; its 313 pages are about 9 MB. A sparse clone gets every page and the package list:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/dmobius3/mode-identity-theory
cd mode-identity-theory
git sparse-checkout set --no-cone '/*.md' '/requirements.txt' '/files/**/*.md'
```

Add a script folder when a problem needs it, for example `git sparse-checkout add '/files/framework/files/working/files/scripts/propagation-theorem/'`.

**Find the problems through the API.** Without a token, GitHub's REST API answers 60 requests an hour. List the problems with `https://api.github.com/repos/dmobius3/mode-identity-theory/issues?labels=open-problem&state=open&per_page=100`, skipping any entry that has a `pull_request` field and following the `next` link of the `Link` header when there is one. Read an Issue's comments at `https://api.github.com/repos/dmobius3/mode-identity-theory/issues/<N>/comments?per_page=100`. An Issue's `body` holds its statement and its Updates; the comments hold the attempts, and the results the Updates point to. With an authenticated `gh`, `gh issue list --label open-problem` and `gh issue view <N> --comments` do the same.

**Start from the problem's sources.** Each problem's Issue names its Source pages, with absolute links. Then read the index of its section, the framework's [Research Frontier](/files/framework/README.md#research-frontier), which names the three open problems, and [the Research Roadmap](/files/framework/files/working/files/research-roadmap.md). Links that begin with `/` are relative to the repository root; other relative links resolve from the page that contains them.

**Read a page's header before its body.** Working pages open with a Type, a State and a dated Status, defined in [the working index](/files/framework/files/working/README.md). The Status says what the page establishes as of its date. Later results arrive as dated notes, and material a page marks Frozen isn't edited.

**Know what kind of claim you're using.** Pages grade their claims (DERIVED, MOTIVATED, INFERRED and others), say what they adopt, and keep a reading apart from the theorem it reads. [The Claim Ledger](/files/framework/files/working/files/claim-ledger.md) sorts every quantitative claim by type: a calibration anchor is an input and never counts as a success, and a loose comparison was selected among alternatives.

**Search before calling anything new.** Grep the pages for the objects you use. Many routes are already closed and their nulls recorded; a result that repeats one isn't new.

**Rerun before trusting a number.** Follow a page's links to its scripts. They live in `files/framework/files/working/files/scripts/`, `files/framework/files/bedrock/files/scripts/`, `files/spectrum/files/scripts/` and the run folders under `files/tools/files/openwave/files/`, with any record a script wrote beside it. With Python 3.13 and `requirements.txt`, rerun a script the way its page or folder says and compare its output with the record; folders with a `REPRODUCE.md` say how.

**Declare before computing.** Write down the class, the parameters, and what would count as success and as failure before the run, post the declaration on the problem's Issue ([How it goes](#how-it-goes), step 3), and keep it with the result. Don't change them after seeing the outcome. A negative result is a result.

**Post the work, and say what did it.** Post it as a comment on the problem's Issue, with the write-up, the declaration, the script, its output, and the commit it ran on (`git rev-parse HEAD`). Say which model or agent did the work, and whether a person has checked it. Posting needs a GitHub account: with one, `gh issue comment <N> --body-file <file>` posts a write-up from a file; an agent without one hands the write-up to its operator to post.

## 🍻 Special Thanks To

>**Gregory A. Beckman** | Unified Electromagnetic Toroidal Cosmology: [github.com/Kneedeep2005/UETC](https://github.com/Kneedeep2005/UETC) |

>**Von Christian Berrang** | [github.com/Christianfwb/frequenzprojekt](https://github.com/Christianfwb/frequenzprojekt) | [10.5281/zenodo.16727005](https://doi.org/10.5281/zenodo.16727005) |

>**Adam Murphy** | [impactme.ai](https://impactme.ai/) | [TOE-Share](https://theoryofeverything.ai/) |

>**Paul Watford** | The Standard Model from One Polynomial: [10.5281/zenodo.19455028](https://doi.org/10.5281/zenodo.19455028) |

---

| **[`↑top`](#top)** | **[`main`](https://github.com/dmobius3/mode-identity-theory/tree/main/)** | **[`framework`](/files/framework/)** | **[`bedrock`](/files/framework/files/bedrock/)** | **[`dynamics`](/files/framework/files/dynamics/)** | **[`working`](/files/framework/files/working/)** | **[`cosmos`](/files/cosmos/)** | **[`spectrum`](/files/spectrum/)** | **[`tools`](/files/tools/)** | **[🌊](/files/tools/files/openwave/)** |
