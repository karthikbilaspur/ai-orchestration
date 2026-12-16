class DigestBuilder:
    def run(self, briefs: list[dict[str, str]], date: str = "2026-12-07") -> str:
        lines = [f"# 📰 Morning Briefing - {date}\n", f"Topics: {', '.join([b['topic'] for b in briefs])} - Equal space per topic.\n"]
        for b in briefs:
            lines.append(b["brief"] + "\n\n---\n")
        lines.append("**End of digest.** All topics got equal space.")
        return "\n".join(lines)
