#!/usr/bin/env python3
"""Build the 400-folio critical source edition of the p-vs-np research archive.

Source chapters are reproduced in order, line by line, with soft wrapping for
print. This is an annotated source reader, NOT a completed P vs NP proof.
The canonical UTF-8 files under source/ remain the authoritative unwrapped text.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import textwrap

from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from pypdf import PdfReader

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "source"
PAGES = 400
FRONT = 20
BODY = PAGES - FRONT
SIZE = (612, 792)                    # US Letter academic research volume
SHIFT = SIZE[1]-648
LEFT, RIGHT = 54, 558
TEXT_WIDTH = RIGHT - LEFT
INK = colors.HexColor("#192B37")
ACCENT = colors.HexColor("#17677A")
SLATE = colors.HexColor("#667783")
PAPER = colors.HexColor("#FCFBF8")
MUTE = colors.HexColor("#ECF1F1")
SNAPSHOT = "42befe94e40f134829c2b6f2cdfdfc343565ce67"
ARCHIVE = "https://github.com/ornab74/p-vs-np/tree/" + SNAPSHOT

PARTS = [
    ("I. Research program and its status", [
        "README.md", "CURRENT_STATUS.md", "THEOREM_LEDGER.md",
        "PROOF_AUDIT.md", "MASTER_README.md"]),
    ("II. Formal language and witness reductions", [
        "FORMAL_LAYERED_LANGUAGE.md", "LAYERED_PINNING_ROUTE.md",
        "POSITIVE_HASH_HARDNESS.md", "LAYERED_AUDIT_SPEC.md",
        "POLYNOMIAL_FOCUS_TRANSFORM.md", "EXPLICIT_SRC_HASH.md",
        "EXACT_SPA_IDENTITY.md"]),
    ("III. Audits and their limits", [
        "AUDIT_TO_INFLUENCE.md", "REVIEW_AUGMENTED_HASH_AND_JUNTA_DRAFTS.md",
        "BLACK_BOX_AUDIT_SYNTAX_IMPOSSIBILITY.md", "GRAPH_BLIND_AUDIT_BARRIER.md"]),
    ("IV. Restricted circuit lower bounds", [
        "CANONICAL_MONOTONE_REPRESENTATION.md",
        "FUNCTION_DECOMPOSITION_AND_CLO_ROUTE.md", "COMPRESSION_BARRIER.md",
        "NEGATION_LIMITED_ENDGAME.md", "COMPLETE_FEW_NOT_LOWER_BOUND.md",
        "CERTIFIED_ORIENTATION_MODEL.md", "SPARSE_ORIENTATION_TRANSFER.md",
        "MIXED_NEGATION_SUPPORT_TRANSFER.md", "VERTEX_SUPPORT_ORIENTATION_TRANSFER.md",
        "ORIENTATION_MASS_BARRIER.md", "CERTIFICATE_MARGIN_ORIENTATION_THEOREM.md",
        "CERTIFICATE_TO_CLO_BARRIER.md"]),
    ("V. Local-oracle geometry and hard distributions", [
        "DUAL_RAIL_CLO_LOCALITY_BARRIER.md", "WITNESS_TEMPLATE_LOCALITY_CALCULUS.md",
        "AD_AUTOMATIC_LOCALITY_AND_ANCHOR_DESIGNS.md", "SOURCE_DISTRIBUTION_TRANSFER.md",
        "DISTRIBUTION_TRANSFER_REQUIREMENT.md", "ROBUST_CLO_CHARACTERIZATION.md",
        "GUARD_CLO_CONSTRUCTION.md", "CLIQUE_GUARD_COVER_TRADEOFF.md",
        "RAINBOW_RECTANGLE_HARDNESS.md"]),
    ("VI. KW protocols, reachability, and refutations", [
        "KW_ORIENTATION_DEFECT.md", "KW_DEFECT_PROGRAMMING_BARRIER.md",
        "HYBRID_CLO_PROTOCOL_CONTRACT.md", "KW_REACHABILITY_COMPILER.md",
        "ZERO_KW_DEFECT_SCAN_BARRIER.md", "MATCHING_PREFIX_REACHABILITY_AND_GLUE.md"]),
    ("VII. Approximation, error, entropy and cleanup", [
        "POINTWISE_CLEANUP_TRADEOFF.md", "RECTANGLE_VERTEX_COVER.md",
        "ORACLE_FIXING_SIMULATION.md", "ORACLE_CLOSURE_LOCALITY.md",
        "ORACLE_FIXING_EXACT_CLEANUP.md", "CLIQUE_REPAIR_CERTIFICATE_RIGIDITY.md",
        "SHARED_THRESHOLD_REPAIR.md", "MONOCHROMATIC_NEGATIVE_CLEANUP_HARDNESS.md",
        "ORACLE_FIXING_OPTIMIZATION_COMPLEXITY.md", "SOURCE_DISTRIBUTIONAL_MONOTONE_BOUND.md",
        "TAGGED_SMALL_BASE_CLEANUP_BARRIER.md", "ONE_SIDED_SYMMETRY_CLEANUP.md",
        "ORBITWISE_SYMMETRY_AMPLIFICATION.md", "POSITIVE_PROFILE_NORMAL_FORM.md",
        "POSITIVE_PROFILE_MASS_BOUND.md", "AVERAGE_ORACLE_CERTIFICATE_LOAD.md",
        "CONSTANT_FIXING_COVER_COMPLEXITY.md"]),
    ("VIII. Implementation and reproducibility", ["tools/run_verifiers.py"]),
]

# Each is a distinct editorial opening page. The mathematical source texts follow
# on folios 21-400. Their canonical bytes are mirrored under source/.
OPENING = [
    ("A Critical Edition, Not a Claimed Solution", [
        "This book records a large research effort around the P versus NP question. It is a proof-audit compendium: its chapters contain definitions, exact reductions, local-oracle constructions, quantitative bounds, counterexamples, executable verifiers, and open proof obligations. It does not claim to settle P versus NP.",
        "This distinction is central. A successful finite test of a proposed identity is not a universal theorem. A theorem for circuits with bounded negation or a restricted orientation model is not a lower bound for all polynomial-size Boolean circuits. An NP-completeness reduction is not itself a separation of complexity classes.",
        "The archival notes have been preserved as written at one source commit. Some older conjectures are explicitly contradicted by later work. Read the current theorem ledger and the later barrier chapters before adopting a claim from an earlier file. In this edition, the presence of a note is evidence of the research trail, not an independent peer-review endorsement.",
        "A useful scientific outcome can be negative: finding a counterexample to a bridge prevents a seemingly plausible but invalid proof. This edition treats those negative results as first-class contributions to understanding the scope of the program."]),
    ("The Question Being Investigated", [
        "P is the collection of decision problems solvable in deterministic polynomial time. NP is the collection of decision problems whose positive instances admit polynomial-size certificates verifiable in polynomial time. Whether these classes are equal remains one of the fundamental open problems of computer science.",
        "A frequently used strengthening asks whether NP is contained in P/poly, the class of problems solved by polynomial-size circuit families without a uniformity requirement. Establishing NP not contained in P/poly would imply P is different from NP. Proving a lower bound against only monotone circuits, only shallow circuits, or only circuits with restricted negations is not enough.",
        "The project uses a layered witness language and a graph-clique projection to expose possible circuit lower bounds. The reductions are meaningful only if all promises, hash constraints, input lengths, and witness extraction steps remain explicit. Several corrections in the archive concern exactly these obligations.",
        "Readers should keep separate three layers: the definition of the decision language, the circuit model under attack, and the proposed transfer from the language to an established lower bound. Most gaps occur in that third layer."]),
    ("Why CLIQUE Appears", [
        "CLIQUE asks whether an input graph contains a complete subgraph on k vertices. In a monotone formulation the edge-indicator variables can only switch from absent to present. Classical monotone circuit lower bounds for CLIQUE provide strong information about AND/OR computation without negated edges.",
        "A source hard pair used throughout these notes consists of pure k-cliques as positive inputs and complete (k-1)-partite graphs as negative inputs. The latter cannot contain a k-clique. These two sets are monotonically separable, and their symmetry enables exact probability calculations.",
        "Their distributions require care. A uniform nonconstant coloring of vertices is not the same distribution as a uniform surjective coloring into k-1 colors. Exact results in the archive account for this distinction. A quantitative theorem cannot silently transfer between measures.",
        "Most importantly, unrestricted circuits may use negations. Transferring a monotone lower bound to them requires a new representation theorem or another unrestricted argument. This is the central unproved step."]),
    ("The Architecture of a Complete Proof", [
        "A complete separation via this route would need a valid NP-complete language; a projection of an assumed small unrestricted circuit to a hard monotone graph problem; a rigorous conversion of that unrestricted computation to a model to which a published lower bound applies; and an asymptotic contradiction in a common parameter regime.",
        "The first and second steps can often be made exact. Restriction or projection preserves a circuit size bound only after every input substitution and auxiliary constraint has been accounted for. But an unrestricted Boolean circuit for a monotone function need not have a comparably small monotone implementation.",
        "The archive isolates possible conversion hypotheses: few NOT gates, sparse orientation, small certificates, low-locality oracles, small KW reachability complexity, and inexpensive robust gluing. Each hypothesis defines a model or measure. None can be treated as automatically inherited from output correctness.",
        "The theorem ledger should be read as a dependency graph. A proved conditional statement can still be unusable when its premise has not been established for arbitrary circuits."]),
    ("Why the Hash and Pinning Details Matter", [
        "The formal layered language encodes local choices, graph edges, formulas and optional affine hash constraints. NP membership follows by checking a proposed witness. NP-hardness requires an explicit reduction that maps arbitrary instances into valid encoded instances.",
        "Witness self-reduction makes sequential decisions while querying the same decision language at the same input length. Pinning must intersect with existing allowed-value masks; replacing a mask can introduce previously forbidden witnesses. An earlier version of this program required that correction, and the finite extractor now tests it.",
        "A positive-width affine hash can be harmless in a chosen-seed hardness reduction when a forced sentinel bit is read by the hash. That does not establish a typical-random-seed theorem or a unique-witness promise.",
        "These careful constructions are valuable independently of the ultimate complexity separation. They also illustrate why an informal use of a phrase such as 'self-reducible' does not replace a length and promise audit."]),
    ("The Difference Between Semantics and Circuit Syntax", [
        "A randomized audit can estimate how a function's outputs change under resampling. Such estimates concern the function and the chosen distribution. They cannot, by themselves, bound how many NOT gates appear in a particular circuit computing that function.",
        "Equivalent circuits can contain canceling negations, duplicated branches, unused gates and function-preserving wrappers. Those modifications may change syntactic measures and KW descent paths without changing any input-output answer. Output-only tests cannot distinguish such representations.",
        "The archive contains exact resampling-influence identities as well as counterexamples to proposed influence-amplification and local-NOT conclusions. The correct lesson is not that audits are useless, but that a syntactic lower-bound theorem needs a white-box representation invariant or an explicit normalization.",
        "In particular, minimizing a path-dependent defect over equivalent representations becomes vacuous once a modest scan wrapper can make the defect identically zero."]),
    ("Restricted Lower Bounds Are Genuine but Restricted", [
        "The program proves or transfers several circuit lower bounds under specified limitations: few negations, sparse orientation support, bounded vertex support, and certificates limiting how directional violations can hide. These are valid endpoints when the underlying hypotheses hold.",
        "One may regard those conditions as a ladder of increasingly expressive models. The climb becomes difficult precisely where an arbitrary circuit would need to be shown to belong to one of the restricted classes, perhaps after inexpensive normalization.",
        "A source theorem can depend on depth, gate orientation and the clique parameter. A proof that drops one of these restrictions without justification may turn a correct conditional lower bound into a false unrestricted claim.",
        "The book preserves complete proofs and the boundaries stated in the notes. Readers should compare the circuit definitions carefully: a property of the output function is not necessarily a property of every internal gate."]),
    ("What a Local Oracle Is", [
        "A monotone circuit with local oracles, or CLO, adds formal monotone oracle inputs to an AND/OR circuit. Each oracle comes with a rectangle U_j times V_j of promised positive and negative hard inputs. The oracle must output one on U_j and zero on V_j, but is otherwise arbitrary subject to monotonicity.",
        "Robustness means that the outer circuit separates the hard sides for every admissible interpretation of every oracle. Checking a single convenient oracle does not establish robustness. For finite hard sets, extremal monotone extensions give a complete method to test a proposed construction.",
        "The union probability of the oracle rectangles is called locality. Positive-side overlap measures how many oracle positive promises may cover one positive input. Known CLIQUE lower bounds apply only in specified locality, overlap and parameter regimes.",
        "A small outer circuit with many broad oracle promises can be easy to write down yet fail the locality condition. Conversely, a tiny rectangle need not have a cheap total monotone implementation."]),
    ("Rectangles, Witnesses, and Geometry", [
        "A monotone Karchmer-Wigderson witness for a hard pair (u,v) is a coordinate with u_i equal to one and v_i equal to zero. Such a coordinate certifies that the positive input is not coordinatewise contained in the negative input.",
        "A rectangle is a Cartesian product of a set of positives and a set of negatives. A family of rectangles can cover bad pairs, but the number of rectangles is only one cost. The circuit must also combine their signals monotonically and preserve robustness under all admissible functions.",
        "Some witness-template rectangles are redundant because a single edge literal already satisfies their promises. Other rectangles have tiny locality but their implementation inherits a hard monotone clique computation.",
        "A key distinction in the later chapters is between exact rectangle complexity of an intermediate reach relation and the probability cost of a coarse overapproximation. Small spill at an intermediate gate does not automatically imply small final oracle locality."]),
    ("The KW Defect Cautionary Tale", [
        "For a circuit in negation-normal form, standard KW descent follows OR gates according to the positive input and AND gates according to the negative input. It terminates at either a positive literal giving the desired witness or a negative literal with the reversed orientation.",
        "The reached-path orientation defect measures the probability of reversed termination for a fixed deterministic tie-breaking rule. It initially looked like a bridge between unrestricted negation and localized monotone error.",
        "Later research showed why it is not. A function-preserving wrapper can make the descent scan coordinates until it finds a correctly oriented witness. This takes only linear size overhead on monotonicity-separable hard pairs, so the resulting reached-path defect is zero no matter how complex the original computation is.",
        "The distinction between the chosen reached path and every feasible leaf of a protocol is essential. The remaining research direction must control the complexity of reachability or consistency sets, not merely the frequency of bad terminal literals."]),
    ("Exact Reachability Can Be Hard", [
        "A reachability relation records which positive-negative pairs visit a given gate in a fixed deterministic descent. Grouping positive inputs by the sets of negatives they can reach with yields a robust-CLO compiler with an explicit size cost.",
        "That size cost can be exponential. In the source CLIQUE domain, scanning a matching of m disjoint edges produces a continuation relation described by subset inclusion S contained in T. Its exact rectangle cover, matrix rank and nonnegative rank can be counted exactly.",
        "For m near n/2 the number of row patterns grows as n to an order proportional to k, and the number of column patterns grows exponentially in n. Yet the whole product overapproximates that intermediate relation with error of order k/n.",
        "This combination warns against replacing an exact combinatorial quantity with a probability estimate unless the approximation is routed consistently through the entire computation."]),
    ("Approximation and Exact Cleanup", [
        "A robust CLO can sometimes be simplified by fixing oracle variables to constants. For antichain hard sets, a weighted rectangle-cover argument bounds the resulting monotone approximation error by the square root of oracle count times locality.",
        "Turning a small average error into an exact separator is a separate problem. Positive clique certificates and negative graph clauses repair individual exceptions, but there may be exponentially many. A minimum cut optimizes the budget of that specific literal-based cleanup.",
        "Circuit sharing can beat an exponential list of literal repairs, as a threshold dynamic program demonstrates. On the other hand, certain rare CLIQUE exception families have intrinsically hard universally safe monotone filters.",
        "These results distinguish a small error probability, a cheap literal repair, a cheap shared repair and a function-level monotone separator. None of those concepts should be substituted for another without a theorem."]),
    ("Entropy and Certificate Load", [
        "The program defines an accepting-support profile: which forced oracle values are sufficient to make a supplied outer circuit accept a given positive input. Positive inputs can be partitioned according to their chosen supports.",
        "On the stated CLIQUE source measure, a directional approximation theorem constrains the probability mass of any one support cell. Combining that mass bound with entropy inequalities yields lower bounds on the number of distinct profiles and on the average number of oracle ones needed for acceptance.",
        "The average minimum support load grows at least on the order of the square root of k for polynomial-size robust source CLOs in the specified growing-parameter regime. The theorem is representation-dependent: changing the supplied outer circuit changes its support profiles.",
        "This is useful as a necessary condition for a proposed compiler, but it does not itself turn a general circuit into such a compiler."]),
    ("What the Verifiers Establish", [
        "The repository includes numerous executable finite verifiers. They enumerate small Boolean cubes, restricted witness instances, hard graph pairs, oracle interpretations and specific counterexample families. This provides regression protection against arithmetic errors and incomplete implementations.",
        "Finite checks do not establish asymptotic inequalities by themselves. A verifier may confirm that a construction behaves correctly through a small parameter range while the general result still needs a written proof. The book preserves the exact source code, not merely summary pass counts.",
        "The source snapshot used here is identified by a full Git commit hash. Its research branch passed the configured finite verifier suite before the snapshot was mirrored. The separate generated book has its own PDF page-count and text-integrity checks.",
        "To reproduce the computation, use the mirrored Python files in the source/tools directory. Consult the original theorem ledger for which claims are proved, refuted, conditional or still open."]),
    ("A Guide to Mathematical Evidence", [
        "Use four distinct labels as you read this edition. PROVED means the stated hypotheses and proof establish a scoped mathematical claim. CONDITIONAL means the implication has a proof but its premises are not known to hold for unrestricted circuits. REFUTED means an explicit counterexample defeats a proposed statement. OPEN means the necessary implication has not been established.",
        "Published lower bounds quoted from the literature are external inputs, not new discoveries of this archive. Applications of them must respect their parameter ranges, distributions, circuit models and definitions of locality or overlap.",
        "The existence of a small representation on a set of promised hard inputs does not show that the entire Boolean function has a small unrestricted circuit. Likewise a circuit separating two hard sets need not compute the original CLIQUE decision function on other graphs.",
        "This critical edition makes older failed approaches available because they explain the traps. Its objective is not to manufacture a completion percentage for an open theorem, but to make the research reproducible and auditable."]),
]

def fonts():
    base = Path("/usr/share/fonts/truetype/dejavu")
    names = {
        "Body": "DejaVuSerif.ttf",
        "BodyBold": "DejaVuSerif-Bold.ttf",
        "Mono": "DejaVuSansMono.ttf",
        "MonoBold": "DejaVuSansMono-Bold.ttf",
        "Sans": "DejaVuSans.ttf",
        "SansBold": "DejaVuSans-Bold.ttf",
    }
    if all((base / p).exists() for p in names.values()):
        for key, filename in names.items():
            pdfmetrics.registerFont(TTFont(key, str(base / filename)))
    else:
        names = {"Body": "Times-Roman", "BodyBold": "Times-Bold",
                 "Mono": "Courier", "MonoBold": "Courier-Bold",
                 "Sans": "Helvetica", "SansBold": "Helvetica-Bold"}
    return {k:(k if k in pdfmetrics.getRegisteredFontNames() else v) for k,v in names.items()}


def source_order():
    md = {p.name:p for p in SOURCE.glob("*.md") if p.is_file()}
    py = {p.name:p for p in (SOURCE / "tools").glob("*.py")}
    found = set()
    entries = []
    for part, names in PARTS:
        for name in names:
            key = name.split("/")[-1]
            p = (SOURCE / name)
            if not p.exists():
                raise FileNotFoundError(f"Required source file missing: {name}")
            found.add(str(p.relative_to(SOURCE)))
            entries.append((part, p))
    for key in sorted(md):
        if key not in found:
            entries.append(("VII-b. Supplementary archival notes", md[key]))
            found.add(key)
    for key in sorted(py):
        if f"tools/{key}" not in found:
            entries.append(("VIII. Implementation and reproducibility", py[key]))
            found.add(f"tools/{key}")
    assert len(entries) == len(set(str(p) for _,p in entries))
    assert len(entries) >= 100, f"Expected complete notes and tools; found {len(entries)}"
    return entries


def clean_line(line):
    line = line.expandtabs(4)
    return "".join(ch if ch == "\t" or ch == "\n" or ord(ch) >= 32 else " " for ch in line)


def wrap_source(content, maxchars):
    out = []
    for original in content.splitlines():
        line = clean_line(original)
        if not line:
            out.append("")
            continue
        if len(line) <= maxchars:
            out.append(line)
        else:
            # Preserve punctuation and all characters; original bytes remain in source/.
            for part in textwrap.wrap(line, width=maxchars,
                    expand_tabs=False, replace_whitespace=False,
                    break_long_words=True, break_on_hyphens=False,
                    drop_whitespace=False):
                out.append(part)
    return out


def choose_layout(entries, f):
    # Every research note is printed without omission. The full source/tools/
    # directory is mirrored unchanged; code listings are included in the PDF
    # in a curated maximal prefix that fits in the 380 body folios.
    notes = [(part,p,p.read_text(encoding="utf-8"))
             for part,p in entries if p.suffix==".md"]
    scripts = [(part,p,p.read_text(encoding="utf-8"))
               for part,p in entries if p.suffix==".py"]
    priority = [
        "run_verifiers.py", "verify_layered_pinning.py",
        "verify_robust_clo.py", "verify_guard_clo.py",
        "verify_kw_reachability.py", "verify_zero_defect_scan.py",
        "verify_matching_prefix_reach.py", "verify_distributional_monotone_bound.py",
        "verify_positive_profile_normal_form.py", "verify_positive_profile_mass.py",
        "verify_oracle_certificate_load.py", "verify_oracle_fixing.py",
        "verify_oracle_closure.py", "verify_oracle_cleanup.py",
        "verify_rectangle_vertex_cover.py", "verify_guard_cover.py",
        "verify_one_sided_symmetry.py", "verify_orbitwise_symmetry.py",
    ]
    rank={name:i for i,name in enumerate(priority)}
    scripts.sort(key=lambda item:(rank.get(item[1].name,100),item[1].name))
    candidates = [(9.3,11.2,52),(9.0,10.9,55),
                  (8.7,10.55,57),(8.4,10.15,60),
                  (8.1,9.85,62),(7.8,9.55,64)]
    # First maximize *substantive* code included at reasonable size, then
    # choose the largest font for that number of full listings.
    all_files=notes+scripts
    prepared=[]
    for font_size,leading,maxlines in candidates:
        maxchars=int((TEXT_WIDTH-2)/pdfmetrics.stringWidth("M",f["Mono"],font_size))
        rendered=[wrap_source(content,maxchars) for _,_,content in all_files]
        mins=[max(1,math.ceil(len(lines)/maxlines)) for lines in rendered]
        prepared.append((font_size,leading,maxlines,maxchars,rendered,mins))
        print(f"Layout preview: font={font_size}pt; all-source minimum pages={sum(mins)}",flush=True)
    choice=None
    for ncode in range(len(scripts),-1,-1):
        count=len(notes)+ncode
        for font_size,leading,maxlines,maxchars,rendered,mins in prepared:
            if sum(mins[:count])<=BODY:
                choice=(ncode,font_size,leading,maxlines,maxchars,
                        rendered[:count],mins[:count])
                break
        if choice is not None:
            break
    if choice is None:
        raise ValueError("Even the unabridged mathematical notes exceed the 400-page edition")
    ncode,font_size,leading,maxlines,maxchars,rendered,slots=choice
    files=all_files[:len(notes)+ncode]
    while sum(slots)<BODY:
        eligible=[i for i,lines in enumerate(rendered)
                  if len(lines)>=(slots[i]+1)*10]
        if not eligible:
            raise ValueError("Not enough substantive content to fill 400 pages")
        i=max(eligible,key=lambda j:(len(rendered[j])/slots[j],len(rendered[j])))
        slots[i]+=1
    assert sum(slots)==BODY
    assert all(math.ceil(len(rendered[i])/slots[i])<=maxlines for i in range(len(slots)))
    print(f"Layout selection: {len(notes)} complete notes, {ncode}/{len(scripts)} full code listings, "
          f"font={font_size}, minimum pages={sum(choice[6])}",flush=True)
    return files,rendered,slots,font_size,leading,maxlines,maxchars


def base_page(c, number, label, f, dark=False):
    c.setFillColor(INK if dark else PAPER)
    c.rect(0,0,*SIZE,fill=1,stroke=0)
    if not dark:
        c.setFillColor(ACCENT)
        c.rect(0,SIZE[1]-13,SIZE[0],13,fill=1,stroke=0)
        c.setStrokeColor(colors.HexColor("#C9D3D5"))
        c.line(LEFT,62,RIGHT,62)
        c.setFillColor(SLATE)
        c.setFont(f["Sans"],7.2)
        c.drawString(LEFT,44,"THE BOUNDARY OF A PROOF  /  RESEARCH EDITION")
        c.drawRightString(RIGHT,44,f"{number:03d} / 400")
        c.setFont(f["Sans"],7.5)
        c.drawString(LEFT,615+SHIFT, label[:76])


def fitting(c, value, font, initial, width, x, y, color):
    size = initial
    while pdfmetrics.stringWidth(value,font,size) > width and size > 8:
        size -= 0.5
    c.setFillColor(color)
    c.setFont(font,size)
    c.drawString(x,y,value)


def page_text(c, number, heading, paragraphs, f):
    base_page(c,number,"INTRODUCTION / READER'S GUIDE",f)
    fitting(c,heading,f["BodyBold"],17,TEXT_WIDTH,LEFT,573+SHIFT,INK)
    c.setStrokeColor(ACCENT)
    c.setLineWidth(1.6)
    c.line(LEFT,558+SHIFT,RIGHT,558+SHIFT)
    y=532+SHIFT
    font = f["Body"]
    size = 10.6
    leading = 15.6
    for paragraph in paragraphs:
        words=paragraph.split()
        line=""
        for word in words:
            probe=(line+" "+word).strip()
            if pdfmetrics.stringWidth(probe,font,size) > TEXT_WIDTH:
                if not line:
                    raise ValueError(f"Unbreakable word on intro page {number}")
                c.setFillColor(INK); c.setFont(font,size); c.drawString(LEFT,y,line)
                y-=leading
                line=word
            else:
                line=probe
        if line:
            c.setFillColor(INK); c.setFont(font,size); c.drawString(LEFT,y,line)
            y-=leading
        y-=14
    if y < 66:
        raise ValueError(f"Front-matter content overflows page {number}: y={y}")
    c.showPage()


def intro(c,f):
    base_page(c,1,"CRITICAL SOURCE EDITION",f,dark=True)
    c.setFillColor(colors.HexColor("#79C1CC"))
    c.setFont(f["SansBold"],10)
    c.drawString(52,580,"COMPUTATIONAL COMPLEXITY  /  PROOF AUDIT")
    for line,y,size in [("THE BOUNDARY",471,31),("OF A PROOF",431,34)]:
        fitting(c,line,f["BodyBold"],size,350,48,y,colors.white)
    c.setFillColor(colors.HexColor("#DFE7E8"))
    c.setFont(f["Sans"],13)
    c.drawString(51,376,"P versus NP: a critical research compendium")
    c.setFont(f["Sans"],10.5)
    for i,line in enumerate(["Layered witnesses  /  monotone lower bounds",
                             "local oracles  /  proof failures  /  reproducible code"]):
        c.drawString(52,339-18*i,line)
    c.setFillColor(colors.HexColor("#79C1CC"))
    c.rect(52,285,328,2,fill=1,stroke=0)
    c.setFillColor(colors.white)
    c.setFont(f["Sans"],11)
    c.drawString(52,241,"UNABRIDGED 400-PAGE CRITICAL EDITION")
    c.setFont(f["Sans"],9.4)
    c.drawString(52,209,"Based on the ornab74/p-vs-np research archive")
    c.drawString(52,184,"Source snapshot: "+SNAPSHOT[:16])
    c.drawString(52,159,"9 December 2026")
    c.setFillColor(colors.HexColor("#E3BFA9"))
    c.setFont(f["SansBold"],9.3)
    c.drawString(52,104,"THE CENTRAL P vs NP PROBLEM REMAINS UNSOLVED")
    c.showPage()
    for i,(heading,paras) in enumerate(OPENING,start=2):
        page_text(c,i,heading,paras,f)
    assert len(OPENING) == 15


def contents(c, f, entries, slots):
    current = FRONT+1
    map_entries = []
    for i, ((part,p), pages) in enumerate(zip(entries,slots)):
        content = p.read_text(encoding="utf-8")
        title = next((line.lstrip("# ").strip()
                     for line in content.splitlines() if line.startswith("# ")),p.stem)
        map_entries.append({"chapter":i+1,"part":part,
            "path":str(p.relative_to(SOURCE)), "title":title,
            "first_page":current, "last_page":current+pages-1,
            "pages":pages, "bytes":p.stat().st_size,
            "sha256":hashlib.sha256(p.read_bytes()).hexdigest()})
        current+=pages
    assert current==PAGES+1
    # 4 pages, 26 rows each. Truncate TOC *labels*, never source text.
    for index in range(4):
        number=17+index
        base_page(c,number,"CONTENTS / SOURCE CHAPTERS",f)
        fitting(c,"CONTENTS  "+str(index+1)+" / 4",
                f["BodyBold"],19,TEXT_WIDTH,LEFT,574+SHIFT,INK)
        y=545+SHIFT
        for row in map_entries[index*26:(index+1)*26]:
            title=row["title"]
            while pdfmetrics.stringWidth(title,f["Sans"],7.9)>TEXT_WIDTH-51 and len(title)>15:
                title=title[:-2]
            if title!=row["title"]:
                title=title.rstrip()+"..."
            c.setFont(f["Sans"],7.9)
            c.setFillColor(INK)
            c.drawString(LEFT,y,f'{row["chapter"]:03d}. {title}')
            c.setFillColor(ACCENT)
            c.setFont(f["SansBold"],8.0)
            c.drawRightString(RIGHT,y,str(row["first_page"]))
            y-=18
        c.showPage()
    return map_entries


def chapter(c, f, entry, lines, start, count, fs, lead):
    mono = f["Mono"]
    mono_bold = f["MonoBold"]
    cap = 535+SHIFT
    for segment in range(count):
        page = start+segment
        base_page(c,page,entry["part"].upper(),f)
        if segment == 0:
            fitting(c,entry["title"],f["BodyBold"],13.0,TEXT_WIDTH,LEFT,583+SHIFT,INK)
            c.setFillColor(SLATE)
            c.setFont(f["Sans"],7.2)
            c.drawString(LEFT,563+SHIFT,entry["path"][:79])
            c.setStrokeColor(ACCENT)
            c.line(LEFT,550+SHIFT,RIGHT,550+SHIFT)
            try:
                c.bookmarkPage(f'chap_{entry["chapter"]}')
                c.addOutlineEntry(entry["title"][:95], f'chap_{entry["chapter"]}', level=0, closed=True)
            except Exception:
                pass
        else:
            fitting(c,entry["title"],f["BodyBold"],10.0,TEXT_WIDTH,LEFT,580+SHIFT,INK)
            c.setFillColor(SLATE)
            c.setFont(f["Sans"],7.2)
            c.drawString(LEFT,562+SHIFT,f'CONTINUED  /  SOURCE CHAPTER {entry["chapter"]:03d}')
            c.setStrokeColor(colors.HexColor("#D5DDDF"))
            c.line(LEFT,550+SHIFT,RIGHT,550+SHIFT)
        lo=(segment*len(lines))//count
        hi=((segment+1)*len(lines))//count
        visible=lines[lo:hi]
        assert visible, f"Empty page {page} in {entry['path']}"
        c.setFont(mono,fs)
        y=cap
        for line in visible:
            if line.startswith("#"):
                c.setFont(mono_bold,fs)
                c.setFillColor(ACCENT)
            else:
                c.setFont(mono,fs)
                c.setFillColor(INK)
            # Soft wrapping is based on the registered font's actual glyph width.
            assert pdfmetrics.stringWidth(line,mono_bold if line.startswith("#") else mono,fs)<=TEXT_WIDTH+2,(entry["path"],line)
            if line:
                c.drawString(LEFT,y,line)
            y-=lead
        assert y>=60, f"Page overflow at {page}: {entry['path']}, y={y}"
        c.showPage()


def build(output,manifest):
    if not SOURCE.is_dir():
        raise FileNotFoundError("Missing mirrored source/ directory")
    entries=source_order()
    f=fonts()
    files,rendered,slots,fs,lead,capacity,chars=choose_layout(entries,f)
    output.parent.mkdir(parents=True,exist_ok=True)
    c=canvas.Canvas(str(output),pagesize=SIZE,pageCompression=1,invariant=1)
    c.setTitle("The Boundary of a Proof: P versus NP Research Compendium")
    c.setAuthor("Research archive: ornab74/p-vs-np; critical edition")
    c.setSubject("400-page annotated source reader; P versus NP remains unsolved")
    intro(c,f)
    mapped=contents(c,f,[(part,p) for part,p,_ in files],slots)
    for row, lines in zip(mapped,rendered):
        chapter(c,f,row,lines,row["first_page"],row["pages"],fs,lead)
    c.save()
    pdf=PdfReader(str(output))
    assert len(pdf.pages)==PAGES, f"Expected {PAGES}, got {len(pdf.pages)}"
    assert "THE BOUNDARY" in (pdf.pages[0].extract_text() or "")
    # Check source material reaches the last folio; no artificially blank tail.
    for idx in [20,100,200,300,399]:
        txt=pdf.pages[idx].extract_text() or ""
        assert len(txt.strip())>170, f"Page {idx+1} is unexpectedly empty"
    manifest.parent.mkdir(parents=True,exist_ok=True)
    data={
        "edition":"The Boundary of a Proof - 400-page critical source edition",
        "claim":"Unsolved research program; NOT a proof of P versus NP",
        "source_repository":"ornab74/p-vs-np",
        "source_commit":SNAPSHOT,
        "page_count":PAGES,
        "front_pages":FRONT,
        "body_pages":BODY,
        "note_chapters":sum(p.suffix==".md" for _,p,_ in files),
        "code_chapters":sum(p.suffix==".py" for _,p,_ in files),
        "source_mirror_chapters_total":len(entries),
        "full_code_listings_excluded_from_pdf":[str(p.relative_to(SOURCE)) for part,p in entries if p.suffix==".py" and p not in {q for _,q,_ in files}],
        "chapters":len(mapped),
        "body_font_pt":fs,
        "body_line_leading_pt":lead,
        "body_maxlines":capacity,
        "body_soft_wrap_chars":chars,
        "pdf_sha256":hashlib.sha256(output.read_bytes()).hexdigest(),
        "sources":mapped,
    }
    manifest.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Book: {output} ({output.stat().st_size} bytes)")
    print(f"Pages: {len(pdf.pages)}; notes: {data['note_chapters']}; scripts: {data['code_chapters']}")
    print(f"Typeface: {fs}pt; chars/line approx {chars}; output sha256 {data['pdf_sha256']}")
    return data


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=HERE/"The_Boundary_of_a_Proof_400_Pages.pdf")
    parser.add_argument("--manifest",type=Path,default=HERE/"edition-manifest.json")
    args=parser.parse_args()
    build(args.output,args.manifest)
