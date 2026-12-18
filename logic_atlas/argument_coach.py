"""Source-linked writing exercises. No automatic truth judgments."""
import re


LESSONS = [
    (r"every(?:thing|one)?|always|all|never|no one", "Scope of the rule",
     "One exception could defeat a universal rule. Which cases did you actually examine?",
     "Define the class first. Try a boundary case. Defend the full rule or narrow it to the cases your evidence covers."),
    (r"causes?|caused|leads? to|produces?|results? in", "Causal explanation",
     "What distinguishes a cause from a condition that merely accompanies the outcome?",
     "Name a rival explanation and one observation that would distinguish it. If you mean logical dependence, define that relation separately."),
    (r"must|necessarily|impossible|cannot", "Necessity",
     "Could the same assumptions hold in a possible situation where this statement fails?",
     "Describe that situation. Identify the premise that rules it out, or qualify the claim as a possibility."),
    (r"only|either|nothing else", "Alternatives",
     "What third option or combination could a critic propose?",
     "List the strongest remaining possibility and explain what evidence excludes it."),
    (r"proves?|demonstrates?|establishes?", "Strength of evidence",
     "Could a competing hypothesis predict this evidence too?",
     "Separate what you observed from your interpretation. State what would change your mind."),
]
LINK = re.compile(r"\b(therefore|thus|hence|consequently|it follows that|because)\b", re.I)


def analyze(text):
    findings = []
    recent = []
    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            recent.clear()
        for sentence in re.split(r"(?<=[.!?])\s+", line.strip()):
            if not sentence:
                continue
            link = LINK.search(sentence)
            context = recent[-2:] if link else []
            claim = sentence
            if link:
                left = sentence[:link.start()].strip(" ,;")
                right = sentence[link.end():].strip(" ,;")
                if link.group().lower() == "because":
                    claim = left or sentence
                    context = [(number, right)] if right else []
                else:
                    claim = right or sentence
                    if left:
                        context = context + [(number, left)]
            lessons = []
            for pattern, title, risk, repair in LESSONS:
                hit = re.search(r"\b(?:" + pattern + r")\b", sentence, re.I)
                if hit:
                    lessons.append(dict(cue=hit.group(), title=title, risk=risk, repair=repair))
            if link:
                lessons.insert(0, dict(cue=link.group(), title="Check the inference",
                    risk="Could a reader accept the supporting statements and still reasonably reject the conclusion?",
                    repair="Write the connecting rule as ‘If ___, then ___’. Test each condition against the passage. Remove one premise and see what still follows."))
            if re.search(r"\buniverse\b", claim, re.I) and re.search(r"\bcause\b", claim, re.I):
                lessons.append(dict(cue="universe", title="Applying a causal rule across domains",
                    risk="If the evidence comes from events within the universe, why should the same rule apply to the universe as a whole?",
                    repair="Define ‘begins’ at the boundary of time. Defend that definition separately from the causal rule. Even if a cause follows, identifying it requires further evidence."))
            if lessons:
                findings.append(dict(line=number, quote=sentence, claim=claim,
                                     nearby_support=context, lessons=lessons, inference=bool(link)))
            recent = recent[-1:] + [(number, sentence)]
    return findings


def render(findings):
    lines = ["## Reasoning analysis", "",
             "These are prompts for revision based on English wording. Confirm the suggested premises and check who is speaking."]
    if not findings:
        lines.extend(["", "No explicit cues found. Underline your conclusion and write the strongest reason for it."])
    for row in sorted(findings, key=lambda item: not item["inference"]):
        lines.extend(["", f"### Line {row['line']} · Possible claim", "", "    " + row["claim"]])
        if row["nearby_support"]:
            lines.extend(["", "**Possible support**", ""])
            for n, quote in row["nearby_support"]:
                lines.append(f"    Line {n}  {quote}")
        lines.extend(["", "**Where the argument may be vulnerable**"])
        for lesson in row["lessons"]:
            lines.extend(["", f"- {lesson['title']} (“{lesson['cue']}”). {lesson['risk']}",
                          "  **Try this.** " + lesson["repair"]])
    return "\n".join(lines) + "\n"
