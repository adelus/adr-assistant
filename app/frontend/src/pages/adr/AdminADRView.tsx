import { useState, useEffect } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { getAuthToken } from "../../contexts/AuthContext";
import styles from "../adr/ADRView.module.css"; // Reuse the same styles

interface ADR {
    id: number;
    title: string;
    context: string;
    problem: string;
    budget: string;
    timeline: string;
    tech_stack: string;
    nfrs: string;
    options: any[];
    status: string;
    created_at: string;
}

export function AdminADRView() {
    const { id } = useParams<{ id: string }>();
    const navigate = useNavigate();
    const [adr, setAdr] = useState<ADR | null>(null);
    const [loading, setLoading] = useState(true);
    const [expandedOptions, setExpandedOptions] = useState<Set<number>>(new Set());

    useEffect(() => {
        loadADR();
    }, [id]);

    const getAuthHeaders = () => {
        const token = getAuthToken();
        return {
            "Content-Type": "application/json",
            ...(token && { Authorization: `Bearer ${token}` })
        };
    };

    const loadADR = async () => {
        try {
            const response = await fetch(`/api/adr/${id}`, {
                headers: getAuthHeaders()
            });
            if (response.ok) {
                const data = await response.json();
                setAdr(data);
            } else {
                console.error("ADR not found");
            }
        } catch (error) {
            console.error("Error loading ADR:", error);
        } finally {
            setLoading(false);
        }
    };

    const toggleOption = (index: number) => {
        setExpandedOptions(prev => {
            const newSet = new Set(prev);
            if (newSet.has(index)) {
                newSet.delete(index);
            } else {
                newSet.add(index);
            }
            return newSet;
        });
    };

    if (loading) {
        return <div className={styles.container}>Loading...</div>;
    }

    if (!adr) {
        return (
            <div className={styles.container}>
                <button onClick={() => navigate("/admin/adrs")} className={styles.backButton}>
                    ← Back to All ADRs
                </button>
                <p>ADR not found</p>
            </div>
        );
    }

    return (
        <div className={styles.container}>
            <div className={styles.header}>
                <button onClick={() => navigate("/admin/adrs")} className={styles.backButton}>
                    ← Back to All ADRs
                </button>
                <h1>{adr.title}</h1>
                <div className={styles.metadata}>
                    <span className={styles.status}>{adr.status}</span>
                    <span className={styles.date}>Created: {new Date(adr.created_at).toLocaleDateString()}</span>
                </div>
            </div>

            <div className={styles.content}>
                <section className={styles.section}>
                    <h2>Context</h2>
                    <p>{adr.context}</p>
                </section>

                <section className={styles.section}>
                    <h2>Problem Statement</h2>
                    <p>{adr.problem}</p>
                </section>

                <section className={styles.section}>
                    <h2>Constraints</h2>
                    <p>
                        <strong>Budget:</strong> {adr.budget}
                    </p>
                    <p>
                        <strong>Timeline:</strong> {adr.timeline}
                    </p>
                </section>

                <section className={styles.section}>
                    <h2>Technology Stack</h2>
                    <p>{adr.tech_stack}</p>
                </section>

                <section className={styles.section}>
                    <h2>Non-Functional Requirements</h2>
                    <p>{adr.nfrs}</p>
                </section>

                <section className={styles.section}>
                    <h2>Options Considered</h2>
                    {adr.options &&
                        adr.options.map((option: any, index: number) => (
                            <div key={index} className={styles.option}>
                                <div className={styles.optionHeader} onClick={() => toggleOption(index)}>
                                    <h3>
                                        Option {index + 1}: {option.name}
                                    </h3>
                                    <span>{expandedOptions.has(index) ? "▼" : "▶"}</span>
                                </div>
                                {expandedOptions.has(index) && (
                                    <div className={styles.optionContent}>
                                        <p>{option.description}</p>
                                        <div className={styles.proscons}>
                                            <div>
                                                <h4>Pros:</h4>
                                                <ul>
                                                    {option.pros?.map((pro: any, i: number) => (
                                                        <li key={i}>
                                                            <strong>{pro.point}</strong>
                                                            {pro.detail && <p>{pro.detail}</p>}
                                                        </li>
                                                    ))}
                                                </ul>
                                            </div>
                                            <div>
                                                <h4>Cons:</h4>
                                                <ul>
                                                    {option.cons?.map((con: any, i: number) => (
                                                        <li key={i}>
                                                            <strong>{con.point}</strong>
                                                            {con.detail && <p>{con.detail}</p>}
                                                            {con.mitigation && <p><em>Mitigation: {con.mitigation}</em></p>}
                                                        </li>
                                                    ))}
                                                </ul>
                                            </div>
                                        </div>
                                    </div>
                                )}
                            </div>
                        ))}
                </section>
            </div>
        </div>
    );
}
