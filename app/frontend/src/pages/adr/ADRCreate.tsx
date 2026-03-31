import { useState } from "react";
import styles from "./ADRCreate.module.css";

export function ADRCreate() {
    const [context, setContext] = useState("");
    const [problem, setProblem] = useState("");
    const [budget, setBudget] = useState("");
    const [timeline, setTimeline] = useState("");
    const [techStack, setTechStack] = useState("");
    const [loading, setLoading] = useState(false);
    const [options, setOptions] = useState<any[]>([]);
    const [nfrs, setNfrs] = useState("");

    const handleGenerate = async () => {
        setLoading(true);

        try {
            const response = await fetch("/api/adr/generate-options", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    context,
                    problem,
                    budget,
                    timeline,
                    nfrs,
                    tech_stack: techStack.split(",").map(s => s.trim())
                })
            });

            const data = await response.json();
            setOptions(data.options || []);

            // AUTO-SAVE: Save to BOTH localStorage AND database
            const adrToSave = {
                id: Date.now(), // Use timestamp as unique ID for localStorage
                title: `${problem.substring(0, 50)}...`,
                problem,
                status: "Draft",
                created_at: new Date().toISOString(),
                context,
                budget,
                timeline,
                tech_stack: techStack,
                nfrs,
                options: data.options
            };

            // 1. Save to localStorage for user's "My ADRs"
            const stored = localStorage.getItem("adrs");
            const existingADRs = stored ? JSON.parse(stored) : [];
            existingADRs.push(adrToSave);
            localStorage.setItem("adrs", JSON.stringify(existingADRs));

            // 2. Save to database for admin's "All ADRs"
            await fetch("/api/adr/save", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    title: adrToSave.title,
                    context,
                    problem,
                    budget,
                    timeline,
                    tech_stack: techStack,
                    nfrs,
                    options: data.options
                })
            });

            // No alert or notification - just save silently
        } catch (error) {
            console.error("Error:", error);
        } finally {
            setLoading(false);
        }
    };

    const exportToMarkdown = (option: any, index: number) => {
        const markdown = `# Architecture Decision Record

## Status
Draft

## Context
${context}

## Problem Statement
${problem}

## Decision
${option.name}

## Option ${index + 1}: ${option.name}

### Description
${option.description}

### Approach
${option.approach}

### Estimated Cost
${option.estimated_cost}

### Estimated Effort
${option.estimated_effort}

### Complexity
${option.complexity}

### Best For
${option.best_for}

### Pattern Used
${option.pattern_used}

## Constraints
- **Budget:** ${budget || "Not specified"}
- **Timeline:** ${timeline || "Not specified"}
- **Tech Stack:** ${techStack || "Not specified"}
- **NFRs:** ${nfrs || "Not specified"}

## Consequences
[To be filled after choosing this option]

## Date
${new Date().toLocaleDateString()}
`;

        const blob = new Blob([markdown], { type: "text/markdown" });
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = `ADR-${option.name.replace(/\s+/g, "-")}.md`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
    };

    const exportAllOptions = () => {
        const markdown = `# Architecture Decision Record

## Status
Draft

## Context
${context}

## Problem Statement
${problem}

## Non-Functional Requirements
${nfrs || "Not specified"}

## Constraints
- **Budget:** ${budget || "Not specified"}
- **Timeline:** ${timeline || "Not specified"}
- **Tech Stack:** ${techStack || "Not specified"}

---

## Options Considered

${options
    .map(
        (option, idx) => `### Option ${idx + 1}: ${option.name}

**Description:** ${option.description}

**Approach:** ${option.approach}

**Estimated Cost:** ${option.estimated_cost}

**Estimated Effort:** ${option.estimated_effort}

**Complexity:** ${option.complexity}

**Best for:** ${option.best_for}

**Pattern Used:** ${option.pattern_used}

---`
    )
    .join("\n\n")}

## Decision
[To be filled after evaluation]

## Consequences
[To be filled after choosing an option]

## Date
${new Date().toLocaleDateString()}
`;

        const blob = new Blob([markdown], { type: "text/markdown" });
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = `ADR-All-Options-${new Date().toISOString().split("T")[0]}.md`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
    };

    const [expandedCards, setExpandedCards] = useState<Set<number>>(new Set());

    const toggleCard = (index: number) => {
        const newExpanded = new Set(expandedCards);
        if (newExpanded.has(index)) {
            newExpanded.delete(index);
        } else {
            newExpanded.add(index);
        }
        setExpandedCards(newExpanded);
    };

    return (
        <div className={styles.container}>
            <h1>Create Architecture Decision Record</h1>

            <div className={styles.form}>
                <div className={styles.field}>
                    <label>Context</label>
                    <textarea value={context} onChange={e => setContext(e.target.value)} placeholder="Describe your current situation..." rows={3} />
                </div>

                <div className={styles.field}>
                    <label>Problem to Solve</label>
                    <textarea value={problem} onChange={e => setProblem(e.target.value)} placeholder="What specific problem needs solving?" rows={2} />
                </div>

                <div className={styles.field}>
                    <label>Timeline</label>
                    <input type="text" value={timeline} onChange={e => setTimeline(e.target.value)} placeholder="e.g., 3 months" />
                </div>

                <div className={styles.field}>
                    <label>Tech Stack (comma-separated)</label>
                    <input type="text" value={techStack} onChange={e => setTechStack(e.target.value)} placeholder="e.g., Azure, .NET, SQL Server" />
                </div>

                <div className={styles.field}>
                    <label>Non-Functional Requirements (NFRs)</label>
                    <textarea
                        value={nfrs}
                        onChange={e => setNfrs(e.target.value)}
                        placeholder="e.g., High availability (99.9%), <2s response time, handle 10K concurrent users, PCI compliance"
                        rows={3}
                    />
                </div>

                <div className={styles.field}>
                    <label>Budget (Optional)</label>
                    <input type="text" value={budget} onChange={e => setBudget(e.target.value)} placeholder="e.g., $50K or leave empty if unknown" />
                </div>

                <button onClick={handleGenerate} disabled={loading || !context || !problem} className={styles.generateButton}>
                    {loading ? "Generating..." : "Generate Options"}
                </button>
            </div>
            {options.map((option, idx) => (
                <div key={idx} className={styles.optionCard}>
                    <h3>{option.name}</h3>
                    <p>{option.description}</p>

                    <div className={styles.details}>
                        <span>
                            <strong>Cost:</strong> {option.estimated_cost}
                        </span>
                        <span>
                            <strong>Effort:</strong> {option.estimated_effort}
                        </span>
                        <span>
                            <strong>Complexity:</strong> {option.complexity}
                        </span>
                    </div>

                    <p>
                        <strong>Best for:</strong> {option.best_for}
                    </p>

                    {/* Expand/Collapse button */}
                    <button onClick={() => toggleCard(idx)} className={styles.expandButton}>
                        {expandedCards.has(idx) ? "▼ Hide Details" : "▶ Show Detailed Pros/Cons"}
                    </button>

                    {/* Expanded section */}
                    {expandedCards.has(idx) && (
                        <div className={styles.expandedSection}>
                            <div className={styles.prosConsContainer}>
                                {/* Pros */}
                                <div className={styles.prosSection}>
                                    <h4>✅ Pros</h4>
                                    {option.pros?.map((pro: any, proIdx: number) => (
                                        <div key={proIdx} className={styles.proConItem}>
                                            <strong>{pro.point}</strong>
                                            <p>{pro.detail}</p>
                                        </div>
                                    ))}
                                </div>

                                {/* Cons */}
                                <div className={styles.consSection}>
                                    <h4>⚠️ Cons</h4>
                                    {option.cons?.map((con: any, conIdx: number) => (
                                        <div key={conIdx} className={styles.proConItem}>
                                            <strong>{con.point}</strong>
                                            <p>{con.detail}</p>
                                            {con.mitigation && (
                                                <p className={styles.mitigation}>
                                                    <em>Mitigation: {con.mitigation}</em>
                                                </p>
                                            )}
                                        </div>
                                    ))}
                                </div>
                            </div>
                        </div>
                    )}

                    <button onClick={() => exportToMarkdown(option, idx)} className={styles.exportButton}>
                        📥 Export as Markdown
                    </button>
                </div>
            ))}
        </div>
    );
}
