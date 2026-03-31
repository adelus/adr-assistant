import { useState, useEffect } from "react";
import { useParams, useNavigate } from "react-router-dom";
import styles from "./ADRView.module.css";

interface Option {
    name: string;
    description: string;
    approach: string;
    estimated_cost: string;
    estimated_effort: string;
    complexity: string;
    best_for: string;
    pattern_used: string;
    pros?: Array<{ point: string; detail: string }>;
    cons?: Array<{ point: string; detail: string; mitigation?: string }>;
}

interface ADR {
    id: number;
    title: string;
    context: string;
    problem: string;
    budget: string;
    timeline: string;
    tech_stack: string;
    nfrs: string;
    options: Option[];
    status: string;
    created_at: string;
}

export function ADRView() {
    const { id } = useParams<{ id: string }>();
    const navigate = useNavigate();
    const [adr, setAdr] = useState<ADR | null>(null);
    const [loading, setLoading] = useState(true);
    const [expandedOptions, setExpandedOptions] = useState<Set<number>>(new Set());

    useEffect(() => {
        loadLocalADR();
    }, [id]);

    const loadLocalADR = async () => {
        try {
            const stored = localStorage.getItem("adrs");
            if (stored) {
                const adrs = JSON.parse(stored);
                const foundAdr = adrs.find((adr: ADR) => adr.id === Number(id));
                if (foundAdr) {
                    setAdr(foundAdr);
                } else {
                    console.error("ADR not found in localStorage");
                }
            }
        } catch (error) {
            console.error("Error loading ADR from localStorage:", error);
        } finally {
            setLoading(false);
        }
    };

    // const loadADR = async () => {
    //     try {
    //         const response = await fetch(`/api/adr/${id}`);
    //         if (response.ok) {
    //             const data = await response.json();
    //             setAdr(data);
    //         } else {
    //             console.error("ADR not found");
    //         }
    //     } catch (error) {
    //         console.error("Error loading ADR:", error);
    //     } finally {
    //         setLoading(false);
    //     }
    // };

    const toggleOption = (index: number) => {
        const newExpanded = new Set(expandedOptions);
        if (newExpanded.has(index)) {
            newExpanded.delete(index);
        } else {
            newExpanded.add(index);
        }
        setExpandedOptions(newExpanded);
    };

    const formatDate = (dateString: string) => {
        return new Date(dateString).toLocaleDateString("en-US", {
            year: "numeric",
            month: "long",
            day: "numeric",
            hour: "2-digit",
            minute: "2-digit"
        });
    };

    if (loading) {
        return <div className={styles.container}>Loading...</div>;
    }

    if (!adr) {
        return (
            <div className={styles.container}>
                <p>ADR not found</p>
                <button onClick={() => navigate("/adr/list")}>← Back to List</button>
            </div>
        );
    }

    return (
        <div className={styles.container}>
            <div className={styles.header}>
                <button onClick={() => navigate("/adr/list")} className={styles.backButton}>
                    ← Back to List
                </button>
                <span className={styles.status}>{adr.status}</span>
            </div>

            <h1>{adr.title}</h1>
            <p className={styles.date}>Created: {formatDate(adr.created_at)}</p>

            <div className={styles.section}>
                <h2>Context</h2>
                <p>{adr.context}</p>
            </div>

            <div className={styles.section}>
                <h2>Problem Statement</h2>
                <p>{adr.problem}</p>
            </div>

            <div className={styles.metaGrid}>
                {adr.budget && (
                    <div className={styles.metaItem}>
                        <strong>Budget:</strong> {adr.budget}
                    </div>
                )}
                {adr.timeline && (
                    <div className={styles.metaItem}>
                        <strong>Timeline:</strong> {adr.timeline}
                    </div>
                )}
                {adr.tech_stack && (
                    <div className={styles.metaItem}>
                        <strong>Tech Stack:</strong> {adr.tech_stack}
                    </div>
                )}
                {adr.nfrs && (
                    <div className={styles.metaItem}>
                        <strong>NFRs:</strong> {adr.nfrs}
                    </div>
                )}
            </div>

            <div className={styles.section}>
                <h2>Architecture Options ({adr.options?.length || 0})</h2>

                {adr.options?.map((option, idx) => (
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

                        {option.pros && option.cons && (
                            <>
                                <button onClick={() => toggleOption(idx)} className={styles.expandButton}>
                                    {expandedOptions.has(idx) ? "▼ Hide Details" : "▶ Show Detailed Pros/Cons"}
                                </button>

                                {expandedOptions.has(idx) && (
                                    <div className={styles.expandedSection}>
                                        <div className={styles.prosConsContainer}>
                                            <div className={styles.prosSection}>
                                                <h4>✅ Pros</h4>
                                                {option.pros.map((pro, proIdx) => (
                                                    <div key={proIdx} className={styles.proConItem}>
                                                        <strong>{pro.point}</strong>
                                                        <p>{pro.detail}</p>
                                                    </div>
                                                ))}
                                            </div>

                                            <div className={styles.consSection}>
                                                <h4>⚠️ Cons</h4>
                                                {option.cons.map((con, conIdx) => (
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
                            </>
                        )}
                    </div>
                ))}
            </div>
        </div>
    );
}
